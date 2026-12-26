"""Handoff 02. Read original Sound outputs, compare early spectra, build private listening copies."""
import argparse
import csv
import hashlib
from itertools import combinations
from pathlib import Path
import wave

import numpy as np
from scipy.signal import fftconvolve, butter, sosfilt, resample_poly

from measure import SR, read, power

M = SR // 1000
IDS = [k+str(i) for i in range(1, 4) for k in 'DTHF'] + ['D1r']


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def db(p, ref=1):
    return 10*np.log10(max(1e-15, p/max(1e-15, ref)))


def csvout(path, rows):
    with path.open('x', newline='') as f:
        w = csv.DictWriter(f, fieldnames=rows[0], lineterminator='\n')
        w.writeheader()
        for row in rows:
            w.writerow({k: round(float(v), 6) if isinstance(v, (float, np.floating)) else v
                        for k, v in row.items()})


def profile(x, ms):
    s = x[:ms*M]
    f = np.fft.rfftfreq(len(s), 1/SR)
    p = (abs(np.fft.rfft(s*np.hanning(len(s))[:, None], axis=0))**2).mean(1)
    bands = np.histogram(f, bins=125*2**(np.arange(22)/3), weights=p)[0]
    return np.sqrt(bands/max(1e-20, bands.sum()))


def distance(a, b, ms):
    return np.linalg.norm(profile(a, ms)-profile(b, ms))/np.sqrt(2)


def dominant(x, start, end):
    s = x[start*M:end*M]
    p = abs(np.fft.rfft(s*np.hanning(len(s))[:, None], n=SR, axis=0))**2
    return np.argmax(p.mean(1)[100:10000])+100


def stats(x):
    head = x[:80*M]
    tail = x[250*M:750*M]
    env = np.mean(x[:len(x)//(5*M)*(5*M)].reshape(-1, 10*M)**2, axis=1)
    return dict(head_hz=dominant(x, 0, 80), tail_hz=dominant(x, 250, 750),
                gate_drop_db=db(power(x[980*M:1000*M]), power(x[1000*M:1020*M])),
                peak_ms=5*env.argmax(), last30_ms=5*np.flatnonzero(env >= env.max()*.001)[-1],
                head_dbfs=db(power(head)), tail_rel_db=db(power(tail), power(head)),
                late_rel_db=db(power(x[1000*M:1500*M]), power(head)),
                head_mono_db=db(power(head.mean(1)), power(head)),
                tail_mono_db=db(power(tail.mean(1)), power(tail)) if power(tail) else '')


def measure(src, out):
    rows, hits = [], {}
    for k in IDS:
        p = src/(k+'.wav')
        x = read(p)
        assert x.shape == (4*SR, 2)
        e = np.mean(x.reshape(-1, 2*M)**2, axis=1)
        start = M*np.flatnonzero(e >= e.max()*.01)[0]
        y = x[start:]
        if len(y) < 1500*M or e.max() == 0:
            raise ValueError(f'Inspect {k} manually')
        hits[k] = y
        rows.append(dict(id=k, sha256=sha(p), start_frame=start, peak1ms_dbfs=db(e.max()),
                         abs_gate_drop_db=db(power(x[980*M:1000*M]), power(x[1000*M:1020*M])),
                         rail_samples=np.count_nonzero((x == -1) | (x == 32767/32768)), **stats(y)))
    csvout(out/'raw.csv', rows)
    pairs = []
    for a, b in combinations(IDS, 2):
        kind = ('repeat' if a == 'D1' else 'other_repeat_pair') if b == 'D1r' else 'across'
        if b != 'D1r' and a[1] == b[1]:
            kind = 'same_seed'
        if b != 'D1r' and a[0] == b[0]:
            kind = 'same_caption'
        pairs.append(dict(a=a, b=b, kind=kind, dist20=distance(hits[a], hits[b], 20),
                          dist80=distance(hits[a], hits[b], 80)))
    csvout(out/'pairs.csv', pairs)
    return hits


def fade(x, ms):
    y = x.copy()
    y[-ms*M:] *= np.linspace(1, 0, ms*M)[:, None]
    return y


def return_bus(dry, delay):
    """Synthetic stereo response. First sample of the wet path is delayed by delay ms."""
    rng = np.random.default_rng(426)
    t = np.arange(3*SR) / SR
    ir = np.zeros((len(t), 2))
    for ch in range(2):
        noise = rng.standard_normal(len(t))
        low = sosfilt(butter(2, [140, 3900], fs=SR, btype='bandpass', output='sos'), noise)
        ir[:, ch] = (low*np.exp(-2.5*t) + .27*noise*np.exp(-6*t))*(1-np.exp(-80*t))
        for time, amp in [(0, 12), (9, -8), (21, 7), (36, 5)]:
            ir[(time+2*ch)*M, ch] += amp
    wet = fftconvolve(dry[:200*M].mean(1)[:, None], ir, axes=0)
    wet = np.pad(wet, ((delay*M, max(0, len(dry)-len(wet))), (0, 0)))[:len(dry)]
    return wet * np.sqrt(power(dry[:80*M])*10**(-17/10)/power(wet[250*M:750*M]))


def write(path, x):
    assert abs(x).max() < .9999
    with wave.open(str(path), 'wb') as f:
        f.setparams((2, 2, SR, 0, 'NONE', 'NONE'))
        f.writeframes(np.rint(x*32768).astype('<i2').tobytes())


def split(x):
    mask = np.zeros((len(x), 1))
    mask[:80*M] = 1
    mask[68*M:80*M, 0] = np.linspace(1, 0, 12*M)
    return x*mask, x*(1-mask)


def pattern(head, tail, every):
    # Four 300 ms spacings, then eight 150 ms subdivisions including the final hit.
    y = np.zeros((len(head)+2250*M, 2))
    for i, ms in enumerate([0, 300, 600, 900] + list(range(1200, 2400, 150))):
        g = [1, .54, .73, .44][i % 4] if i < 11 else 1
        part = head+tail if every or i == 11 else head
        y[ms*M:ms*M+len(part)] += g*part
    return y


def shimmer(head):
    # Feed a double-speed copy into a stereo wash. Crossfade upward, then close the gate.
    upper = resample_poly(head, 1, 2, axis=0)
    upper = np.pad(upper, ((0, len(head)-len(upper)), (0, 0)))
    t = np.arange(len(head))[:, None]/SR
    rise = np.clip((t-.08)/.4, 0, 1)
    wet = (1-rise)*return_bus(head, 42) + rise*return_bus(upper, 68)
    wet *= np.exp(np.minimum(t, 1)*1.65)
    wet[990*M:1000*M] *= np.linspace(1, 0, 10*M)[:, None]
    wet[1000*M:] = 0
    return wet


def render(hits, out):
    n = 3400*M
    level = min(np.sqrt(power(x[:80*M])) for x in hits.values())
    aligned, rows, cuts = {}, [], {}
    for k, x in hits.items():
        if len(x) < n:
            raise ValueError(f'{k} needs more post-onset audio')
        g = level/np.sqrt(power(x[:80*M]))
        aligned[k] = fade(x[:n]*g, 30)
        aligned[k][:8] *= np.linspace(0, 1, 8)[:, None]
        rows.append(dict(id=k, align_gain_db=db(g*g), frames=n))
    csvout(out/'alignment.csv', rows)
    d, h, f = [aligned[k] for k in ('D1', 'H1', 'F1')]
    dh, _ = split(d)
    hh, ht = split(h)
    fh, _ = split(f)
    assert np.max(abs(hh+ht-h)) < 1e-14
    for k, x in aligned.items():
        cuts[k+'-head'] = split(x)[0]
    cuts.update(aligned)
    for delay in (6, 80):
        wet = return_bus(d, delay)
        cuts[f'wet-{delay}'] = wet
        cuts[f'D1-post-{delay}'] = d+wet
    assert np.array_equal(cuts['D1-post-80'][:80*M], d[:80*M])
    cuts['H1-tail'] = ht
    cuts['D1-H1'] = dh+ht
    cuts['H1-rehouse'] = hh + return_bus(hh, 80)
    cuts['F1-shimmer-wet'] = shimmer(fh)
    cuts['F1-shimmer'] = fh + cuts['F1-shimmer-wet']
    cuts['H1-all'] = pattern(hh, ht, True)
    cuts['H1-last'] = pattern(hh, ht, False)
    # A deliberately artificial, reverse-swell variation using the aligned room tail.
    pre = ht[:850*M][::-1].copy()
    pre[:70*M] *= np.linspace(0, 1, 70*M)[:, None]
    rev = cuts['F1-shimmer'].copy()
    rev = np.pad(rev, ((750*M, 0), (0, 0)))
    rev[:len(pre)] += pre*.8
    cuts['reverse'] = rev
    # All files share one final gain, including split stems.
    scale = 10**(-3/20)/max(np.max(abs(v)) for v in cuts.values())
    results = []
    for k, x in cuts.items():
        p = out/(k+'.wav')
        if k.endswith('-head'):
            x = x[:80*M]
        write(p, x*scale)
        y = read(p)
        results.append(dict(id=k, frames=len(x), gain_db=db(scale**2), sha256=sha(p),
                            peak_dbfs=db(abs(y).max()**2)))
    csvout(out/'edits.csv', results)
    # Controls use floating signals before quantization.
    comparisons = []
    for k in ['D1', 'T1', 'H1', 'F1', 'D1-post-6', 'D1-post-80', 'D1-H1',
              'H1-rehouse', 'F1-shimmer']:
        y = cuts[k]
        comparisons.append(dict(id=k, dist20=distance(d, y, 20), dist80=distance(d, y, 80),
                                **stats(y)))
    csvout(out/'comparison.csv', comparisons)
    revision = []
    for k in ['H1-all', 'H1-last']:
        x = cuts[k]
        for ms in [300, 600, 900, 1200, 1350, 1500, 1650, 1800, 1950, 2100, 2250]:
            gap = x[(ms-40)*M:ms*M]
            revision.append(dict(id=k, next_ms=ms, gap_rel_db=db(power(gap), power(h[:80*M]))))
    csvout(out/'density.csv', revision)

    order = [
        (0, 'D1', 950), (1000, 'T1', 1800), (3000, 'H1', 3250), (6500, 'F1', 1900),
        (8500, 'D1-head', 200), (9100, 'T1-head', 200), (9700, 'H1-head', 200),
        (10300, 'F1-head', 200), (11000, 'D1-post-6', 2850), (14000, 'D1-post-80', 2850),
        (17000, 'D1-H1', 2850),
        (20000, 'H1-rehouse', 2850), (23000, 'H1-all', 4750), (28000, 'H1-last', 4750),
        (33000, 'F1', 1900), (35000, 'F1-shimmer', 1750), (37000, 'reverse', 2700)]
    demo = np.zeros((40*SR, 2))
    for ms, k, length in order:
        demo[ms*M:(ms+length)*M] = fade(cuts[k][:length*M], 40)
    write(out/'Handoff-02.wav', demo*scale)
    csvout(out/'timeline.csv', [dict(start_ms=ms, id=k, duration_ms=n) for ms, k, n in order])


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path)
    p.add_argument('output', type=Path)
    args = p.parse_args()
    args.output.mkdir(parents=True)
    render(measure(args.source, args.output), args.output)

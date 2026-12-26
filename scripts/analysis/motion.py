"""Handoff 03. Extract three control streams. Render new oscillators without mixing the input."""
import argparse
import csv
import hashlib
import struct
import wave
from pathlib import Path

import numpy as np
from scipy.ndimage import gaussian_filter1d
from scipy.signal import find_peaks, lfilter, iirpeak

from measure import SR, read, power

HOP = 240
WIDTH = 960
KEYS = ('P1', 'M1', 'R1', 'P2', 'M2', 'R2')


def db(p):
    return 10*np.log10(max(float(p), 1e-15))


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def table(p, rows):
    with p.open('x', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=rows[0], lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def norm(x, lo, hi):
    return np.clip((x-lo)/max(hi-lo, 1e-10), 0, 1)


def features(x):
    # Centered windows at 0, 5, ... ms. Sum channel energies to retain side-only events.
    pad = np.pad(x, ((WIDTH//2, WIDTH//2), (0, 0)))
    frames = np.lib.stride_tricks.sliding_window_view(pad, WIDTH, axis=0)[:-1:HOP]
    w = np.hanning(WIDTH)
    a = frames*w
    rms = np.sqrt(np.mean(a*a, axis=(1, 2))/np.mean(w*w))
    mag = np.sqrt(np.mean(abs(np.fft.rfft(a, axis=-1))**2, axis=1))
    hz = np.fft.rfftfreq(WIDTH, 1/SR)
    band = (hz >= 100) & (hz <= 12000)
    mag = mag[:, band]
    centroid = mag @ hz[band] / np.maximum(mag.sum(1), 1e-12)
    flux = np.linalg.norm(np.maximum(np.diff(mag, axis=0, prepend=mag[:1]), 0), axis=1)
    return rms, centroid, flux


def extract(x):
    rms, centroid, flux = features(x)
    top = np.quantile(rms, .99)
    if db(top**2) < -55:
        raise ValueError('Inspect very quiet recording')
    active = rms > top*10**(-32/20)
    level = norm(gaussian_filter1d(rms, 1.5), top*.018, top)**.68
    idx = np.flatnonzero(active)
    color = np.interp(np.arange(len(rms)), idx, centroid[idx])
    color = gaussian_filter1d(norm(color, *np.quantile(color[idx], [.1, .9])), 2)
    edge = norm(gaussian_filter1d(flux, .7), 0, np.quantile(flux[active], .99))
    edge *= norm(level, .02, .12)
    ctrl = np.column_stack((level, color, edge))
    peaks = find_peaks(edge, height=.45, prominence=.28, distance=12)[0]
    info = dict(active_ms=5*len(idx), first_ms=5*idx[0], last_ms=5*idx[-1],
                peak_ms=5*rms.argmax(), burst_count=len(peaks),
                bright_p10_hz=round(np.quantile(centroid[idx], .1), 1),
                bright_p90_hz=round(np.quantile(centroid[idx], .9), 1))
    return ctrl, info


def stretch(ctrl, samples):
    u = np.arange(samples)*len(ctrl)/samples
    return np.column_stack([np.interp(u, np.arange(len(ctrl)), col) for col in ctrl.T])


def synth(ctrl, mode, n=4*SR):
    # No original sample path enters either voice.
    level, color, edge = stretch(ctrl, n).T
    t = np.arange(n)/SR
    if mode == 'modal':
        excitation = np.random.default_rng(42).standard_normal(n)*level*(.04+edge**2)
        y = np.zeros(n)
        for f, q, amp, tilt in [(226, 50, 1, -.4), (607, 90, .62, .3), (1319, 125, .29, 1.2),
                                (2321, 110, .14, 1.8), (3739, 140, .10, 2.1)]:
            b, a = iirpeak(f, q, fs=SR)
            y += amp*(1+tilt*(color-.5))*lfilter(b, a, excitation)
        return y

    if mode == 'simple':
        level = np.sin(np.pi*t/(n/SR))**1.5
    if mode in ('simple', 'level'):
        color = np.full(n, .42)
    if mode in ('simple', 'level', 'color'):
        edge = np.zeros(n)
    phase = 2*np.pi*110*t
    index = .35 + 4*color**1.4 + 2.6*edge
    pm = np.sin(phase + index*np.sin(2*phase+.4*edge*np.sin(11*phase)))
    return level*(.72*pm + .24*np.sin(phase/2) + .14*edge*np.sin(phase*17.21))


def vlq(v):
    a = [v & 127]
    v >>= 7
    while v:
        a.insert(0, (v & 127) | 128)
        v >>= 7
    return bytes(a)


def midi(path, ctrl, note=False):
    # SMF 0. 120 BPM, 1000 ticks per beat. Thin equal values, retain 5 ms timing.
    data = bytearray.fromhex('00 ff 51 03 07 a1 20')
    if note:
        data.extend(bytes([0, 144, 45, 100]))
    last = 0
    prev = [-1]*3
    for i, row in enumerate(np.rint(ctrl*127).astype(int)):
        for col, value in enumerate(row):
            if value != prev[col]:
                data.extend(vlq(i*10-last)+bytes([176, 20+col, value]))
                last, prev[col] = i*10, value
    data.extend(vlq(len(ctrl)*10-last))
    if note:
        data.extend(bytes([128, 45, 0, 0]))
    for cc in (20, 21, 22):
        data.extend(bytes([176, cc, 0, 0]))
    data.extend(bytes.fromhex('ff 2f 00'))
    path.write_bytes(b'MThd'+struct.pack('>IHHH', 6, 0, 1, 1000)+b'MTrk'+struct.pack('>I', len(data))+data)


def write(path, y):
    with wave.open(str(path), 'wb') as f:
        f.setparams((1, 2, SR, 0, 'NONE', 'NONE'))
        f.writeframes(np.rint(y*32768).astype('<i2').tobytes())


def corr(a, b):
    return round(float(np.corrcoef(a, b)[0, 1]), 4)


def prepare(y):
    """Apply the common export fades and calculate a linear gain."""
    y = y.copy()
    y[:240] *= np.linspace(0, 1, 240)
    y[-960:] *= np.linspace(1, 0, 960)
    g = min(.83/abs(y).max(), .09/np.sqrt(power(y)))
    return y, g


def run(src, out):
    out.mkdir(parents=True)
    raw, edits, controls = [], [], {}
    for k in KEYS:
        p = src/(k+'.wav')
        x = read(p)
        assert x.shape == (4*SR, 2)
        r = features(x)[0]
        top = db(np.quantile(r, .99)**2)
        keep = top >= -55
        info = {}
        if keep:
            ctrl, info = extract(x)
            controls[k] = ctrl
            midi(out/(k+'.mid'), ctrl)
            midi(out/(k+'-note.mid'), ctrl, True)
            for label, v in zip(['level','color','edge'], stretch(ctrl, 4*SR).T):
                write(out/(k+'-cv-'+label+'.wav'), v*32767/32768)
            table(out/(k+'-controls.csv'), [dict(ms=i*5, level=round(a, 6), color=round(b, 6),
                                                edge=round(c, 6)) for i, (a, b, c) in enumerate(ctrl)])
        raw.append(dict(id=k, sha256=sha(p), peak_dbfs=round(db(abs(x).max()**2), 2),
                        rms_dbfs=round(db(power(x)), 2), p99_dbfs=round(top, 2),
                        included=keep, **info))
    table(out/'raw.csv', raw)
    if not controls:
        return

    def render(name, y, ctrl=None):
        y, g = prepare(y)
        path = out/(name+'.wav')
        write(path, y*g)
        z = read(path)
        match = ['', '', '']
        if ctrl is not None:
            # Compare output measurements with controls on the same timeline.
            r, c, f = features(z)
            a, b, e = ctrl.T
            use = a > .15
            match = [corr(a, r), corr(b[use], c[use]), corr(e[use], f[use])]
        edits.append(dict(id=name, frames=len(y), sha256=sha(path), gain_db=round(db(g*g), 3),
                          rms_dbfs=round(db(power(z)), 2), peak_dbfs=round(db(abs(z).max()**2), 2),
                          level_r=match[0], color_r=match[1], edge_r=match[2]))
        return z[:, 0]

    clips = {}
    sparse = []
    for k, ctrl in controls.items():
        for mode in ('simple', 'level', 'color', 'full', 'modal'):
            key = k+'-'+mode
            clips[key] = render(key, synth(ctrl, mode), ctrl)
        clips[k+'-source'] = render(k+'-source', read(src/(k+'.wav')).mean(1))
        for hop in (1, 4, 10, 20, 40):
            idx = np.unique(np.r_[np.arange(0, len(ctrl), hop), len(ctrl)-1])
            points = np.rint(127*ctrl[idx])/127
            reconstructed = np.column_stack([np.interp(np.arange(len(ctrl)), idx, col)
                                             for col in points.T])
            rmse = np.sqrt(np.mean((reconstructed-ctrl)**2, axis=0))
            sparse.append(dict(id=k, spacing_ms=5*hop, points_per_lane=len(idx),
                               level_rmse=round(rmse[0], 5), color_rmse=round(rmse[1], 5),
                               edge_rmse=round(rmse[2], 5)))
            if hop in (4, 20):
                key = k+'-grid'+str(5*hop)
                clips[key] = render(key, synth(reconstructed, 'full'), ctrl)
        for suffix, v in [('reverse', ctrl[::-1]), ('fast', ctrl[::2])]:
            clips[k+'-'+suffix] = render(k+'-'+suffix, synth(v, 'full', len(v)*HOP), v)
    table(out/'resolution.csv', sparse)
    if {'R2', 'M1'} <= controls.keys():
        c = controls['R2'].copy()
        c[:, 1] = controls['M1'][:, 1]
        clips['cross'] = render('cross', synth(c, 'full'), c)
        order = ['R2-source','R2-simple','R2-level','R2-color','R2-full','R2-modal',
                 'M1-source','M1-full','cross','R2-reverse','R2-fast',
                 'R2-grid100','R2-grid20','R2-full']
        preview, cues = [], []
        for key in order:
            cues.append(dict(start_ms=sum(map(len, preview))//48, id=key))
            preview.extend([clips[key], np.zeros(12000)])
        write(out/'Handoff-03.wav', np.concatenate(preview))
        table(out/'timeline.csv', cues)
    table(out/'edits.csv', edits)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path)
    p.add_argument('output', type=Path)
    args = p.parse_args()
    run(args.source, args.output)

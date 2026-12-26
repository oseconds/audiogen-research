"""Compare direct generation, rate tuning and a separate pitched body."""
import argparse
import csv
import hashlib
import wave
from pathlib import Path

import numpy as np
from scipy.signal import resample_poly

from measure import SR, read, mono

MS = SR // 1000


def db(a):
    return 20 * np.log10(max(1e-10, float(a)))


def spectrum(x):
    b = x[45*MS:205*MS]
    z = np.abs(np.fft.rfft(b * np.hanning(len(b)), n=SR))
    peak = 60 + np.argmax(z[60:1501])
    return peak, db(z[110] / max(1e-10, z[peak]))


def metrics(x):
    freq, rel = spectrum(x)
    env = np.sqrt(np.mean(x[:len(x)//MS*MS].reshape(-1, MS)**2, axis=1))
    return dict(peak_ms=env.argmax(), last30_ms=np.flatnonzero(env >= env.max()*10**(-1.5))[-1],
                body_peak_hz=freq, rel110_db=rel, body_dbfs=db(np.mean(env[45:205]**2)**.5),
                tail_dbfs=db(np.mean(env[300:600]**2)**.5))


def table(path, rows):
    with path.open('x', newline='') as f:
        w = csv.DictWriter(f, fieldnames=rows[0], lineterminator='\n')
        w.writeheader()
        for row in rows:
            w.writerow({k: round(float(v), 4) if isinstance(v, (float, np.floating)) else v
                        for k, v in row.items()})


def save(path, x):
    assert abs(x).max() < 1
    with wave.open(str(path), 'wb') as w:
        w.setparams((1, 2, SR, 0, 'NONE', 'NONE'))
        w.writeframes(np.rint(x*32768).astype('<i2').tobytes())


def hybrid(hit, length, hz):
    t = np.arange(300*MS)/SR
    layer = np.zeros_like(t)
    layer[:length*MS] = hit[:length*MS]
    if length:
        layer[(length-4)*MS:length*MS] *= np.linspace(1, 0, 4*MS)
    body = 0.65*np.sin(2*np.pi*hz*t)*(1-np.exp(-t/.003))*np.exp(-t/.080)
    body[-20*MS:] *= np.linspace(1, 0, 20*MS)
    return np.pad(layer+body, (0, 300*MS)), (db(np.linalg.norm(layer)/np.linalg.norm(hit[:300*MS])) if length else '')


def run(src, out):
    out.mkdir(parents=True)
    raw, edits, sounds = [], [], {}

    def render(name, x, kept=''):
        gain = 10**(-4/20) / abs(x).max()
        path = out / (name+'.wav')
        save(path, x*gain)
        sounds[name] = y = read(path)[:, 0]
        edits.append(dict(id=name, gain_db=db(gain), contact_energy_db=kept,
                          frames=len(y), **metrics(y), sha256=hashlib.sha256(path.read_bytes()).hexdigest()))

    for name in ('A1', 'B1', 'C1', 'A2', 'B2', 'C2'):
        path = src / (name+'.wav')
        x = read(path)
        assert x.shape == (72000, 2) and np.any(x)
        env = np.sqrt(np.mean(x.reshape(1500, -1)**2, axis=1))
        onset = np.flatnonzero(env >= env.max()*10**(-24/20))[0]
        hit = x[onset*MS:].mean(1)
        assert len(hit) >= 600*MS
        use = db(env.max()) >= -35
        raw.append(dict(id=name, sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                        max1ms_dbfs=db(env.max()), mono_db=mono(x), start_frame=onset*MS,
                        included=use, **metrics(hit)))
        if not use:
            continue
        render(name+'-direct', hit)
        peak, _ = spectrum(hit)
        shifted = resample_poly(hit, int(peak), 110)
        render(name+'-rate', shifted)
        cropped = shifted[:300*MS].copy()
        cropped[-20*MS:] *= np.linspace(1, 0, 20*MS)
        render(name+'-rate-cut', np.pad(cropped, (0, 300*MS)))
        for length in (12, 35, 85):
            for hz in (110, 165):
                y, kept = hybrid(hit, length, hz)
                render(f'{name}-{length}-{hz}', y, kept)

    body, _ = hybrid(np.zeros(300*MS), 0, 110)
    render('body-only', body)
    table(out/'raw.csv', raw)
    table(out/'edits.csv', edits)
    order = ['A1-direct', 'B1-direct', 'C1-direct', 'B1-rate',
             'B1-rate-cut', 'body-only', 'B1-12-110',
             'B1-35-110', 'B1-85-110', 'B1-35-165', 'A1-35-110', 'C1-35-110']
    if all(k in sounds for k in order):
        demo = np.zeros(14400*MS)
        for i, k in enumerate(order):
            start = (100+1200*i)*MS
            b = sounds[k][:MS*1050].copy()
            b[-MS*20:] *= np.linspace(1, 0, MS*20)
            demo[start:start+len(b)] = b
        save(out/'Handoff-01.wav', demo)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path)
    p.add_argument('output', type=Path)
    args = p.parse_args()
    run(args.source, args.output)

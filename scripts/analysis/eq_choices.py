"""Compare where to change the balance of two mono layers. No audio generation service needed."""
import argparse
import hashlib
from pathlib import Path

import numpy as np
from scipy.signal import lfilter, resample_poly

from measure import SR, power, read
from motion import db, table, write


def bell(x, gain_db, hz=600, q=2):
    # Reciprocal peaking biquads. A sign flip in gain interchanges numerator and denominator.
    w = 2*np.pi*hz/SR
    alpha = np.sin(w)/(2*q)
    a = 10**(gain_db/40)
    def coefficients(v):
        return [1+v, -2*np.cos(w), 1-v]
    return lfilter(coefficients(alpha*a), coefficients(alpha/a), x)


def band(x, lo, hi):
    f = np.fft.rfftfreq(len(x), 1/SR)
    z = np.fft.rfft(x)
    return np.sum(abs(z[(lo <= f) & (f < hi)])**2)


def peak(x):
    return db(np.max(abs(resample_poly(x, 4, 1)))**2)


def main(bass_path, ring_path, out):
    x, y = read(bass_path), read(ring_path)
    if x.shape != y.shape or x.shape[1] != 1 or min(power(x), power(y)) <= 0:
        raise ValueError('Supply two equal-length non-silent mono 48 kHz PCM16 WAVs')
    x, y = x[:, 0], y[:, 0]
    g = 10**(6/20)
    passes = [
        ('original', x, y),
        ('master-boost', bell(x, 6), bell(y, 6)),
        ('ring-boost', x, bell(y, 6)),
        ('bass-cut', bell(x, -6), y),
        ('bass-down', x/g, y),
        ('ring-up', x, y*g),
    ]
    # Fix the audition gain across the whole set after matching mix RMS to the original.
    ref = power(x+y)
    if ref == 0:
        raise ValueError('The reference mix cancels completely')
    match = [np.sqrt(ref/power(a+b)) for _, a, b in passes]
    trim = 10**((-3-max(peak((a+b)*m) for (_, a, b), m in zip(passes, match)))/20)
    out.mkdir(parents=True)
    rows, audio = [], []
    for (name, a, b), m in zip(passes, match):
        mixed = a+b
        listen = mixed*m*trim
        audio.append(listen)
        write(out/(name+'.wav'), listen)
        data = dict(id=name, band_ratio_db=db(band(b, 500, 700)/band(a, 500, 700)),
                    pre_rms_dbfs=db(power(mixed)), pre_peak4x_dbfs=peak(mixed),
                    match_db=db(m*m), matched_peak4x_dbfs=peak(mixed*m),
                    matched_sub_delta_db=db(band(mixed*m, 40, 130)/band(x+y, 40, 130)),
                    common_trim_db=db(trim*trim))
        rows.append({k: round(v, 5) if k != 'id' else v for k, v in data.items()})
    table(out/'passes.csv', rows)
    table(out/'inputs.csv', [dict(role=k, frames=len(x), sha256=hashlib.sha256(p.read_bytes()).hexdigest())
                             for k, p in [('bass', bass_path), ('ring', ring_path)]])
    # Fader null test plus an exact complementary split boost vs cut-and-makeup test.
    # b = chosen band contribution. x - b is its sample-wise residual.
    b = (bell(x, 6)-x)/(g-1)
    rest = x-b
    results = [
        ('faders', audio[4], audio[5]),
        ('complementary', rest+g*b, g*(rest/g+b)),
        ('two_bell_placements', audio[2], audio[3]),
    ]
    checks = []
    for name, a, c in results:
        err = np.max(abs(a-c))
        checks.append(dict(comparison=name, max_abs_error=f'{err:.8g}'))
        if name != 'two_bell_placements':
            np.testing.assert_allclose(a, c, atol=1e-12, rtol=0)
    table(out/'null.csv', checks)
    # Five slots. The two fader choices null, so only one is included.
    write(out/'EQ-Choices.wav', np.concatenate([np.r_[a, np.zeros(SR//4)] for a in audio[:5]]))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for field in ('bass', 'ring', 'output'):
        parser.add_argument(field, type=Path)
    args = parser.parse_args()
    main(args.bass, args.ring, args.output)

"""Small-signal, mono, pre-limiter response of the Hwimori v9 master branches."""
import argparse
import csv
from pathlib import Path

import numpy as np
from scipy.signal import butter, freqz

from eq_phase import response, SR


def shelf(f, hz, rs, gain, high=False):
    # RBJ shelving form used in BLowShelf and BHiShelf, with reciprocal slope.
    w = 2*np.pi*hz/SR
    a = 10**(gain/40)
    k = np.sqrt(a)*np.sin(w)*np.sqrt((a+1/a)*(rs-1)+2)
    s = 1 if high else -1
    p, m = a+1, a-1
    c = np.cos(w)
    b = a*np.array([p+s*m*c+k, -2*(p*c+s*m), p+s*m*c-k])
    d = [p-s*m*c+k, -2*(p*c-s*m), p-s*m*c-k]
    return freqz(b, d, worN=f, fs=SR)[1]


def run(output):
    f = np.arange(20, 501)
    def filt(hz, kind='lowpass'):
        return freqz(*butter(2, hz, btype=kind, fs=SR), worN=f, fs=SR)[1]

    def mid(hz, rq, gain):
        return response('MidEQ', hz, rq, gain, f)

    def db(x):
        return 20*np.log10(np.maximum(abs(x), 1e-12))

    lo, hi = filt(165), filt(165, 'highpass')
    i = 165-20
    assert abs(lo[i]+hi[i]) < 1e-9
    assert abs(abs(lo[i])-2**-.5) < 1e-9
    low_eq = shelf(f, 62, .82, 1) * mid(108, 1.10, 1.2)
    upper92 = (hi * mid(580, 1.35, -1.4) * mid(2600, 1.35, -1.4)
               * shelf(f, 7200, .90, -1.4, True) * filt(12500) * 1.18)
    upper93 = (hi * mid(250, 1.20, -1.2) * mid(580, 1.35, -1.8)
               * mid(2600, 1.35, -1.5) * shelf(f, 7200, .90, -1.6, True) * filt(12500))
    rows = []
    for name, low, high, makeup in [
            ('v9.2', lo*.90*low_eq, upper92, 1.56),
            ('v9.2-low-eq-bypassed', lo*.90, upper92, 1.56),
            ('v9.2-magnitude-only', lo*.90*abs(low_eq), upper92, 1.56),
            ('v9.3', lo*.96, upper93, 1.66)]:
        total = db((low+high)*makeup)
        loss = db((low+high)/(abs(low)+abs(high)))
        j = np.argmin(total)
        rows.append(dict(path=name, makeup=makeup, min_hz=f[j], min_db=round(total[j], 3),
                         **{f'db_{hz}hz': round(total[hz-20], 3) for hz in (62, 108, 153, 165, 185)},
                         phase_gap_165_deg=round(abs(np.angle(low[i]/high[i], deg=True)), 3),
                         cancellation_165_db=round(loss[i], 3)))
    with output.open('x', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0], lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    run(parser.parse_args().output)

"""Frequency responses and normalized parallel cancellation for two bell EQ designs."""
import argparse
import csv
from pathlib import Path

import numpy as np
from scipy.signal import freqz

from eq_choices import SR, bell


def response(model, hz, rq, gain, f):
    w = 2*np.pi*hz/SR
    a = 10**(gain/40)
    if model == 'reciprocal':
        width = np.sin(w)*rq/2
        top, bottom = width*a, width/a
    elif model == 'MidEQ':
        # Steady-state transfer of SC 3.14.1 MidEQ. See the linked source in the report.
        bottom = np.tan(w*rq/2)
        top = bottom*a*a
    else:
        raise ValueError(model)

    def poly(x):
        return [1+x, -2*np.cos(w), 1-x]

    return freqz(poly(top), poly(bottom), worN=f, fs=SR)[1]


def save(path, rows):
    with path.open('x', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=rows[0], lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def run(folder):
    grid = np.arange(20, 20001)
    sweeps, mixes = [], []
    impulse = np.zeros(SR)
    impulse[0] = 1
    for model, hz, rq, gain in [('reciprocal', 600, .5, 6), ('MidEQ', 600, .5, 6),
                                ('MidEQ', 580, 1.35, 1.8)]:
        pair = {}
        for signed in (gain, -gain):
            h = response(model, hz, rq, signed, grid)
            pair[signed] = h
            if model == 'reciprocal':
                test = np.fft.rfft(bell(impulse, signed, hz, 1/rq))[grid]
                np.testing.assert_allclose(h, test, rtol=0, atol=1e-11)
            phase = np.angle(h, deg=True)
            np.testing.assert_allclose(h[hz-20], 10**(signed/20), atol=1e-10, rtol=0)
            sweeps.append(dict(model=model, center_hz=hz, rq=rq, gain_db=signed,
                               max_abs_deg=round(abs(phase).max(), 4),
                               at_500_deg=round(phase[500-20], 4),
                               at_700_deg=round(phase[700-20], 4),
                               bins_gt_3deg=np.count_nonzero(abs(phase) > 3),
                               bins_gt_10deg=np.count_nonzero(abs(phase) > 10)))
            z = h[500-20]
            for route, eq_delay, dry_delay in [('aligned', 0, 0), ('dry_late', 0, 36),
                                                ('eq_late', 36, 0)]:
                rad = 2*np.pi*500/SR
                total = z*np.exp(-1j*rad*eq_delay) + np.exp(-1j*rad*dry_delay)
                # Remove the change in maximum possible sum caused by EQ magnitude.
                relative = abs(total)/(1+abs(z))
                mixes.append(dict(model=model, center_hz=hz, rq=rq, gain_db=signed,
                                  test_hz=500, route=route, eq_delay_samples=eq_delay,
                                  dry_delay_samples=dry_delay,
                                  relative_db=round(20*np.log10(relative), 5),
                                  sum_vs_two_unity_db=round(20*np.log10(abs(total)/2), 5)))
        if model == 'reciprocal':
            np.testing.assert_allclose(pair[gain]*pair[-gain], 1, atol=1e-11, rtol=0)
    folder.mkdir(parents=True)
    save(folder/'phase.csv', sweeps)
    save(folder/'parallel.csv', mixes)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    run(parser.parse_args().output)

"""Measure the three cues from the 2026-12-26 percussion sweep."""
import argparse
import csv
import hashlib
import sys
from pathlib import Path

import numpy as np

from measure import SR, mono, power, ratio, read


def analyze(path, baseline):
    x = read(path)
    if x.shape != (4*SR, 2):
        raise ValueError('Expected 4 s stereo')
    # 5 ms non-overlapping frames, power across both channels.
    env = np.mean(x.reshape(800, -1)**2, axis=1)
    active = np.flatnonzero(env > 1e-5)
    groups = np.split(active, np.where(np.diff(active) > 20)[0]+1)
    starts = [int(g[0])*5 for g in groups if len(g)]
    spectrum = abs(np.fft.rfft(x, axis=0))**2
    hz = np.fft.rfftfreq(len(x), 1/SR)
    hits = sum(any(abs(t-target) <= 100 for t in starts) for target in (200, 1500, 2800))
    return [path.stem, hashlib.sha256(path.read_bytes()).hexdigest(),
            ' '.join(map(str, starts)), hits, len(starts)-hits, len(active)*5,
            round(ratio(power(x), 1), 3), round(mono(x), 3), round(np.corrcoef(x.T)[0, 1], 5),
            round(ratio(spectrum[hz >= 8000].sum(), spectrum.sum()), 3),
            round(ratio(power(x-baseline), power(baseline)), 3) if path.stem != 'S0' else '']


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    folder = parser.parse_args().folder
    base = read(folder/'S0.wav')
    writer = csv.writer(sys.stdout, lineterminator='\n')
    writer.writerow('id sha256 starts_ms hits extra active_ms rms_dbfs mono_db lr above8k_db residual_db'.split())
    for path in sorted(folder.glob('S?.wav')):
        writer.writerow(analyze(path, base))

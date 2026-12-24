"""Render isolated samples from an edit list without modifying the source."""
import argparse
import csv
from pathlib import Path
import wave

import numpy as np
from scipy.signal import resample_poly

from measure import SR, read


def render(source, row):
    start, size, attack, release = (int(row[k]) for k in
                                    ('start_frame', 'frames', 'fade_in', 'fade_out'))
    if min(start, attack, release) < 0 or not size or start + size > len(source) or attack + release > size:
        raise ValueError(row)
    x = source[start:start+size].copy() * 32768
    kick = row['gain_db'] == 'peak4x'
    if kick:
        x = x.mean(1, keepdims=True)
    if attack:
        x[:attack] *= np.linspace(0, 1, attack)[:, None]
    if release:
        x[-release:] *= np.linspace(1, 0, release)[:, None] ** (2 if kick else 1)
    if kick:
        x *= 20675 / np.max(abs(resample_poly(x[:, 0], 4, 1)))
        x = np.rint(x)
    else:
        x *= 10 ** (float(row['gain_db']) / 20)
        if row['source'] == 'D2':
            x = np.rint(x)
    if not np.isfinite(x).all() or x.max() > 32767 or x.min() < -32768:
        raise ValueError('Unsafe levels')
    return x.astype('<i2')


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for key in ['raw', 'edits', 'output']:
        p.add_argument(key, type=Path)
    args = p.parse_args()
    args.output.mkdir()
    current = None
    with args.edits.open() as f:
        for row in csv.DictReader(f):
            if any(Path(row[k]).name != row[k] for k in ['source', 'id']):
                raise ValueError('File stems only')
            if current != row['source']:
                current = row['source']
                source = read(args.raw / (current + '.wav'))
            x = render(source, row)
            with (args.output / (row['id'] + '.wav')).open('xb') as file:
                with wave.open(file, 'wb') as w:
                    w.setparams((x.shape[1], 2, SR, 0, 'NONE', ''))
                    w.writeframes(x.tobytes())


if __name__ == '__main__':
    main()

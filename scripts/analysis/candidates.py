"""Propose slices for sparse recordings. Review the CSV before rendering."""
import argparse
import csv
from pathlib import Path
import sys

import numpy as np

from measure import read


def candidates(x, threshold, gap):
    # Peak across both channels, so polarity cancellation cannot hide a hit.
    levels = np.max(abs(x), axis=1)
    hot = np.flatnonzero(levels > 10**(threshold/20))
    if not len(hot):
        return
    for group in np.split(hot, np.where(np.diff(hot) > gap*48)[0]+1):
        start = max(0, group[0]-144)
        stop = min(len(x), group[-1]+1+2400)
        yield start, stop-start


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('wav', type=Path)
    parser.add_argument('--threshold', type=float, default=-50, help='sample peak dBFS')
    parser.add_argument('--gap', type=int, default=160, help='minimum quiet time in ms')
    args = parser.parse_args()
    if args.gap < 53:
        parser.error('Allow at least 53 ms for handles')
    writer = csv.writer(sys.stdout, lineterminator='\n')
    writer.writerow('id source start_frame frames fade_in fade_out gain_db'.split())
    for i, (start, length) in enumerate(candidates(read(args.wav), args.threshold, args.gap), 1):
        writer.writerow([f'{args.wav.stem}-{i:02}', args.wav.stem, start, length,
                         min(24, length//4), min(960, length//2), 0])

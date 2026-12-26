"""Verify generated MIDI files, their timing, and controller values against the CSV exports."""
import csv
from pathlib import Path
import struct
import sys
import numpy as np


def number(buf):
    v = 0
    while True:
        b = next(buf)
        v = v*128 + b%128
        if b < 128:
            return v


def verify(folder):
    count = 0
    for path in folder.glob('*-controls.csv'):
        rows = list(csv.DictReader(path.open()))
        reference = np.array([[float(r[k]) for k in ('level', 'color', 'edge')] for r in rows])
        assert [int(r['ms']) for r in rows] == list(range(0, 4000, 5))
        for note in [False, True]:
            suffix = '-note.mid' if note else '.mid'
            data = (folder/(path.name.split('-')[0]+suffix)).read_bytes()
            assert data[:22] == b'MThd'+struct.pack('>IHHH', 6, 0, 1, 1000)+b'MTrk'+struct.pack('>I', len(data)-22)
            assert data[22:29] == bytes.fromhex('00 ff 51 03 07 a1 20')
            stream = iter(data[29:])
            rows_out = np.zeros((801, 3))
            notes = []
            tick = 0
            while True:
                tick += number(stream)
                status, a, b = next(stream), next(stream), next(stream)
                assert tick % 10 == 0 and tick <= 8000
                if status == 255:
                    assert (a, b, tick) == (47, 0, 8000)
                    break
                if status == 176:
                    assert 20 <= a <= 22 and b < 128
                    rows_out[tick//10:, a-20] = b/127
                else:
                    notes.append((tick, status, a, b))
            assert notes == ([(0, 144, 45, 100), (8000, 128, 45, 0)] if note else [])
            assert not list(stream) and np.all(rows_out[-1] == 0)
            assert abs(rows_out[:-1]-reference).max() <= .5/127 + 1e-6
            count += 1
    assert count
    print('Verified', count, 'MIDI files')


if __name__ == '__main__':
    verify(Path(sys.argv[1]))

"""Offline slice and microloop study. Only reads existing WAVs."""
import argparse
import csv
from pathlib import Path
import wave

import numpy as np
from scipy.signal import butter, sosfilt

from measure import SR, read


def save(path, x):
    if np.max(np.abs(x)) >= 1:
        raise ValueError('Insufficient headroom')
    with wave.open(str(path), 'wb') as w:
        w.setparams((1, 2, SR, 0, 'NONE', ''))
        w.writeframes(np.rint(x * 32768).astype('<i2').tobytes())


def table(path, rows):
    with path.open('w') as file:
        writer = csv.DictWriter(file, rows[0].keys(), lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('session', type=Path)
    p.add_argument('out', type=Path)
    args = p.parse_args()
    args.out.mkdir()
    cuts, loops, audition = [], [], []

    def take(name, x, fade, include):
        # Peak match only the exported copies. Keep a short fade at both ends.
        y = x.copy()
        y[:fade] *= np.linspace(0, 1, fade)
        y[-fade:] *= np.linspace(1, 0, fade)
        y *= 0.55 / abs(y).max()
        save(args.out / (name+'.wav'), y)
        if include:
            audition.append(np.pad(y, (0, SR-len(y))))

    for i in range(1, 9):
        name = f'D2-{i:02}'
        x = read(args.session / 'derived' / (name+'.wav')).mean(1)
        peak = int(abs(x).argmax())
        take(name+'-full', x, 24, i in (1, 6, 8))
        for ms in (18, 26, 32):
            n = ms * 48
            cuts.append(dict(source=name, split_frame=n, split_ms=ms, peak_frame=peak,
                             peak_in_head=int(peak < n),
                             head_energy_pct=round(100 * sum(x[:n]**2)/sum(x**2), 3)))
            for role, part in [('head', x[:n]), ('body', x[n:])]:
                take(f'{name}-{ms}ms-{role}', part, 24, ms == 26 and i in (1, 6, 8))

    grain = read(args.session / 'raw/D3.wav').mean(1)
    for second in (6.1, 9.0):
        start = round(second * SR)
        take(f'D3-{second}-context', grain[start:start+38400], 480, True)
        for label, frames in [('26ms', 1248), ('55Hz', round(SR/55)), ('80Hz', round(SR/80))]:
            block = grain[start:start+frames].copy()
            # Blend the lead-in from one period later to preserve the loop length.
            n = 96
            tail = grain[start+frames:start+frames+n]
            blend = np.linspace(0, 1, n)
            block[:n] = tail * (1-blend) + block[:n] * blend
            block -= block.mean()
            spectrum = abs(np.fft.rfft(block))
            strongest = int(spectrum[1:].argmax()+1)
            rate = SR/frames
            loops.append(dict(source='D3', label=label, start_frame=start, period_frames=frames,
                              repetition_hz=round(rate, 4), strongest_bin=strongest,
                              strongest_hz=round(rate*strongest, 3),
                              first_vs_strongest_db=round(20*np.log10(spectrum[1]/spectrum[strongest]), 2)))
            take(f'D3-{second}-'+label, np.resize(block, 38400), 480, True)
    table(args.out / 'splits.csv', cuts)
    table(args.out / 'loops.csv', loops)
    preview = sosfilt(butter(6, 11000, fs=SR, output='sos'), np.concatenate(audition))
    save(args.out / 'Atelier-01.wav', preview * 0.32)


if __name__ == '__main__':
    main()

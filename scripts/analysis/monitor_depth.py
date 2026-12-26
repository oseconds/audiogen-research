"""Compare channel balance, delay, M/S width and a sum-fed synthetic room."""
from pathlib import Path
import argparse
import csv

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, fftconvolve, sosfilt

FS = 48000
N = 3 * FS
D = 864


def rms(x):
    return np.sqrt(np.mean(x*x))


def db(ratio):
    return 20 * np.log10(max(1e-12, ratio))


def source(path):
    if path is None:
        t = np.arange(2*FS) / FS
        x = np.random.default_rng(73).standard_normal(len(t)) * np.exp(-6*(t % 0.5))
    else:
        rate, raw = wavfile.read(path)
        if rate != FS or raw.dtype != np.int16 or raw.shape not in [(4*FS,), (4*FS, 2)]:
            raise ValueError("Use a four-second 48 kHz mono or stereo PCM16 WAV")
        x = raw[2*FS:].reshape(-1, 1 if raw.ndim == 1 else 2).mean(axis=1) / 32768
    x[:480] *= np.linspace(0, 1, 480)
    x[-960:] *= np.linspace(1, 0, 960)
    if rms(x) == 0:
        raise ValueError("Empty second half")
    return np.pad(x, (0, FS))


def width(y, k):
    mid = y.mean(axis=1)
    side = (y[:, 0] - y[:, 1]) * (k / 2)
    return np.column_stack((mid+side, mid-side))


def room_pair():
    rng = np.random.default_rng(17)
    t = np.arange(19200) / FS
    env = (t >= .009) * 10**(-3*t/.32)
    bp = butter(2, [260, 3600], fs=FS, btype="bandpass", output="sos")
    ir = sosfilt(bp, rng.standard_normal((2, len(t))) * env)
    return ir / np.linalg.norm(ir, axis=1, keepdims=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("out", type=Path)
    p.add_argument("--input", type=Path)
    args = p.parse_args()
    x = source(args.input)
    dry = np.column_stack((x, np.roll(x, D)))
    m = dry.mean(axis=1)
    ir = room_pair()

    def wet(z):
        return np.column_stack([fftconvolve(z, h)[:N] for h in ir])

    def duplicate(z):
        return np.column_stack((z, z))

    a = wet(m)
    b = wet(x)
    delayed_room = (b + np.roll(b, D, axis=0)) / 2
    assert np.max(np.abs(a - delayed_room)) < 1e-11
    narrow = width(dry, .25)
    an = width(a, .56)
    bn = width(b, .56)
    assert np.allclose(m, narrow.mean(axis=1), atol=1e-12, rtol=0)
    assert np.allclose(a.mean(axis=1), an.mean(axis=1), atol=1e-12, rtol=0)
    left = np.column_stack((x, x * .25))
    # Match the two wet alternatives at their narrow outputs for the listening copy.
    # The width pairs and folds each keep their parent gain.
    pairs = [
        ("left", left, left), ("right", left[:, ::-1], left),
        ("offset", dry, dry), ("offset_narrow", narrow, dry),
        ("fold_offset", duplicate(m), dry),
        ("fold_narrow", duplicate(narrow.mean(axis=1)), dry),
        ("room_offset", a, an), ("room_offset_narrow", an, an),
        ("room_no_offset_narrow", bn, bn), ("dry_center", duplicate(x), dry)
    ]
    gains = [rms(x) / rms(ref) for _, _, ref in pairs]
    common = .78 / max(np.max(np.abs(y))*g for (_, y, _), g in zip(pairs, gains))
    rows, clips = [], []
    for i, ((name, y, _), g) in enumerate(zip(pairs, gains)):
        clip = y*g*common
        mid = clip.mean(axis=1)
        rows.append(dict(start_s=i*3, name=name, gain_db=round(db(g*common), 6),
                         lr_corr=round(np.corrcoef(clip.T)[0, 1], 6),
                         fold_db=round(db(rms(mid)/rms(clip)), 6),
                         rms_dbfs=round(db(rms(clip)), 6),
                         mid_dbfs=round(db(rms(mid)), 6)))
        clips.append(np.rint(32768*clip).astype("<i2"))
    assert np.array_equal(clips[4], clips[5])
    args.out.mkdir(parents=True, exist_ok=False)
    with (args.out / "depth.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    wavfile.write(args.out / "Monitor-Depth.wav", FS, np.concatenate(clips))


if __name__ == "__main__":
    main()

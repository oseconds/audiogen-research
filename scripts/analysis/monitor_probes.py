"""Prepare short diagnostic WAVs for a hidden-order audio-input check."""
from pathlib import Path
import argparse
import csv
import random
import secrets

import numpy as np
from scipy.io import wavfile

RATE = 48000


def burst(hz, count):
    x = np.zeros(RATE)
    t = np.arange(9600) / RATE
    b = 0.04 * np.sin(2 * np.pi * hz * t) * np.hanning(len(t))
    for j in range(count):
        start = 4800 + 14400 * j
        x[start:start+len(b)] = b
    return x


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--seed", type=int)
    args = parser.parse_args()
    folder = args.folder
    folder.mkdir(parents=True, exist_ok=False)
    seed = args.seed if args.seed is not None else secrets.randbits(32)
    rng = random.Random(seed)
    pans = list("LLLLRRRR")
    rng.shuffle(pans)
    bank = [(f, n) for f in [40, 500, 10000, 16000] for n in [1, 2, 3]]
    bank.extend([(0, 0)] * 3)
    rng.shuffle(bank)
    with (folder / "key.csv").open("w", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["seed", "file", "slot", "channel", "hz", "count"])
        for name in ["pan", "a", "b", "c"]:
            clips = []
            if name == "pan":
                trials = [(p, 500, 1) for p in pans]
            else:
                i = 5 * "abc".index(name)
                trials = [("M", f, n) for f, n in bank[i:i+5]]
            for j, (p, hz, n) in enumerate(trials):
                x = burst(hz, n)
                if p != "M":
                    x = np.column_stack((x * (p == "L"), x * (p == "R")))
                clips.append(x)
                writer.writerow([seed, name, j+1, p, hz, n])
            pcm = np.rint(np.concatenate(clips) * 32768).astype("<i2")
            wavfile.write(folder / (name + ".wav"), RATE, pcm)
            if name == "pan":
                for i in range(2):
                    wavfile.write(folder / f"chan{i}.wav", RATE, pcm[:, i].copy())
                    wavfile.write(folder / f"pan{4*i}.wav", RATE, pcm[4*i*RATE:4*(i+1)*RATE])
            else:
                wavfile.write(folder / f"half{name}.wav", RATE // 2, pcm)


if __name__ == "__main__":
    main()

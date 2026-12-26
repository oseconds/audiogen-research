"""Build one hidden, five-word transport probe with a continuous quiet bed."""
import argparse
import hashlib
import random
import subprocess
from pathlib import Path

import numpy as np
from scipy.io import wavfile

WORDS = 'banana orange purple seven tiger camera mountain zebra coffee yellow summer rocket rabbit apple window candle melon blue paper monkey winter computer elephant spider piano'.split()


def make(path, seconds, rate, channels, kbps, seed):
    if path.exists() or path.with_suffix('.key').exists():
        raise FileExistsError(path)
    words = random.Random(seed).sample(WORDS, 5)
    n = round(rate*seconds)
    starts = np.linspace(round(.15*rate), n-rate, 5).round().astype(int)
    if min(np.diff(starts)) < rate:
        raise ValueError('Use at least six seconds')
    x = np.random.default_rng(seed).normal(0, .001, n)
    for i, word in zip(starts, words):
        pcm = subprocess.check_output(['ffmpeg','-v','error','-f','lavfi','-i',
                                      f'flite=text={word}:voice=slt','-ar',str(rate),'-f','s16le','-'])
        y = np.frombuffer(pcm, '<i2').astype(float)
        y = y[np.argmax(abs(y)>50):][:rate]
        x[i:i+len(y)] += y*.28/max(abs(y))
    y = np.rint(32767*x).astype('<i2')
    if channels == 2:
        y = np.column_stack((y, y))
    if path.suffix == '.mp3':
        subprocess.run(['ffmpeg','-v','error','-f','s16le','-ar',str(rate),'-ac',str(channels),
                        '-i','-','-c:a','libmp3lame','-b:a',f'{kbps}k',str(path)],
                       input=y.tobytes(),check=True)
    else:
        wavfile.write(path, rate, y)
    path.with_suffix('.key').write_text(' '.join(words)+'\n')
    print(path.name, seconds, rate, channels, kbps if path.suffix=='.mp3' else 0,
          seed, path.stat().st_size, hashlib.sha256(path.read_bytes()).hexdigest())


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('path', type=Path)
    p.add_argument('seconds', type=float)
    p.add_argument('rate', type=int)
    p.add_argument('channels', type=int, choices=(1,2))
    p.add_argument('kbps', type=int)
    p.add_argument('seed', type=int)
    make(**vars(p.parse_args()))

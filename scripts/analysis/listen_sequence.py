"""Reorder the same pre-rendered plain WAV pairs into a single forty-second item."""
import argparse
import csv
from pathlib import Path
import numpy as np
from scipy.io import wavfile
from listen_mix import SR, digest

def make(folder, seed):
    rows = [r for r in csv.DictReader((folder/'trials.csv').open()) if r['mode']=='full']
    rng = np.random.default_rng(seed)
    audio = []
    order = rng.permutation(16)
    flips = rng.permutation([0,1]*8)
    for idx, flip in zip(order, flips):
        r = rows[idx]
        p = folder/r['file']
        assert digest(p)==r['sha256']
        y = wavfile.read(p)[1].reshape(4,2,-1)[int(r['slot'])-1]
        audio.append((y[::-1] if flip else y).ravel())
    out = folder/'sequence.wav'
    if out.exists():
        raise FileExistsError(out)
    wavfile.write(out,SR,np.concatenate(audio))
    with (folder/'sequence.csv').open('w',newline='') as f:
        w = csv.writer(f,lineterminator='\n')
        w.writerow(['slot','trial','key','short_correct','seed','sha256'])
        for j, (idx,flip) in enumerate(zip(order,flips)):
            r = rows[idx]
            key = 'AB'['AB'.index(r['key'])^int(flip)]
            w.writerow([j+1,r['trial'],key,r['correct'],seed,digest(out)])

if __name__=='__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('folder',type=Path)
    p.add_argument('seed',type=int)
    a = p.parse_args()
    make(a.folder,a.seed)

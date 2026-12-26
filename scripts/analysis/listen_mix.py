"""v1. Matched A/B probes. Input audio stays local. Requires FFmpeg with libmp3lame."""
import argparse
import csv
import hashlib
from pathlib import Path
import subprocess

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, hilbert, sosfiltfilt, windows

SR = 48000
MODES = ('full', 'audible', 'lowpass', 'mp128', 'mp48', 'band', 'carrier')


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def filt(x, freq, kind='bandpass'):
    return sosfiltfilt(butter(4, freq, btype=kind, fs=SR, output='sos'), x)


def render(x, mode, t):
    if mode == 'audible':
        return filt(x, [20, 20000])
    if mode == 'lowpass':
        return filt(x, 11000, 'lowpass')
    if mode in ('band', 'carrier'):
        band = filt(x, [72, 96])
        if mode == 'carrier':
            return abs(hilbert(band))*np.sin(2*np.pi*650*t)
        return band
    return x


def sources(paths):
    if paths:
        if len(paths) != 2:
            raise ValueError('Pass zero or two mono or stereo source WAVs')
        for p in paths:
            sr, x = wavfile.read(p)
            if sr != SR or x.dtype != np.int16 or len(x) < 8*SR or x.ndim > 2:
                raise ValueError('Need at least eight seconds, PCM16 at 48 kHz')
            if x.ndim == 2 and x.shape[1] > 2:
                raise ValueError('Only mono or stereo')
            yield digest(p), x.astype(float).reshape(len(x), -1).mean(1) / 32768
    else:
        for i in range(2):
            x = np.random.default_rng(i).standard_normal(8*SR)
            yield 'fixture-'+str(i), filt(x, [30, 6000]) + 3*filt(x, [45, 145])


def pair(x, i, db, t):
    # Exactly the same masker in A and B. Only the added reference tone changes.
    bed = x[i*SR:(i+1)*SR]
    rms = np.mean(bed**2)**.5
    if rms < 1e-6:
        raise ValueError('Silent source window')
    bed = bed*.045/rms
    tone = .028*np.sin(2*np.pi*83*t)
    dip = np.zeros_like(t)
    for onset in (.11, .39, .67):
        u = (t-onset)/.21
        dip += np.where((u>=0) & (u<1), np.sin(np.pi*u)**2, 0)
    fade = windows.tukey(SR, .06)
    return [(bed+tone*g)*fade for g in (1, 10**(-db*dip/20))]


def build(out, seed, paths):
    out.mkdir(parents=True, exist_ok=False)
    rng = np.random.default_rng(seed)
    t = np.arange(SR)/SR
    trials = [(sha, i, db, pair(x, i, db, t)) for sha, x in sources(paths)
              for i, db in enumerate([6,12]*4)]
    scale = min(1, .8/max(abs(y).max() for *_, ab in trials for y in ab))
    rows = []
    for block, mode in enumerate(rng.permutation(MODES)):
        letter = chr(65+block)
        order = rng.permutation(len(trials))
        swap = rng.permutation([0,1]*8)
        for group in range(4):
            audio, meta = [], []
            for j in range(4):
                k = group*4+j
                idx = order[k]
                sha, i, db, ab = trials[idx]
                for y in ab[::(-1 if swap[k] else 1)]:
                    audio.extend([render(y*scale,mode,t),np.zeros(SR//4)])
                meta.append([j+1,idx,sha,i*SR,db,'A' if swap[k] else 'B'])
            y = np.concatenate(audio)
            if max(abs(y)) >= 1:
                raise ValueError('Overload')
            pcm = np.rint(y*32767).astype('<i2')
            p = out/(letter+str(group))
            if mode.startswith('mp'):
                p = p.with_suffix('.mp3')
                subprocess.run(['ffmpeg','-v','error','-f','s16le','-ar',str(SR),'-ac','1',
                                '-i','-','-c:a','libmp3lame','-b:a',mode[2:]+'k',str(p)],
                               input=pcm.tobytes(),check=True)
            else:
                p = p.with_suffix('.wav')
                wavfile.write(p, SR, pcm)
            rows.extend([[p.name,mode,*m,scale,p.stat().st_size,digest(p)] for m in meta])
    with (out/'key.csv').open('w',newline='') as f:
        w = csv.writer(f,lineterminator='\n')
        w.writerow('file mode slot trial source start_frame dip_db key scale bytes sha256'.split())
        w.writerows(rows)
    (out/'answers.txt').write_text(''.join(f'{r[0]} ????\n' for r in rows[::4]))


def score(out):
    rows = list(csv.DictReader((out/'key.csv').open()))
    names = {r['file'] for r in rows}
    lines = [s.split() for s in (out/'answers.txt').read_text().splitlines()]
    ans = dict(lines)
    if len(lines) != len(names) or set(ans) != names:
        raise ValueError('Need one response per file')
    for name in names:
        if len(ans[name]) != 4 or set(ans[name])-set('AB?-'):
            raise ValueError(name)
    for row in rows:
        name = row['file']
        row['response'] = ans[name][int(row['slot'])-1]
        row['correct'] = int(row['response']==row['key'])
    for mode in MODES:
        sub = [r for r in rows if r['mode']==mode]
        print(mode, sum(r['correct'] for r in sub), '/', len(sub),
              'missing', sum(r['response'] in '?-' for r in sub))
    with (out/'trials.csv').open('w',newline='') as f:
        w = csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('action',choices=('build','score'))
    p.add_argument('out',type=Path)
    p.add_argument('sources',nargs='*',type=Path)
    p.add_argument('--seed',type=int,default=261226)
    a = p.parse_args()
    if a.action == 'build':
        build(a.out,a.seed,a.sources)
    else:
        score(a.out)

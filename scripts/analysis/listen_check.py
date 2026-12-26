"""Measure cue retention on exact renderings."""
import argparse
import csv
import subprocess
from pathlib import Path

import numpy as np

from listen_mix import SR, digest, filt, MODES


def decode(path):
    raw = subprocess.check_output(['ffmpeg','-v','error','-i',str(path),'-ar',str(SR),
                                   '-ac','1','-f','f32le','-'])
    x = np.frombuffer(raw, '<f4').astype(float)
    if len(x) != SR*10:
        raise ValueError('Decoded frame count changed')
    return x.reshape(4,2,-1)[:,:,:SR]


def projection(tone):
    t = np.arange(SR)/SR
    # Project onto three known dips with constant level removed on the interior.
    d = np.zeros(SR)
    for start in (.11, .39, .67):
        u = (t-start)/.21
        d += np.where((u>=0) & (u<1),np.sin(np.pi*u)**2,0)
    d -= np.mean(d[int(.05*SR):int(.95*SR)])
    d[(t<.05)|(t>=.95)] = 0
    return d*np.sin(2*np.pi*tone*t)


def check(folder):
    rows = list(csv.DictReader((folder/'trials.csv').open()))
    ref = {}
    files = {}
    for row in rows:
        p = folder/row['file']
        if p not in files:
            if digest(p) != row['sha256']:
                raise ValueError(f'File changed: {p.name}')
            files[p] = decode(p)
        y = files[p][int(row['slot'])-1]
        if row['mode'] == 'full':
            ref[row['trial']] = y if row['key']=='A' else y[::-1]
    for row in rows:
        mode = row['mode']
        y = files[folder/row['file']][int(row['slot'])-1]
        s = y@projection(650 if mode=='carrier' else 83)
        row['dsp'] = 'AB'[np.argmin(s)]
        row['dsp_correct'] = int(row['dsp']==row['key'])
        base = ref[row['trial']]
        a, b = y if row['key']=='A' else y[::-1]
        delta = b-a
        raw = base[1]-base[0]
        row['difference_db'] = round(10*np.log10(np.sum(delta**2)/np.sum(raw**2)),3)
        if mode == 'carrier':
            row['difference_db'] = ''
        for title, freq in [('sub',[20,120]),('air',[14000,19000])]:
            row[title+'_dbfs'] = round(10*np.log10(np.mean(filt(y,freq)**2)+1e-20),3)
    for mode in MODES:
        sub = [r for r in rows if r['mode']==mode]
        print(mode,sum(r['dsp_correct'] for r in sub),*(round(np.median(
            [float(r[k]) for r in sub if r[k]!=''] or [np.nan]),2)
            for k in ['difference_db','sub_dbfs','air_dbfs']))
    with (folder/'measured.csv').open('w', newline='') as f:
        w = csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


if __name__=='__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('folder',type=Path)
    check(p.parse_args().folder)

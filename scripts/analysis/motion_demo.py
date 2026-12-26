"""One input, two instruments. Use a synthetic test signal or a 48 kHz PCM16 WAV."""
import argparse
from pathlib import Path

import numpy as np

from motion import HOP, SR, extract, midi, prepare, read, sha, stretch, synth, table, write


def fixture():
    """An artificial friction-like gesture. No recordings or generation service required."""
    t = np.arange(4*SR)/SR
    rng = np.random.default_rng(7)
    noise = rng.standard_normal(len(t))
    dark = np.convolve(noise, np.ones(16)/4, mode='same')
    sweep = .5 - .5*np.cos(2*np.pi*t/3.8)
    bursts = [(0.65, .22), (1.38, .16), (1.89, .035), (2.07, .03),
              (2.22, .03), (2.34, .025), (2.43, .023), (3.18, .26)]
    env = sum(np.exp(-.5*((t-c)/width)**2) for c, width in bursts)
    x = env*((1-sweep)*dark + sweep*noise)
    return .7*x/np.max(np.abs(x))


def run(folder, path=None):
    if path is None:
        source = fixture()
        x = (np.rint(source*32768)/32768)[:, None]
        label = 'demo'
    else:
        x = read(path)
        label = 'R2' if path.stem == 'R2' else 'input'
    if len(x) < SR//10 or len(x) % HOP:
        raise ValueError('Use at least 100 ms and a whole number of 5 ms frames (240 samples each).')
    ctrl, info = extract(x)
    folder.mkdir(parents=True)
    if path is None:
        write(folder/'demo-source.wav', source)
    print(f'{len(ctrl)} points per lane, {info["burst_count"]} detected bursts')
    controls = folder/'controls'
    controls.mkdir()
    table(controls/(label+'-controls.csv'), [
        dict(ms=i*5, level=round(a, 6), color=round(b, 6), edge=round(c, 6))
        for i, (a, b, c) in enumerate(ctrl)])
    midi(controls/(label+'-note.mid'), ctrl, True)
    for lane, data in zip(('level', 'color', 'edge'), stretch(ctrl, len(x)).T):
        write(controls/(label+'-cv-'+lane+'.wav'), data*32767/32768)
    print('Control WAVs carry DC. Keep the controls folder off the monitor bus.')
    for mode in ('level', 'color', 'full', 'modal'):
        y, gain = prepare(synth(ctrl, mode, n=len(x)))
        p = folder/(label+'-'+mode+'.wav')
        write(p, y*gain)
        print(p.name, sha(p))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path, help='new directory')
    parser.add_argument('--input', type=Path, help='one mono or stereo 48 kHz PCM16 WAV')
    args = parser.parse_args()
    run(args.output, args.input)

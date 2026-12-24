"""Read 48 kHz PCM16 WAVs. Write measurements to stdout, never to the inputs."""
import argparse
import csv
import hashlib
from pathlib import Path
import sys
import wave

import numpy as np
from scipy.fft import rfft, rfftfreq
from scipy.signal import correlate, find_peaks, resample_poly

SR = 48000


def read(path):
    with wave.open(str(path), 'rb') as w:
        if (w.getframerate(), w.getsampwidth()) != (SR, 2) or w.getnchannels() not in (1, 2):
            raise ValueError(f'{path.name} needs 48 kHz mono/stereo PCM16')
        x = np.frombuffer(w.readframes(w.getnframes()), '<i2')
        return x.reshape(-1, w.getnchannels()).astype(float) / 32768


def power(x):
    return np.mean(abs(x) ** 2)


def ratio(num, den):
    return 10 * np.log10(num / den) if num > 0 and den > 0 else np.nan


def mono(x):
    return ratio(power(x.mean(1)), power(x))


def summary(x):
    if len(x) < 240:
        raise ValueError('Need at least 5 ms')
    a = x[:len(x)//240*240].reshape(len(x)//240, -1)
    env = np.mean(a*a, axis=1)

    def decay(level):
        if not env.max():
            return np.nan
        last = np.flatnonzero(env >= env.max()*10**(-level/10))[-1]
        return 5 * (last - env.argmax())

    result = dict(frames=len(x), channels=x.shape[1], rms_dbfs=ratio(power(x), 1),
                  peak4x_dbfs=ratio(abs(resample_poly(x, 4, 1, axis=0)).max()**2, 1),
                  rail_samples=np.count_nonzero((x == -1) | (x == 32767/32768)),
                  last20_ms=decay(20), last40_ms=decay(40))
    freq = rfftfreq(len(x), 1/SR)
    fft = np.fft.rfft(x, axis=0)
    mask = (freq >= 20) & (freq < 120)
    low = fft[mask]
    result.update(low_pct=100*np.sum(abs(low)**2)/np.sum(abs(fft)**2) if power(x) else np.nan,
                  low_peak_hz=np.nan, lr=np.nan, side_mid_db=np.nan, mono_db=np.nan,
                  low_mono_db=np.nan, phase_lr_deg=np.nan, bin_mono_db=np.nan)
    if len(low) and power(low):
        k = np.argmax(np.sum(abs(low)**2, axis=1))
        result['low_peak_hz'] = freq[mask][k]
        if x.shape[1] == 2:
            l, r = low[k]
            result.update(low_mono_db=mono(low), bin_mono_db=mono(low[k:k+1]),
                          phase_lr_deg=np.angle(l*r.conjugate(), deg=True) if l*r else np.nan)
    if x.shape[1] == 2:
        l, r = x.T
        result.update(lr=np.corrcoef(l, r)[0, 1] if l.std()*r.std() else np.nan,
                      side_mid_db=ratio(power(l-r), power(l+r)), mono_db=mono(x))
    return result


def peak(y):
    """Dominant frequency of a single steady tone, interpolated on log amplitude."""
    spec = abs(rfft(y*np.hanning(len(y)), n=4*len(y)))
    k = np.argmax(spec[1:])+1
    if k == len(spec)-1 or not spec[k]:
        return np.nan
    a, b, c = np.log(spec[k-1:k+2]+1e-12)
    return (k + .5*(a-c)/(a-2*b+c))*SR/(4*len(y))


def phase(x, end):
    y = x[-1200:] if end else x[:1200]
    t = (np.arange(len(y)) - (len(y) if end else 0))/SR
    return np.angle(np.sum(y*np.hanning(len(y))*np.exp(-2j*np.pi*880*t)), deg=True)


def tone(x, parent=None, repeat=None):
    if x.shape != (4*SR, 2):
        raise ValueError('Tone protocol requires 4 s stereo')
    y = x[:, 0]
    a = y[9600:-9600]
    f = peak(a)
    p = abs(rfft(a*np.hanning(len(a))))**2
    freq = rfftfreq(len(a), 1/SR)

    def band(hz):
        return p[abs(freq-hz) < 5].sum()

    result = dict(peak_hz=f, sd_hz=np.std([peak(z) for z in np.split(a, 36)]),
                  rms_left_dbfs=ratio(power(a), 1),
                  h2_10_dbc=ratio(sum(band(i*f) for i in range(2, 11)), band(f)),
                  outside5_dbc=ratio(p.sum()-band(f), band(f)),
                  f440_vs_880_db=ratio(band(440), band(880)),
                  join_phase_deg=None, first_quiet_ms=None, last_quiet_ms=None,
                  quiet_count_ms=None, repeat_residual_db=None)
    if parent is not None:
        quiet = np.flatnonzero(np.mean(y[:9600].reshape(-1, 48)**2, axis=1) < 1e-6)
        result.update(join_phase_deg=(phase(y, False)-phase(parent[:, 0], True)+180)%360-180,
                      first_quiet_ms=quiet[0] if quiet.size else None,
                      last_quiet_ms=quiet[-1] if quiet.size else None, quiet_count_ms=len(quiet))
    if repeat is not None:
        result['repeat_residual_db'] = ratio(power(x-repeat), power(repeat))
    return result


def period(x):
    """Strongest onset autocorrelation lag, not a meter or tempo classifier."""
    frames = np.lib.stride_tricks.sliding_window_view(x.mean(1), 1024)[::240]
    bins = abs(np.fft.rfft(frames*np.hanning(1024)))
    flux = np.maximum(0, np.diff(np.sqrt(bins), axis=0)).sum(1)
    ac = correlate(flux, flux)[len(flux)-1:]
    peaks = find_peaks(ac, distance=6)[0]
    peaks = peaks[peaks > 24]
    if not peaks.size:
        return dict(lag_ms=None, strength=None)
    lag = peaks[np.argmax(ac[peaks])]
    return dict(lag_ms=5*lag, strength=ac[lag]/ac[0])


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('mode', choices=['summary', 'tone', 'period'])
    p.add_argument('files', nargs='+', type=Path)
    p.add_argument("--historical", action="store_true", help="Use T0–T8 study roles")
    p.add_argument('--parent', type=Path, help='4 s reference for extension rows')
    p.add_argument('--repeat', type=Path, help='4 s null-test baseline')
    args = p.parse_args()
    writer = None
    for path in args.files:
        x = read(path)
        if args.mode == 'tone':
            # T0, T7 and T8 use the historical protocol when run as one batch.
            parent = args.parent if not args.historical or path.stem not in ('T0', 'T8') else None
            repeat = args.repeat if not args.historical or path.stem == "T7" else None
            row = tone(x, read(parent) if parent else None, read(repeat) if repeat else None)
        else:
            row = summary(x) if args.mode == 'summary' else period(x)
        data = dict(id=path.stem, sha256=hashlib.sha256(path.read_bytes()).hexdigest(), **row)
        if writer is None:
            writer = csv.DictWriter(sys.stdout, data.keys(), lineterminator='\n')
            writer.writeheader()
        writer.writerow({k: (f'{v:.8f}' if np.isfinite(v) else '') if isinstance(v, float)
                         else v for k, v in data.items()})


if __name__ == '__main__':
    main()

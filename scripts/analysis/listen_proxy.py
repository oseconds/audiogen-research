"""Make diagnostic listening copies from an original mono or stereo WAV."""
import argparse
import math
from pathlib import Path
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, hilbert, resample_poly, sosfiltfilt

def render(args):
    sr, data = wavfile.read(args.wav)
    if data.ndim > 2 or (data.ndim == 2 and data.shape[1] > 2):
        raise ValueError("Select a mono or stereo WAV.")
    i = round(args.start*sr)
    n = round((args.duration if args.duration is not None else
               (0.08 if args.mode == 'env' else 2))*sr)
    if i < 0 or n <= 0 or i >= len(data):
        raise ValueError("Choose a start and duration within the WAV.")
    data = data[i:i+n]
    if len(data)<64:
        raise ValueError("Choose a longer excerpt.")
    x = data.astype(float)
    if data.dtype.kind == 'u':
        x=(x-128)/128
    elif data.dtype.kind == 'i':
        x /= 2.0**(data.dtype.itemsize*8-1)
    if not np.all(np.isfinite(x)):
        raise ValueError("Non-finite samples.")
    if x.ndim==2 and x.shape[1]==2:
        l,r=x.T
        x={'left':l,'right':r,'mid':(l+r)/2,'side':(l-r)/2}[args.channel]
    elif args.channel!='mid':
        raise ValueError("Use --channel mid for mono input.")
    else:
        x=x.ravel()
    if args.band is not None:
        lo,hi=args.band
        if not (0<lo<hi<sr/2):
            raise ValueError("Band edges must be between zero and Nyquist.")
        x=sosfiltfilt(butter(4,(lo,hi),fs=sr,btype='bandpass',output='sos'),x)
    if args.mode=='env':
        x=abs(hilbert(x))
    up,down={'raw':(1,1),'half':(2,1),'quarter':(4,1),
             'fast':(1,4),'env':(args.zoom,1)}[args.mode]
    a,b=48000*up,sr*down
    g=math.gcd(a,b)
    y=resample_poly(x,a//g,b//g)
    if args.mode=='env':
        y*=np.sin(2*np.pi*830*np.arange(len(y))/48000)
    peak=float(np.max(abs(y)))
    gain=1.0
    if args.normalize:
        if peak < 1e-7:
            raise ValueError("No useful signal to normalize.")
        gain=.25/peak
    if peak*gain>1:
        raise ValueError("Output overload. Add --normalize for an isolated listening copy.")
    with args.out.open('xb') as f:
        wavfile.write(f,48000,np.rint(y*gain*32767).astype('<i2'))
    print(f'{len(x)/sr:.6f} s to {len(y)/48000:.6f} s, gain {20*math.log10(gain):+.2f} dB')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('wav',type=Path)
    p.add_argument('out',type=Path)
    p.add_argument('mode',choices=['raw','half','quarter','fast','env'])
    p.add_argument('--channel',choices=['left','right','mid','side'],default='mid')
    p.add_argument('--start',type=float,default=0)
    p.add_argument('--duration',type=float)
    p.add_argument('--zoom',type=int,choices=[4,8,16,32,64,128],default=64)
    p.add_argument('--band',type=float,nargs=2,metavar=('LOW','HIGH'))
    p.add_argument('--normalize',action='store_true')
    render(p.parse_args())

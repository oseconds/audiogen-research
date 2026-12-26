# WAV analysis and editing

Tested on Python 3.12.16 with NumPy 2.3.5 and SciPy 1.17.0. Run from the repository root. Keep audio outside the checkout. Commands read PCM16 mono or stereo WAV at 48 kHz. Editing and synthesis commands write new audio to a fresh output directory. See the [motion transfer tutorial](../../docs/motion-transfer.md) for a one-WAV example or a built-in test gesture.

```sh
python3 -m pip install numpy==2.3.5 scipy==1.17.0
python3 scripts/analysis/test_measure.py
python3 scripts/analysis/measure.py summary /path/to/take.wav
python3 scripts/analysis/measure.py period /path/to/drum-loop.wav
python3 scripts/analysis/measure.py tone /path/to/extension.wav --parent /path/to/source.wav
```

## Historical replay

The operator used `raw/{P1,P2,P3,K1,K2,T0…T8,D0…D3}.wav` and `derived/<id>.wav`. Name files using [run IDs](../../data/2026-12-24/runs.json). T0 is 00.wav in the private tone set, T8 is 08.wav. P1/P2/P3 are Tactile, Elastic and Pad Solo. K denotes edited kicks, D2 denotes the eight pad slices. Suffixes are one-based export indices. Originals are private. Regeneration requires new cut decisions.

```sh
python3 scripts/analysis/slice_wav.py /path/to/session/raw data/2026-12-24/edits.csv /path/to/session/derived
sh scripts/analysis/replay.sh /path/to/session /tmp/new-results
diff -u data/2026-12-24/tones.csv /tmp/new-results/tones.csv
```

Compare hashes first. SHA-256 covers the entire WAV, including headers. Differences in numerical libraries can affect final digits. The scripts shipped in the same commit as the tables define analysis v1. [Run checks](check_records.py) require no audio.

## Definitions

- PCM integer values divided by 32768. RMS uses mean square over time and channels. Peak uses 4× SciPy polyphase interpolation, an estimate without compliance certification. Rail counts include either integer limit. Undefined ratios are blank.
- L/R is Pearson correlation. Side/mid compares power of L−R to L+R. Mono change is 10 log10 of mean power of (L+R)/2 divided by average channel power. A negative value measures change under this fold-down convention.
- Bass uses native-length, rectangular, one-sided FFT bins from 20 inclusive to 120 Hz exclusive. Energy share uses summed squared magnitudes across channels divided by all one-sided bins with no doubling. Bin phase is arg(L × conjugate(R)) at the largest summed-power bass bin. Ignore phase where signal energy is negligible.
- Last20/40 use nonoverlapping 5 ms stereo-power frames, dropping partial frames. Count from the peak frame to the last at or above the threshold relative to that peak. These columns describe isolated hits only. Later events in a loop or sustained tones invalidate a damping interpretation.
- Period uses channel mean, 1,024-frame Hann windows, 240-frame hops and summed positive changes in square-root magnitude. Autocorrelate without mean removal, normalize by zero lag and choose the largest local maximum beyond 120 ms with 30 ms minimum peak spacing.
- Tone analysis excludes 200 ms at both ends on the left. Use a Hann window, 4× zero padding and logarithmic three-bin quadratic peak interpolation. SD is population SD of 36 nonoverlapping 100 ms estimates. Band powers use a separate native-length Hann FFT within strictly 5 Hz of the center. H2–H10 sums those harmonic bands relative to the fundamental. Outside5 includes every other bin, including harmonics.
- Join phase compares 880 Hz complex projections over the final and initial 25 ms with Hann windows and a shared time origin at the join. Quiet windows count 1 ms left-channel RMS below −60 dBFS in the first 200 ms, indexed from zero. Null residual uses full stereo difference power over baseline power. No gain adjustment or time shift.
- Edit CSV uses zero-based start frames, frame counts and fade lengths at 48 kHz. Fades are linear except kick releases (squared ramp). `peak4x` requests mono averaging and gain to a 4× peak of 20,675 PCM units. Kick and D2 exports round to nearest integer. P exports truncate toward zero.

## Check the public snapshot without recordings

```sh
python3 scripts/analysis/check_records.py
```

This checks row identities, request durations, section ordering, parent and slice references, matched controls and Markdown links. It cannot verify private audio from hashes alone. For a new run, omit the historical batch flag and pass the parent or repeat only when applicable. Use unique filename stems as IDs. Do not reuse the historical edit offsets on regenerated audio.

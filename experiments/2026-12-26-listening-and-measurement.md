# What does a mono audition miss? What does one FFT miss?

2026-12-26 KST · Review audit and two numerical controls · No new generation. [Decision guide](../docs/listening-and-measurement.md) · [Python](../scripts/analysis/review_checks.py) · [H1](../data/2026-12-26-review/H1.csv) · [S1](../data/2026-12-26-review/S1.csv)

## Listening record

These are coverage limits, not a claim that every derived file was heard. “Rechecked” describes audio supplied to the model in this audit. Earlier reviews remain attributed to their study. No headphone, speaker or stereo listening test was conducted in this audit.

| Work | Audio evidence | Limit |
|---|---|---|
| [Handoff 01](2026-12-26-generation-handoff.md) | Rechecked all six originals in one 9 s mono montage and the 14.4 s edited preview in two overlapping windows | The preview aligns and peak-scales hits. Its levels cannot stand in for original levels. |
| [Handoff 02](2026-12-26-space-and-timbre.md) | Rechecked all 13 originals as seven consecutive mono chunks, then evaluated the 40 s preview in overlapping windows | Spatial width remains a stereo measurement here. The late sound between attacks is audible in mono. |
| [Handoff 03](2026-12-26-motion-transfer.md) | Earlier audio review covered six mono listening copies and the preview. Rechecked 17.00–25.25 s of the preview | The earlier source review used FFmpeg loudnorm (I −19, TP −2, LRA 7) on mono review copies. Source level measurements used untouched WAVs. |
| [EQ placement](2026-12-26-eq-placement.md) | Earlier direct mono comparison with RMS matching and common trim | No blind listening or loudness matching by a panel |
| [EQ phase](2026-12-26-eq-phase.md) and [Hwimori crossover](2026-12-26-hwimori-crossover.md) | Equations, source inspection and offline DSP only | No listening claim about the old render |
| Earlier [percussion](2026-12-24-initial-observations.md), [tones](2026-12-24-sine-latent-extension.md), [sources](2026-12-24-reference-sources.md), [slicing](2026-12-26-sample-as-instrument.md) and [cue sweep](2026-12-26-percussion-sampling.md) | See their individual logs for excerpts, notes and measurements | This audit does not verify full original playback or stereo delivery for those sessions. |

The review path used 24 kHz mono PCM16 WAV inputs. The Handoff 01 and 02 raw montages used the rounded arithmetic channel mean at 48 kHz before resampling, with no additional gain or gaps. Original byte hashes matched the recorded tables. The edited previews used FFmpeg mono conversion and resampling without additional gain. Windows started every 8 s, up to 9 s long, ending at the actual file boundary. The Handoff 03 recheck was a single 8.25 s excerpt. The model's internal representation and token use were unobserved.

## Control A — same magnitude, opposite gesture

[H1](../data/2026-12-26-space/raw.csv) is the four-second reservoir strike. Listen to its channel mean followed by its time reversal. The first sounds like a sharp knock with space trailing off. The second swells into a sudden stop. This was a direct, non-blind review of an eight-second 24 kHz mono copy.

The original and reversal each have mid RMS −35.040741 dBFS. Their largest full-file FFT magnitude discrepancy divided by the largest original bin is below 4 × 10⁻¹⁶. The largest absolute mid sample moves from index 5,682 to 186,317. A waveform, time envelope, complex phase or spectrogram can recover the time distinction. A single magnitude plot cannot decide which gesture fits a transition.

## Control B — identical mono input, different stereo energy

[S1](../data/2026-12-26/cue-sweep.csv) is a quiet, strongly anticorrelated four-second take. Compare its stereo waveform with a synthetic dual-mono version containing only its channel mean in each channel. Folding either to mono yields exactly the same samples. On the original, 93.72% of the stereo power sits in the side component and mono change is −12.02 dB. On the constructed dual mono, those figures are 0% and 0 dB. The second file simply discards the side. It does not restore lost energy. This is a numerical result, with no claim of a stereo listening test. S1's whole-file result differs from P3-22's single-bin bass loss.

## Method and replay

Both inputs were original stereo PCM16 WAVs, 48 kHz, 192,000 frames. Read-only Python 3.12.16, NumPy 2.3.5. No trim, filtering or gain adjustment for measurement. Use float64 M = (L+R)/2 and S = (L−R)/2. Side fraction is mean(S²) divided by mean((L²+R²)/2). Mono change is 10 log10 of mean(M²) divided by that same denominator. The unpadded FFT uses the complete rectangular mid window. The script checks both invariances and writes a new CSV. Use the original private takes for matching numbers, or any compatible stereo WAV with a nonzero mid to test the principle.

```sh
python3 scripts/analysis/review_checks.py path/to/H1.wav ../audit-H1.csv
python3 scripts/analysis/review_checks.py path/to/S1.wav ../audit-S1.csv
diff data/2026-12-26-review/H1.csv ../audit-H1.csv
diff data/2026-12-26-review/S1.csv ../audit-S1.csv
```

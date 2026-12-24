# Percussion one-shots, stereo phase and digital kicks

2026-12-24 KST · ChatGPT Work · OpenAI Sound / AudioGen · model version unknown. The session successfully queried history and generated audio. This update replaces the initial chat summary with same-session WAV measurements. The initial table described **edited samples**. Counts refer to extracted regions and may include multiple attacks.

**Question.** Will sparse timed cues yield separable drum hits with low mono loss? We expected one isolated attack per cue. The following five runs used text and timed sections in `generate_audio`, with no audio reference. Seed, steps, guidance and churn were omitted. The backend values are unknown.

[Exact requests reconstructed from executed calls](../data/2026-12-24/runs.json) · [Originals and SHA-256](../data/2026-12-24/raw.csv) · [Edits](../data/2026-12-24/edits.csv) · [Edited WAV measurements](../data/2026-12-24/derived.csv)

## Listening and extraction log

| ID | Original | Observation and decision |
|---|---|---|
| P1 Tactile | 24 s, 12 slots | No usable hits in slots starting at 6, 12 and 16 s. Retained nine. The 18 s playback demo re-spaced them every 2 s with 50 ms lead-in. |
| P2 Elastic | 35 s, 16 irregular cues | 16 separated events. The preview WAV was the original. Only slice P2-12 received +12 dB. P2-16 has a soft lead-in before the impact. |
| P3 Pad Solo | 29.5 s, 16 cues, requested 65 BPM | More triggers than cues. 22 regions after segmentation. P3-21 contains a late secondary event. The separate loop edit removed 2,495 leading frames and padded the end to 1,417,846 frames, eight nominal bars. That duration is an editing choice. |
| K1 | 30 s, 12 requests | Sustained bass, multiple attacks and repeated timbres despite the single-hit instruction. Selected nine regions. |
| K2 | 18 s, 12 requests | Shorter prompts and slots yielded cleaner attacks, with several perceptually similar hits. Selected three. Both wording and timing changed, so the cause is unresolved. |

For P2 and P3 the original editor flagged 10 ms blocks with either channel above 60 PCM counts, splitting when successive active block indices differed by more than 16 or 5 respectively. Trim refinements and fades followed. P1 used manual slot selection. The archived [edit list](../data/2026-12-24/edits.csv) fixes the final boundaries in frames.

## The 47 stereo slices

Medians over files. Each file contributes equally. See [DSP definitions](../scripts/analysis/README.md).

| Pack | Count | L/R correlation | Side/mid dB | Mono change dB | Last −20 / −40 dB frame after peak, ms |
|---|---:|---:|---:|---:|---:|
| P1 | 9 | 0.99995 | −46.03 | ≈0 | 155 / 310 |
| P2 | 16 | 0.99999 | −50.31 | ≈0 | 202.5 / 392.5 |
| P3 | 22 | −0.035 | +0.31 | −3.17 | 202.5 / 335 |

The highest 4× interpolated peak was −3.79 dBFS. This estimate uses a polyphase resampler. No samples reached the PCM rails. Neither result establishes the absence of upstream distortion. The 5 ms last-above-threshold statistic includes secondary hits, so it can overstate damping time. For example, P3-21 measured 1,060 ms at −20 dB.

| Slice | 20–120 Hz energy share | Strongest bin | L minus R | Mono at bin | Mono in band | Whole file |
|---|---:|---:|---:|---:|---:|---:|
| P3-21 | 81.16% | 63.92 Hz | 167.1° | −9.68 dB | −5.69 dB | −4.98 dB |
| P3-22 | 81.37% | 64.05 Hz | 153.0° | −12.02 dB | −6.24 dB | −5.21 dB |

The P3 original measured −1.91 dB across the full recording. A whole-stem measurement can hide individual bass cancellations.

## Edited kicks

K-01 through K-03 came from K2. K-04 through K-12 came from K1. We averaged L/R, faded the attack and tail, and set the 4× peak near −4 dBFS. Averaging cannot restore cancelled bass. K-05 through K-08 sounded more useful as attack layers. The 18 s demo placed each selection 1.5 s apart with 100 ms lead-in.

The original kick check used a zero-padded 48,000-point FFT and searched 25–120 Hz after editing. In K-01 through K-12 order the strongest bins were 46, 55, 30, 86, 55, 95, 51, 48, 46, 56, 52 and 32 Hz. The common CSV uses a native-length FFT and a different band. Short clips and pitch sweeps can shift the reported maximum. A spectral maximum alone cannot establish tuning.

[Next study: tone extension](2026-12-24-sine-latent-extension.md)

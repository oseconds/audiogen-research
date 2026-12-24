# Sine-tone reference extension and sampling sweep

2026-12-24 KST · ChatGPT Work · OpenAI Sound / AudioGen · model version unknown. Same-session replay on nine original WAVs. The earlier draft lacked prompts and reported only five quiet intervals. Reanalysis covers all seven extensions.

**Question.** Does a reference preserve frequency despite a conflicting caption? Does it preserve continuity at the join? A continuous oscillator should maintain level through the join.

[Exact requests T0–T8](../data/2026-12-24/runs.json) · [Tone measurements](../data/2026-12-24/tones.csv) · [Raw file identities](../data/2026-12-24/raw.csv) · [DSP methods](../scripts/analysis/README.md)

## Design

All WAVs are 4 s, 192,000 frames each. T0 requested a 440 Hz calibration tone. T1–T7 each used the **same T0 continuation state** and returned only the new four seconds. The join follows frame 191,999 of T0 at 4.000 s. T8 was a fresh generation with the same text and numeric inputs as T6. Removing the reference also changes the API operation.

Seed 4401, 48 steps, audio guidance 1.5 and churn 0 were **explicit baseline choices**. T2–T5 changed one field from T1. T6 changed only the caption. T7 repeated T1. The listening montage used 2 s excerpts at 2.25 s intervals, gain ×0.35 and 20 ms outer fades. Each extension excerpt included 0.5 s of T0 followed by 1.5 s of new audio. The metrics use untouched WAVs.

| Run | Condition | Measured frequency (Hz) | Harmonics 2–10 (dBc) | Frequency fluctuation (Hz SD) |
| --- | --- | ---: | ---: | ---: |
| T0 | Original, 440 Hz requested | 879.996 | -47.94 | 0.079 |
| T1 | Baseline DAT extension | 879.995 | -45.21 | 0.072 |
| T2 | Steps 16 | 879.995 | -45.31 | 0.091 |
| T3 | Steps 96 | 879.995 | -45.25 | 0.064 |
| T4 | Guidance 3 | 879.994 | -44.97 | 0.090 |
| T5 | Churn 40 | 879.996 | -46.32 | 0.076 |
| T6 | DAT + request change to 440 Hz | 879.995 | -45.02 | 0.074 |
| T7 | Same settings as run 01 | 879.995 | -45.13 | 0.070 |
| T8 | Same text as 06, no DAT reference | 261.593 | -32.32 | 0.056 |

## Boundary and repeatability

| Run | First through last quiet millisecond, inclusive | Total ms below −60 dBFS | 880 Hz phase difference |
|---|---|---:|---:|
| T1 | 17–121 | 105 | −0.85° |
| T2 | 18–121 | 104 | −0.62° |
| T3 | 17–112 | 96 | −1.20° |
| T4 | 17–111 | 95 | −1.43° |
| T5 | 19–132 | 113 | +0.94° |
| T6 | 17–121 | 105 | −0.59° |
| T7 | 17–121 | 105 | −1.06° |

All seven had a contiguous dip audible near the join. The 25 ms phase projection includes the falling level. A small phase difference there cannot establish uninterrupted phase during silence. The processing stage responsible for this dip is unknown.

All L/R correlations exceeded 0.999998. The stereo T7 minus T1 residual was −41.9921 dB relative to T1 without alignment or gain changes. The files differ despite identical request values. One repeat cannot characterize run-to-run variance.

T6 retained the source peak. Its 440 Hz band was 64.48 dB below the 880 Hz band. Both fresh requests missed 440 Hz. This limits claims about text control or the causal strength of the reference. Neither the measured pitch nor exposed parameter names identify a model architecture.

**Proposed follow-up.** Compare harmonic changes under a square-wave request with matched fresh controls and multiple independent sources. Treat join silence and steady-state pitch as separate outcomes.

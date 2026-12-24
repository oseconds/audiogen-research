# Sine-tone reference extension / sampling sweep — 2026-12-24

**Status:** preliminary session-reported test of Sound (AudioGen) in ChatGPT Work. Nine generated outputs were reported. Original WAVs, analysis code, and measurements are not yet committed; the table below transcribes the reported results. Treat it as a hypothesis-generating black-box experiment, not an independently replicated benchmark.

## Question

Does a signed generated-audio continuation reference preserve the base tone when sampling settings or text change? Is the waveform continuous across the extension boundary?

The starting request was a clean 440 Hz sine tone. The generated baseline actually measured approximately 880 Hz. An exact complete prompt, duration, extension boundary offset, and complete serialized settings were not recovered from the summary and must be supplied from the original experiment record before exact reproduction.

Baseline reported seed: 4401. Steps: 48. Guidance: 1.5. Churn: 0. Extension variants reference the same generated tone unless noted. Only one parameter is changed in rows 02–05.

## Reported measurements

| Run | Condition | Measured frequency (Hz) | Harmonics 2–10 (dBc) | Frequency fluctuation (Hz SD) |
| --- | --- | ---: | ---: | ---: |
| 00 | Original, 440 Hz requested | 879.996 | -47.94 | 0.079 |
| 01 | Default DAT extension | 879.995 | -45.21 | 0.072 |
| 02 | Steps 16 | 879.995 | -45.31 | 0.091 |
| 03 | Steps 96 | 879.995 | -45.25 | 0.064 |
| 04 | Guidance 3 | 879.994 | -44.97 | 0.090 |
| 05 | Churn 40 | 879.996 | -46.32 | 0.076 |
| 06 | DAT + request change to 440 Hz | 879.995 | -45.02 | 0.074 |
| 07 | Same settings as run 01 | 879.995 | -45.13 | 0.070 |
| 08 | Same text as 06, no DAT reference | 261.593 | -32.32 | 0.056 |

Reported measurement conditions: harmonics 2–10 combined; standard deviation of per-100 ms frequency estimates; 200 ms at both ends excluded. Exact estimator, alignment, FFT window and channel selection still need to be recorded.

## Temporal boundary behavior

| Extension condition | Reported duration below -60 dBFS |
| --- | ---: |
| Default | 105 ms |
| Steps 16 | 104 ms |
| Steps 96 | 96 ms |
| Guidance 3 | 95 ms |
| Churn 40 | 113 ms |

The reported test shows approximately 0.1 s of near-silence at these extension boundaries. Whether this comes from the model, the continuation interface, decoding, or another part of the pipeline is unresolved. The report also notes small phase difference immediately after the boundary, with poor amplitude continuity.

All sine-test L/R correlations were reported above 0.999998. This contrasts with some percussion examples but does not demonstrate universally stable stereo output. Same-input/same-seed rows 01 and 07 reportedly left a null-test residual of -41.99 dB relative to original RMS; sample-identical determinism was not established.

## Interpretation

- In this small test, the reference was associated with strong pitch retention even under a conflicting 440 Hz text request.
- Both the initial and no-reference controls missed the requested frequency. AudioGen should not be treated as a precision calibrated oscillator.
- Similarity of output frequencies does not prove that the actual underlying latent is unchanged. Do not infer an encoder architecture or a particular sampler from exposed parameter names.

## Follow-up experiments (proposed, not completed here)

1. Sine → square or saw texture, sweep guidance while keeping reference and seed fixed.
2. Condition on a generated reference versus matched text-only controls, across independent seeds.
3. Repeated valid extension of the same generated sound, measuring boundary dropout and cumulative drift.
4. Record exact prompts, durations, sampling settings, per-run hashes and raw waveform analysis. Compare stereo outputs and mono summation with explicitly defined metering.

Use only authorized normal generation and extension inputs. Signed continuation artifacts are not distributed or modified for this study. No public raw files attached yet.

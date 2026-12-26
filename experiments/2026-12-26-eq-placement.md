# Where should the EQ go? Subtractive EQ, local boosts and master gain

2026-12-26 KST · Production technique 01 · Offline Python DSP on two [Handoff 03](2026-12-26-motion-transfer.md) renders. No new generation. This study sits alongside the handoff series. The next handoff remains groove.

**Question.** When a metal ring is hard to follow over a bass synth, how much can its relative level change if both go through the same EQ? What happens to peaks after gain compensation?

[Production decision](../docs/production-notes.md#cut-the-competing-part-first) · [Input hashes](../data/2026-12-26-eq/inputs.csv) · [All passes](../data/2026-12-26-eq/passes.csv) · [Null checks](../data/2026-12-26-eq/null.csv) · [Script](../scripts/analysis/eq_choices.py)

For a comparison of phase at the same filter settings and the effect of branch delay, see [the follow-up test](2026-12-26-eq-phase.md).

## One phrase, six paths

Mix R2-full and R2-modal from frame zero, each at unity. The two four-second mono WAVs share the gesture from R2. They contain synthesized audio. Both have substantial energy at 500–700 Hz. The metal voice includes a 607 Hz mode. Use a deliberately audible ±6 dB peaking EQ at 600 Hz, Q 2, and change only its placement or use a fader. The ±6 dB is a demonstration setting.

| Preview start | Change | Ring / bass in 500–700 Hz | Peak before matching | Peak after matching | 40–130 Hz change after matching |
|---|---|---:|---:|---:|---:|
| 0 s | Original sum | −4.94 dB | +0.41 | +0.41 | 0.00 dB |
| 4.25 s | +6 dB bell on both | −4.32 dB | +2.21 | −0.31 | −2.47 dB |
| 8.50 s | +6 dB bell on ring | +0.98 dB | +1.76 | +0.88 | −0.87 dB |
| 12.75 s | −6 dB bell on bass | +0.36 dB | −0.03 | +0.88 | +0.86 dB |
| 17.00 s | Bass fader −6 dB | +1.06 dB | −0.53 | +2.56 | −2.88 dB |
| Same as 17 s after matching | Ring fader +6 dB | +1.06 dB | +5.47 | +2.56 | −2.88 dB |

Peaks are 4× oversampled estimates in dBFS on floating-point signals **before the shared export trim**. Positive readings would be a risk if printed directly to PCM. The actual audition files received a further common −5.561 dB for an estimated maximum of −3 dBFS before quantization. Each mix first received a single constant gain to match the original sum's whole-file RMS. This controls average power, not perceived loudness. The original WAVs remain unchanged.

## Decisions

- The shared bell changed the integrated ring/bass ratio by only 0.62 dB. A common linear EQ scales both voices equally at any single frequency. Different energy distributions inside the measured band explain why the integrated ratio can still move.
- The local boost and competing cut improved that ratio by 5.92 and 5.30 dB respectively. I heard the metallic accents more clearly on both in the mono preview. The cut retained more low-end weight at equal RMS. The fader pass changed the whole balance. These are listening impressions from one phrase, without blind scoring.
- The bass cut had a lower incoming peak than the ring boost. After matching, their peaks differed by less than 0.001 dB. Gain compensation used up that advantage. Check the actual bus after the last gain change.
- For a contrasting diagnostic, the two fader paths cancel to floating-point precision after matching. They differ only by a constant factor. A compressor, saturator or limiter between the fader and matching stage can break this equivalence. No nonlinear device was included here.

## Check the arithmetic

Let g be the linear gain of 6 dB. For any exact decomposition into a band b and its residual r, boosting the band gives r + g × b. Cutting the residual and making up the gain gives g × (r/g + b). The largest sample difference was 1.11 × 10⁻¹⁶. This is an algebra control. The script constructs b from the boosted response and subtracts it from the signal to obtain r. Independent EQ shapes need not be complementary. Boosting one stem and cutting a different stem left a maximum absolute difference of 0.144 in the matched, trimmed signals.

## Replay with or without the original pack

Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0. Run from the root with fresh output directories. Use the [standalone demo](../docs/motion-transfer.md) to try the method without any private files. Its numbers will differ.

```sh
python3 scripts/analysis/motion_demo.py ../gesture
python3 scripts/analysis/eq_choices.py ../gesture/demo-full.wav ../gesture/demo-modal.wav ../eq-demo
```

To reproduce the table, use the two unmodified edits from the private Handoff 03 pack. The original R2 request is in [requests.json](../data/2026-12-26-motion/requests.json). Verify the input hashes before comparing results.

```sh
python3 scripts/analysis/eq_choices.py edits/R2-full.wav edits/R2-modal.wav ../eq-r2
for name in inputs passes null; do diff "data/2026-12-26-eq/$name.csv" "../eq-r2/$name.csv"; done
```

The script uses equal-length 48 kHz PCM16 mono inputs, float64 processing, zero initial filter state and no extra fades. It measures full-clip one-sided FFT power summed over half-open bands, without a window or zero padding. The ring/bass ratio uses isolated stems after their respective filters. Low-end change uses the summed waveform including interference. Peak estimation uses SciPy resample_poly at 4×. Outputs are mono PCM16. The five-slot preview inserts 250 ms of silence after each example. Auditioned in mono. The script does not emulate the Hwimori crossover or master chain.

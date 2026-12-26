# AudioGen friction as control data for a synthesizer

Handoff 03 · 2026-12-26 KST · OpenAI Sound in ChatGPT Work · Six fresh Foley requests, five usable gestures, 51 mono audio edits including listening copies. All synthesis and signal measurements ran in Python.

**New here?** [Run the two voices from 17.00 and 21.25 seconds](../docs/motion-transfer.md) using a synthetic fixture or one recording. The tutorial walks through the analysis, control mapping and synthesis equations.

**Start with the amplitude curve.** It carried much of the rubber squeak's broken rhythm into a bass sound. Add a brightness curve for changing vowel-like color. Add the third curve only when you want the catches to punch through. In our patch those accents partly masked the brightness movement.

[Exact requests](../data/2026-12-26-motion/requests.json) · [Raw](../data/2026-12-26-motion/raw.csv) · [Edits](../data/2026-12-26-motion/edits.csv) · [Resolution](../data/2026-12-26-motion/resolution.csv) · [Timeline](../data/2026-12-26-motion/timeline.csv) · [Python](../scripts/analysis/motion.py) · [SuperCollider example](../examples/motion.scd)

## What should the generator do?

Ask for a gesture with changing resistance. Listen for a motion worth playing on an unrelated instrument. The exact waveform can stay out of the final mix. To test this, the synthesizers receive only three arrays of numbers. An oscillator or seeded noise produces all audible material in the resynthesized examples.

All calls used generate_audio, four seconds, 32 steps, constant audio guidance 3 and churn 0. Suffix 1 means seed 4261, suffix 2 means 4262. No sections, transcript or reference. Backend model and omitted defaults unknown. Returned format was stereo 48 kHz PCM16, 192,000 frames each. P describes a stylus and a ridged metal surface. M adds changing force, speed and two catches. R keeps those actions and swaps the material for a rubber squeegee on damp glass. These are independent generations, even at matched seeds.

| ID | 99th percentile frame RMS, dBFS | Active time, ms | Detected bursts | Observation |
|---|---:|---:|---:|---|
| P1 | −34.45 | 3930 | 13 | A succession of scrapes with wide brightness changes |
| P2 | −92.87 | — | — | Effectively silent. Excluded before normalization. |
| M1 | −40.94 | 2065 | 4 | Several separated short rasps |
| M2 | −39.08 | 2320 | 8 | Scratching in changing groups |
| R1 | −26.95 | 2710 | 6 | Distinct sticking and squeaking |
| R2 | −30.94 | 2390 | 18 | Rapid chatter and gaps, selected for the demonstration |

A detector peak is not a physical catch. We did not hear a reliable count of exactly two catches or a single smooth four-second stroke. Neither pressure nor actual speed is observable from these measurements alone. Use generated irregularity for feel and sequence mandatory events separately. Two seeds cannot establish a success rate.

## What changed when we added controls?

We compared a smooth synthetic swell, then added controls one at a time. The full phase-modulation voice uses a 110 Hz carrier, 220 Hz modulator, 55 Hz sub and a bright edge component. A second voice excites five resonances with deterministic noise. There is no sample playback in either path. Listen at 8.5, 12.75, 17 and 21.25 seconds.

| Render | Level tracking | Brightness tracking | Edge tracking |
|---|---:|---:|---:|
| Synthetic swell | 0.126 | 0.024 | 0.026 |
| Level only | 0.990 | −0.052 | 0.453 |
| Level + color | 0.983 | 0.962 | 0.457 |
| All three | 0.984 | 0.714 | 0.699 |
| Noise + resonators | 0.766 | 0.425 | 0.834 |

Each cell is the median of five within-take Pearson correlations. We compare the extracted normalized controls with the rendered WAV's measured RMS, magnitude centroid and positive spectral flux, respectively. Level uses the full timeline. The other two use frames where the input level control exceeds 0.15. A shared amplitude envelope can raise several correlations. The smooth swell is identical across all five sources and is rescored against each. These measures check how a mapping behaves. They cannot establish artistic quality or a causal explanation of the original sound.

**A practical tradeoff.** The edge curve also increases modulation depth, so the full voice brightens at catches. With it, brightness tracking fell from 0.962 to 0.714 while edge tracking rose from 0.457 to 0.699. If the changing tone is the hook, try the two-lane version or move the third lane to a separate transient voice. If the chatter matters most, audition the noise resonators.

## Editing and transfer

- For R2, compare the same oscillator under the forward, reversed and double-speed trajectories. The carrier setting stays fixed. The control timeline changes independently of the oscillator. Reverse operates on the controls, so the waveform does not play backward.
- For the cross version, keep R2 level and edge while replacing color with M1 color on the same clock. The color lane is interpolated through source gaps. This can color a different gesture even where M1 itself was quiet.
- A 7-bit automation comparison retained one point every 5, 20, 50, 100 or 200 ms, always keeping the last point. Straight lines reconnect the points. For R2, level/edge RMSE went from 0.032/0.076 at 20 ms to 0.197/0.189 at 100 ms on the 0–1 scale. Across five runs, the full voice's median level tracking was 0.978 at 20 ms and 0.846 at 100 ms. The grid experiment assumes linear interpolation. Live MIDI receivers may smooth or hold controller values differently.
- At 44.75 seconds, the 100 ms R2 version loses a conspicuous run of small pulses. At 49 seconds, 20 ms restores much of the articulation. At 53.25 seconds, the full 5 ms float control keeps sharper fluctuations. For this task, start editing level and color at 20 ms and keep the fast edge curve at 5 ms. No universal minimum is implied.

## Using the private kit

Start with R2. The preview runs 57.5 seconds. Audition the source at 0, smooth synth at 4.25, level at 8.5, color at 12.75, full at 17 and resonators at 21.25. M1 source and full start at 25.5 and 29.75. Cross, reverse and fast start at 34, 38.25 and 42.5. The final three slots compare resolution. The source excerpts are mono gain-adjusted edits. They peak before reaching the RMS target, so avoid comparing loudness as a quality score.

| Format | Use |
|---|---|
| controls/R2-controls.csv | 800 points per lane. Time in ms, then level, color and edge on a 0–1 scale. |
| controls/R2.mid | CC-only SMF 0, channel 1. CC20 → amplitude, CC21 → brightness or modulation index, CC22 → accent. Map the CCs in the receiving instrument. |
| controls/R2-note.mid | Same messages plus a sustained note 45. Set the project to 120 BPM for the original four-second timing. Changing tempo retimes the clip. |
| controls/R2-cv-*.wav | Unipolar data for buffers in SC, Max or similar tools. **Keep these DC-bearing files off speakers and headphones.** |
| examples/motion.scd | Suggested SC buffer playback patch. Open the saved file from the unpacked kit. SC was unavailable for runtime validation. |
| raw and edits | Original stereo takes and mono playback or synthesis files, kept separately. |

MIDI files use 1000 ticks per beat, 10 ticks per analysis hop, changed values only and a final zero reset. Both variants were parsed back and checked against the CSV within half a MIDI step plus CSV rounding. No test in Live, external MIDI equipment or SC was performed.

## Reproduce

Run from the repository root with NumPy 2.3.5 and SciPy 1.17.0. Supply all six original WAVs named by ID in a separate folder. Private media, continuation state and full control tracks stay outside the public repo. The script emits its files in one flat folder. The downloadable kit groups them for convenience. A same-session replay reproduced all script outputs byte for byte.

```sh
python scripts/analysis/motion.py raw new-motion
python scripts/analysis/test_motion.py new-motion
for f in raw edits timeline resolution; do diff "data/2026-12-26-motion/$f.csv" "new-motion/$f.csv"; done
```

- Analyze both channels from frame zero through the whole file. A centered 20 ms Hann window advances by 5 ms with zero padding at the boundaries. Use joint RMS and root-mean-square spectral magnitudes across channels. The centroid and positive spectral changes use 100–12,000 Hz. Reject takes with 99th percentile RMS below −55 dBFS for this batch.
- Active frames exceed −32 dB relative to that percentile. Level uses a Gaussian smooth (sigma 1.5 hops), clipped normalization from 1.8% to 100% of that percentile and power 0.68. Color spans the active centroid's 10th to 90th percentiles, interpolated across gaps and smoothed at two hops. Edge uses the norm of positive magnitude changes, smoothed at 0.7 hops, normalized by its active 99th percentile and attenuated below 0.12 level. Count peaks above 0.45 with prominence 0.28 and spacing at least 60 ms.
- Controls are linearly interpolated at audio rate. Reversed controls use all 800 frames in reverse. Fast uses every second frame across two seconds. Synth outputs and mono source copies use 5 ms opening and 20 ms closing fades. Target RMS is 0.09 with a 0.83 sample peak cap. Export mono 48 kHz PCM16. Original WAVs are untouched. Gains and output hashes are in edits.csv. Preview adds 250 ms after each clip.
- All six originals and the full preview were reviewed in mono listening copies. The comparisons are exploratory. No blind testing, true physical gesture labels or other synthesis engine was used.

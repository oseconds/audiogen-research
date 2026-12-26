# Turn Foley into modulation for two synthesizers

**Goal** — take the irregular rhythm of a scrape and play it on a bass synth and a metal resonator. Only three control curves cross from analysis to synthesis. The two instruments share the gesture. Each makes its own sound.

The two examples in [Handoff 03](../experiments/2026-12-26-motion-transfer.md) start at **17.00 s** (R2-full) and **21.25 s** (R2-modal). They use the same four seconds of control data from a rubber squeegee on damp glass. The timestamps refer to the [private preview timeline](../data/2026-12-26-motion/timeline.csv). You can run the method locally with no AudioGen access.

## Try it from a fresh checkout

From the repository root, use a new output folder for each run. Tested with Python 3.12.16.

```sh
python3 -m pip install numpy==2.3.5 scipy==1.17.0
python3 scripts/analysis/motion_demo.py ../gesture-demo
```

This builds a synthetic test input with eight noise bursts. It exercises the actual extractor and both synths. Expect 800 control points per lane. The detector may find several changes in a single burst. The fixture gives a different performance from the private R2 take.

Listen to the WAVs in the top level of the output folder in order. **Keep the unipolar WAVs under controls/ out of the speaker path.** They contain DC and are intended for control buffers.

| File | What changed | What to listen for |
|---|---|---|
| demo-source.wav | Test input | Find the uneven series of short scrapes. |
| demo-level.wav | Amplitude follows the input | Does that rhythm survive on a fixed timbre? |
| demo-color.wav | Brightness changes modulation depth | Listen for the tone opening and closing. |
| demo-full.wav | Fast changes also drive modulation and an upper partial | Does the extra edge help the rhythm or mask the slower movement? |
| demo-modal.wav | Same curves drive a bank of resonators | Listen for the same accents ringing past their original duration. |

## Use one recording

```sh
python3 scripts/analysis/motion_demo.py ../gesture-own --input /path/to/scrape.wav
```

Use a 48 kHz PCM16 mono or stereo WAV at least 100 ms long, with a whole number of 240-sample hops. For a format conversion or an incomplete final hop, make a separate working copy. This example explicitly folds down to mono, so check for cancellation first. Use the original stereo WAV directly if already compatible.

```sh
ffmpeg -n -i source.wav -ar 48000 -ac 1 -c:a pcm_s16le -af "aresample=48000,asetnsamples=n=240:p=1" scrape.wav
```

The script labels outputs input, except for a file named R2.wav. It prints hashes of the four listening files. If you have the original Handoff 03 pack, run with its unmodified raw/R2.wav. Compare the hashes with [edits.csv](../data/2026-12-26-motion/edits.csv). This one-file path reproduced all four R2 WAVs byte for byte in the original environment. A file name alone does not verify the source. Verify it against [raw.csv](../data/2026-12-26-motion/raw.csv).

To try a new generation, see the R2 entry in [requests.json](../data/2026-12-26-motion/requests.json). Ask for changing resistance, pauses and releases. Select a take by the movement you want to reuse. New renders can differ with the same seed. Exact reproduction of the full study requires six private WAVs and the [batch procedure](../experiments/2026-12-26-motion-transfer.md#reproduce).

## 1. Analyze the sound

Open [motion.py](../scripts/analysis/motion.py) and follow `features`, `extract`, `stretch`, `synth`, then `prepare`. The [single-file runner](../scripts/analysis/motion_demo.py) connects these functions.

At 48 kHz the extractor centers a 960-sample Hann window every 240 samples. Each 20 ms window produces one estimate every 5 ms. Stereo magnitudes are combined by energy, so opposite channel polarities can still drive the controls. Each column in the CSV is normalized within this take.

| Lane | Measured feature | Transformation | A useful first assignment |
|---|---|---|---|
| L, Level, CC20 | Window RMS | Smooth, scale relative to the 99th percentile, apply a 0.68 power curve | Amplifier gain |
| C, Color, CC21 | Magnitude-weighted mean frequency from 100 Hz to 12 kHz | Interpolate inactive frames, scale between the active 10th and 90th percentiles, smooth | Modulation depth or filter cutoff |
| E, Edge, CC22 | Size of positive changes across frequency bins | Smooth, scale to the active 99th percentile, suppress quiet changes | Excitation or transient emphasis |

A bright steady sound can have high C and low E. A sudden low knock can have high E and low C. None of these features measures physical contact pressure. The [measurement notes](../experiments/2026-12-26-motion-transfer.md#reproduce) specify thresholds and smoothing. `stretch` interpolates each control linearly to the output sample clock.

## 2. Build the 17.00 s phase-modulation voice

In the equations below, t is in seconds. All operations apply per sample. Start with L alone by fixing C at 0.42 and E at zero. Restore C, then E. Leave the pitch fixed while listening.

```python
p = 2 * np.pi * 110 * t
index = 0.35 + 4 * C**1.4 + 2.6 * E
pm = np.sin(p + index * np.sin(2*p + 0.4*E*np.sin(11*p)))
bass = L * (0.72*pm + 0.24*np.sin(p/2) + 0.14*E*np.sin(17.21*p))
```

The 110 Hz oscillator gets a 220 Hz phase modulator. A 55 Hz sine adds weight. E changes the modulation depth, bends the modulator and opens a high partial. If the clicks obscure the sweep, first compare the color and full renders. A change to the coefficient 2.6 affects only one of those three E paths.

## 3. Build the 21.25 s resonator voice

Generate a new white noise stream with NumPy's default generator seeded at 42. Scale it by `L * (0.04 + E**2)`. Feed this one signal into five parallel, initially silent second-order peak filters. The script uses SciPy `iirpeak` and `lfilter`. Multiply each filtered output by `gain * (1 + tilt * (C - 0.5))` and sum. The filters continue ringing after excitation drops.

| Frequency, Hz | Q | Gain | Tilt |
|---:|---:|---:|---:|
| 226 | 50 | 1.00 | −0.4 |
| 607 | 90 | 0.62 | 0.3 |
| 1319 | 125 | 0.29 | 1.2 |
| 2321 | 110 | 0.14 | 1.8 |
| 3739 | 140 | 0.10 | 2.1 |

A larger Q narrows the response at a given frequency. To keep more room between fast hits, reduce Q and audition the gaps. These parameters describe an invented resonant object.

**One frame, two uses.** At 2,310 ms into R2, the measured controls rounded to L = 0.888173, C = 0.778073 and E = 0.970004. The bass gets a modulation index of 5.687. The resonator gets noise scaled by 0.871 before filtering. The earlier samples still affect the filter state. The same frame occurs at 19.310 and 23.560 seconds in the preview.

To hear what happens when these two voices compete, try [the EQ placement study](../experiments/2026-12-26-eq-placement.md) with the two demo renders.

## 4. Take it into another instrument

- **MIDI** — the note file contains a held MIDI note 45 and CC20–22 at 120 BPM. Explicitly route those CCs to the receiving instrument. Use the CSV for exact numerical controls. MIDI is quantized to seven bits.
- **SuperCollider** — copy [motion.scd](../examples/motion.scd) into an examples directory beside the generated controls directory. Set the source string to demo, input or R2 to match the prefix. This proposed patch covers the phase-modulation voice only. Its runtime has not been verified here. Python is the tested reference for both voices.
- **Edit motion independently** — reverse the rows of the control array or use every other row and halve the synthesis duration. The oscillator keeps its frequency. Try keeping level and edge from one sound and taking color from another on the same time grid.
- **Diagnose a bad result** — if extraction rejects a near-silent take, inspect it before applying gain. If the output chatters in pauses, inspect level and edge before adjusting the synth. If a sparse automation edit loses short accents, restore 5 ms points on edge first. See the [resolution sweep](../data/2026-12-26-motion/resolution.csv).

For traceable experiments keep the original WAV and distinguish it from conversions, synthetic fixtures, extracted controls and rendered voices. A public demo validates the method. Only a comparison against the archived input and output hashes verifies the original take.

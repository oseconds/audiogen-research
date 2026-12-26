# What survived model audio input? What did the stereo meter miss?

2026-12-26 KST · ChatGPT Work · One model reviewer, no human listening panel. Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0. No new Sound generation. The model's internal audio preprocessing and version were unknown. [Practical monitoring guide](../docs/monitoring.md).

## 1. Hidden-order channel and pulse checks

**Question.** Can this reviewer report channel position and count short events reliably enough to sign off a mix? The expected failure was that information might be present in the file yet go unreported. This checks the whole path, including the task and the reviewer.

[Generator](../scripts/analysis/monitor_probes.py) · [Key and responses](../data/2026-12-26-monitoring/probes.csv)

The reviewer knew the design. Python drew a seed and shuffled the trials. The key was withheld until both passes had been logged. WAVs were passed as audio content directly, without an explicit first-pass downmix or rate change. All files were PCM16 at 48 kHz except the half-speed controls. No gain compensation. Each second contained zero to three 200 ms Hann-windowed sine bursts at 0.04 nominal amplitude, spaced 300 ms onset to onset from 100 ms.

**Stereo.** Eight 500 Hz pips alternated sides in a shuffled balanced sequence. The initial eight-second stereo item was omitted by the interface. Two four-second stereo excerpts covered 0–4 and 4–8 s. Pips were apparent throughout, but the reviewer abstained on all eight directions. Supplying the two complete channels separately as mono yielded L R R L L L R R, eight correct. This establishes which file channel contained each event. It leaves binaural perception and the cause of the initial ambiguity unresolved.

**Pulse count.** Three complete five-second mono files A–C contained 15 shuffled one-second trials. Zero meant no event reported. The controls reused the same PCM at 24 kHz, doubling each file to ten seconds and halving the reproduced frequencies. Scores count exact responses per slot.

| Original | First pass | Half speed | Observation |
|---|---:|---:|---|
| Silence | 3/3 | 3/3 | No false alarms |
| 40 Hz | 2/3 | 2/3 | A5 had three bursts. Reported one, then two. |
| 500 Hz | 3/3 | 3/3 | All counts matched |
| 10 kHz | 3/3 | 3/3 | All counts matched |
| 16 kHz | 0/3 | 3/3 | A3, B4 and C5 all reported silent initially. At 8 kHz the counts matched. |

This is a small diagnostic with repeated material. Speed changed duration and spacing too. A count can be informed by envelope cues. The result cannot identify a codec, filter cutoff, frequency discrimination threshold or a universal limit for model listening. There was no parallel human test. For a fresh check, omit the seed, keep the key out of context and log the responses before scoring.

## 2. Same mono, different meters

**Question.** Can lowering Side alone improve the correlation and fold readings without repairing any mono coloration?

[Renderer](../scripts/analysis/monitor_depth.py) · [Metrics](../data/2026-12-26-monitoring/depth.csv) · [Plot](../scripts/analysis/monitor_plot.py)

Original input was private AudioGen R2, rubber on glass, [request](../data/2026-12-26-motion/requests.json) and [verified source hash](../data/2026-12-26-motion/raw.csv). Edit stereo PCM16 at 48 kHz by averaging channels over frames [96000, 192000), applying linear 480/960-frame entrance/exit fades and appending one second of silence. The synthetic room uses two seeded, filtered decaying noise responses on one shared input. It is a controlled routing example, independent of SuperCollider.

**30 s listening copy.** Each row lasts three seconds. The CSV records gain relative to each raw processing output. Stereo RMS is matched for 0, 3, 6, 21, 24 and 27 s. Width changes and folds keep the parent's gain. One common final trim sets the largest sample to 0.78 before PCM16 rounding.

| Start (s) | Treatment | L/R Pearson r | Fold dB |
|---:|---|---:|---:|
| 0 | L full, R at 25% | 1.000 | −1.34 |
| 3 | Channels swapped | 1.000 | −1.34 |
| 6 | R delayed by 864 samples | 0.004 | −2.99 |
| 9 | Same, Side at 25% | 0.883 | −0.26 |
| 12 | Average of 6 s pair, duplicated | 1.000 | 0 |
| 15 | Average of 9 s pair, duplicated | 1.000 | 0 |
| 18 | Wet room fed by delayed pair average | −0.016 | −3.08 |
| 21 | Same wet signal, Side at 56% | 0.511 | −1.22 |
| 24 | Same narrow room, no input delay | 0.558 | −1.08 |
| 27 | Centered dry reference | 1.000 | 0 |

**DSP.** Metrics use the whole three-second float64 cell before export. Fold dB = 20 log10(RMS((L+R)/2) / sqrt(mean((L²+R²)/2))). From 6 to 9 s Mid stayed at −37.044 dBFS RMS. Stereo RMS fell from −34.050 to −36.782 dBFS. The two explicit mono renders at 12 and 15 s matched sample for sample after quantization. At 18 and 21 s Mid again stayed fixed at −35.268 dBFS. Narrowing can improve both summary readings purely by changing their reference.

**Direct model review.** Five consecutive six-second excerpts covered the whole preview as FFmpeg 24 kHz mono PCM16 with no added gain. The rasp comes in two groups. The 12 and 15 s repeats seemed alike. At 18 s the rasp acquired a hollow ringing tail. The shift back to a crisp, scratchy attack at 27 s stood out more than the difference between 21 and 24 s. Processing labels were known. Stereo position, perceived distance on monitors and human preference remain untested.

### What the Hwimori routing explains

In the [v12 SynthDef](https://github.com/oseconds/hwimori-strudel/blob/1be671dd39040f5860a19e30411ad1a4f26991b0/tracks/v12-depth-and-parallel/sc/v12_imager_depth_lab_synths.scd) the offset is applied to the high branch. The wet bus receives only that branch. The dry path also has centered lows. [The pattern](https://github.com/oseconds/hwimori-strudel/blob/1be671dd39040f5860a19e30411ad1a4f26991b0/tracks/v12-depth-and-parallel/strudel/exp_imager_user_depth_lab.mjs) keeps a kick, sub and foreground hits in the mix. The wet pass changes filtering, reflections, nonlinear processing, ducking, gain and width together. Its whole-mix correlation cannot isolate the cause. The historical WAV was unavailable for this study.

[SuperCollider 3.14.1 FreeVerb2 source](https://github.com/supercollider/supercollider/blob/Version-3.14.1/server/plugins/ReverbUGens.cpp#L793-L945) feeds both wet networks with 0.015 times the input sum. The historical binary version is unconfirmed. For equal copies delayed by T, the normalized sum has magnitude |cos(π f T)| relative to one copy. At 18 ms the first ideal null is 27.78 Hz with 55.56 Hz spacing. In v12 consider the in-band teeth, e.g. 305.56 Hz, given the filtering. A fixed linear room fed from that sum retains the comb factor. The renderer verifies the equivalent delayed-output construction to within 1e−11 absolute amplitude. Other routing, time variation, saturation and unrelated layers can change the measured result. A room setting of 0.40 does not specify 400 ms of decay.

**Production decision.** Keep the short wet room if it clears space for the foreground. Compare against the same room with zero offset before retaining an 18 ms split. Listen to the return in mono, then the full mix. A new generation is unnecessary for this placement test.

## Reproduction

Use fresh output folders. The public fixture exercises the same assertions with synthetic noise. Only the original R2 reproduces the published depth CSV. The historical seed reproduces the trial files. Review responses are observations.

```sh
python scripts/analysis/monitor_probes.py /tmp/probes --seed 3349375094
python scripts/analysis/monitor_depth.py /tmp/fixture
python scripts/analysis/monitor_depth.py /tmp/depth --input /path/to/R2.wav
cmp /tmp/depth/depth.csv data/2026-12-26-monitoring/depth.csv
# Optional figure with Matplotlib 3.10.8
python scripts/analysis/monitor_plot.py /tmp/depth
```

Probe replay matched every decoded input. The R2 preview WAV SHA-256 was `954e8cb0611ac297b4d7dfbdd4eda49217035dc49d136c273b9c81b2447a1e2a`.

# Audio Model Lab: Generation, Listening & DSP

Independent black-box experiments and practical audio production research by **0seconds** ([@oseconds](https://github.com/oseconds)). The lab studies AI audio generation, model listening and perception, and hybrid production workflows using measurement and DSP. Initial studies focus on OpenAI Sound (AudioGen in ChatGPT Work) and GPT-6.3 Astra audio input. For the unrelated Meta AudioGen model, see [AudioCraft](https://github.com/facebookresearch/audiocraft). No affiliation with OpenAI.

## Installable agent skills

Choose the workflow by the task, not by the model name:

| Skill | Use it for |
| --- | --- |
| [audio-model-evaluation](skills/audio-model-evaluation/SKILL.md) | Controlled generation comparisons, input-route tests, blind model listening and DSP evidence |
| [audio-production-workflow](skills/audio-production-workflow/SKILL.md) | Sound selection and design, sample edits, synthesis, DAW arrangements and mix decisions |

Each new directory is a standalone [Agent Skill](https://agentskills.io/specification) with its own `SKILL.md`, references and MIT license. Copy the **entire selected directory** from this checkout into an agent's supported skills directory (for Codex, for example, `~/.agents/skills/`). Use the agent's documented installer if preferred; select the folder, not only `SKILL.md`. Reload the agent's skills list or start a new session. No repository checkout or network access is required to follow the installed guidance itself. Optional experiments and scripts remain in this repository; audio capabilities depend on the current environment.

The original [audiogen-research](skills/audiogen-research/SKILL.md) is retained for existing repo-based workflows. It still expects the full checkout; choose one of the two new skills for standalone installation.

**Start with a task**

- [Compare audio input across models](docs/listening-benchmark.md) · [GPT-6.3 Astra in Work](experiments/2026-12-26-astra.md)
- [Human monitoring, model audio input and stereo meter traps](docs/monitoring.md) · [Hidden-order tests and a 30-second example](experiments/2026-12-26-monitoring.md)
- [When to listen, measure or do both](docs/listening-and-measurement.md) · [Review history and two failure cases](experiments/2026-12-26-listening-and-measurement.md)
- [Production notes: subtractive EQ, layer removal, depth, modulation and mono checks](docs/production-notes.md) · [EQ placement experiment](experiments/2026-12-26-eq-placement.md)
- [Turn Foley into modulation for a bass synth and a metal resonator](docs/motion-transfer.md) · Runnable Python example with built-in test audio or one WAV
- [How much should AudioGen generate? Six handoff tests for synthesis, sampling, space and timing](docs/hybrid-production.md#what-to-generate-and-what-to-finish-elsewhere) · [Pitch](experiments/2026-12-26-generation-handoff.md) · [Space](experiments/2026-12-26-space-and-timbre.md) · [Motion](experiments/2026-12-26-motion-transfer.md)
- [Edit, layer, replace or resample? A hybrid workflow for Ableton Live, SuperCollider, Python and AudioGen](docs/hybrid-production.md)
- [Producer interviews and community discussions on sample choice, drum layering and reverb](docs/producer-reading-notes.md)
- [Sample selection: producer interviews, layer roles and when to use synthesis, recording or AudioGen](docs/sample-selection.md)
- [Production roadmap: eight-pad kit, 16-bar study, break edit and picture cue](docs/production-roadmap.md)
- [Prompt for isolated hits, edit in Python, check in a DAW](docs/prompt-and-dsp-workflow.md)
- [Look up exact captions, timed sections, seeds and sampling parameters](data/2026-12-24/runs.json)
- [Measure a WAV or replay the study](scripts/analysis/README.md) · [Legacy repo skill](skills/audiogen-research/SKILL.md) · [Recording protocol](docs/experiment-protocol.md)

## Experiment index

| Date (KST) | Study and run IDs | What happened | Evidence |
|---|---|---|---|
| 2026-12-26 | [Astra Work listening tests](experiments/2026-12-26-astra.md) · D0, D1 and probes | A 16-minute item yielded four of five words. Filtering and MP3 did not reliably improve bass-dip detection. | [Trials](data/2026-12-26-astra/) · [Run again](docs/listening-benchmark.md) |
| 2026-12-26 | [Model audio input, stereo width and the 18 ms delay](experiments/2026-12-26-monitoring.md) · Probes and R2 | Separate channels resolved eight pan events. Narrowing raised correlation to 0.883 with an identical mono fold. | [Responses](data/2026-12-26-monitoring/probes.csv) · [Depth](data/2026-12-26-monitoring/depth.csv) |
| 2026-12-26 | [What a mono audition and a single FFT miss](experiments/2026-12-26-listening-and-measurement.md) · H1 and S1 | Reversal preserved global magnitude. Removing all side energy left the mono signal unchanged. | [H1](data/2026-12-26-review/H1.csv) · [S1](data/2026-12-26-review/S1.csv) |
| 2026-12-26 | [Hwimori crossover and limiter telemetry](experiments/2026-12-26-hwimori-crossover.md) · Offline model | The v9.2 low boosts deepened an existing notch near a 165 Hz split. Historical output counters do not establish limiter gain reduction. | [Response](data/2026-12-26-eq-phase/hwimori.csv) · [Code](scripts/analysis/hwimori_split.py) |
| 2026-12-26 | [Boost vs cut phase and parallel cancellation](experiments/2026-12-26-eq-phase.md) · Offline DSP | A reciprocal bell mirrored phase. The MidEQ model spread boost rotation over more bins. Delay placement reversed the cancellation ranking. | [Phase](data/2026-12-26-eq-phase/phase.csv) · [Parallel](data/2026-12-26-eq-phase/parallel.csv) |
| 2026-12-26 | [Subtractive EQ vs local and master boosts](experiments/2026-12-26-eq-placement.md) · Two R2 voices | A competing cut changed the target-band ratio by 5.30 dB. The same-size master boost changed it by 0.62 dB. | [Levels](data/2026-12-26-eq/passes.csv) · [Null tests](data/2026-12-26-eq/null.csv) |
| 2026-12-26 | [Friction as modulation for phase synthesis and resonators](experiments/2026-12-26-motion-transfer.md) · Handoff 03, P/M/R | Five of six takes yielded controls. Brightness and edge tracking traded off. A 100 ms grid lost rapid rubber chatter. | [Requests](data/2026-12-26-motion/requests.json) · [Edits](data/2026-12-26-motion/edits.csv) · [Resolution](data/2026-12-26-motion/resolution.csv) |
| 2026-12-26 | [Reverb prompts, early timbre and stereo returns](experiments/2026-12-26-space-and-timbre.md) · Handoff 02, D/T/H/F, three seeds + D1 repeat | Space prompts changed the first 80 ms. A cut from the gated shimmer request became an editable octave effect. | [Requests](data/2026-12-26-space/requests.json) · [Raw](data/2026-12-26-space/raw.csv) · [Controls](data/2026-12-26-space/comparison.csv) |
| 2026-12-26 | [Generation vs rate tuning vs a separate synth body](experiments/2026-12-26-generation-handoff.md) · Handoff 01, A1–C2 | Four of six met the level screen. On B1, rate tuning moved the peak from 13 to 48 ms. A 35 ms layer over 110 Hz peaked at 16 ms. | [Requests](data/2026-12-26-handoff/requests.json) · [Raw](data/2026-12-26-handoff/raw.csv) · [Edits](data/2026-12-26-handoff/edits.csv) |
| 2026-12-26 | [Steps, guidance and churn on timed percussion](experiments/2026-12-26-percussion-sampling.md) · S0–S6 | No run hit all three targets. Only churn 100 hit the middle cue. | [Requests](data/2026-12-26/cue-requests.json) · [Metrics](data/2026-12-26/cue-sweep.csv) |
| 2026-12-26 | [Sampler design from Hwimori: attack slices and tuned microloops](experiments/2026-12-26-sample-as-instrument.md) · D2, D3 | A 26 ms window caught 7 of 8 peaks. The same loop period emphasized different partials at different starts. | [24 cuts](data/2026-12-26/splits.csv) · [6 loops](data/2026-12-26/loops.csv) |
| 2026-12-24 | [Percussion, stereo phase and kick extraction](experiments/2026-12-24-initial-observations.md) · P1–P3, K1–K2 | 12 requested slots yielded 9 usable hits in P1. One Pad slice lost 12 dB at its strongest bass bin in mono. | [Raw](data/2026-12-24/raw.csv) · [Edits](data/2026-12-24/edits.csv) · [Slices](data/2026-12-24/derived.csv) |
| 2026-12-24 | [Sine tone, DAT continuation and sampling sweep](experiments/2026-12-24-sine-latent-extension.md) · T0–T8 | A 440 Hz request produced 880 Hz. All seven extensions had 95–113 ms below −60 dBFS near the join. | [Tone DSP and null test](data/2026-12-24/tones.csv) |
| 2026-12-24 | [Breakbeat, IDM drum loop, one-shots and granular texture](experiments/2026-12-24-reference-sources.md) · D0–D3 | Strongest onset periods matched the requested bar lengths. Eight pad hits separated cleanly. | [Lag estimates](data/2026-12-24/period.csv) · [Candidate cuts](data/2026-12-24/candidates-D2.csv) |

## Evidence and scope

The initial 2026-12-24 study reanalyzed 18 original WAVs and 67 derived WAVs from one session. All 67 slices were rebuilt byte for byte from the original signals and edit list. Independent replication remains open. The records include WAV hashes and public-safe generation inputs. The WAVs and account-bound continuation files stay private. A fresh generation can test the procedure but cannot verify the original samples.

Use the run IDs to join [requests](data/2026-12-24/runs.json) to [measurements](data/2026-12-24/raw.csv). A parent ID means that the original generated continuation state was supplied to `extend_audio`. The model version, internal representation and sampler implementation were unknown. Check the available interface in your session before assuming support.

[How to add a dated experiment](AGENTS.md)

## License

Original code and installable skills: MIT. Original research documentation and rights-cleared data: CC BY 4.0. Third-party and private materials are excluded. See the [licensing scope](LICENSE.md) and [license texts](LICENSES/).

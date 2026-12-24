# OpenAI Sound (AudioGen) research

Independent, community-facing experiment notes by **0seconds** (@oseconds).

This repository records black-box tests of the **Sound / AudioGen audio-generation plugin in ChatGPT Work**, with a focus on sound design and reproducible signal measurements. It is not an official OpenAI repository, model specification, or SDK.

## Research questions

- How strongly does generated-audio latent continuation (`.dat` reference / audio extension) preserve timbre and pitch?
- How do seed, denoising/sampling steps, guidance (CFG), and churn affect output variation, repeatability, and continuity?
- Can generated isolated sound effects, percussion one-shots and dry textures be useful audio-production materials?
- What failures appear in the waveform: stereo phase cancellation, transient errors, audible dropout, noise floor, residual signals, pitch drift, and non-determinism?

## Experiment index

| Date | Study | Status |
| --- | --- | --- |
| 2026-12-24 | [Initial Sound capability and audio DSP tests](experiments/2026-12-24-initial-observations.md) | Preliminary session-reported results; raw files not yet committed |
| 2026-12-24 | [Sine-tone latent extension and sampling parameter sweep](experiments/2026-12-24-sine-latent-extension.md) | Nine reported runs; independently reproducible evidence pending |

## Preliminary observations

In one initial sine-tone test, requesting 440 Hz produced approximately 880 Hz. Extensions referring to that output stayed near 880 Hz across several sampling settings, while a no-reference control did not. Roughly 0.1 s of near-silence appeared at extension boundaries in five reported configurations. Same-seed outputs were similar but not sample-identical. These are observations from a limited test, not general claims about the service.

The interface has been observed to return generated WAV files along with a signed latent continuation artifact. External arbitrary audio input and arbitrary latent editing have not been established. The model architecture, encoder/decoder, and sampler implementation are not known.

## Reproducibility and evidence

Each experiment records the date, environment, prompt (when available), generation parameters, reference provenance, output format, measurement conditions, results, and limitations. Please distinguish original audio from processed review clips and observed facts from interpretations. See [experiment recording protocol](docs/experiment-protocol.md) and [contribution guidance](AGENTS.md).

This repository currently contains **text notes and reported measurements**, not downloadable raw generation payloads. Do not treat the preliminary results as independently replicated. No signed latent artifacts, account-specific IDs/URLs, credentials, private prompts/logs or unrelated client materials are published.

### Keywords

OpenAI Sound, AudioGen, ChatGPT audio generation, Codex sound generation, audio latent continuation, extend audio, signed latents, DAT reference, sampling steps, seed determinism, classifier-free guidance (CFG), s_churn, audio DSP, waveform analysis, phase coherence, spectrum, sine tone, harmonic distortion, sound effects (SFX), percussion one-shots, generation reproducibility.

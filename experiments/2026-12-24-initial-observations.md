# Initial Sound / AudioGen observations — 2026-12-24

**Status:** preliminary; summarized from the experiment operator's ChatGPT Work session. No raw output or measurement script is yet committed here. Measurements have not been independently replayed by the repository maintainer. This record is not a specification or a benchmark.

## Environment and observed interface

The Sound (AudioGen) plugin was available in a new ChatGPT Work session. The session reported successful generation-history lookup and subsequent audio generation. Exposed capabilities included effects, ambience, speech, music, generation up to 180 seconds, WAV export, and generated-reference extension.

The session reported that generated outputs included WAV and a signed `.dat` latent artifact usable through the normal audio-extension interface, with up to 30 seconds of prior context referenced. Direct arbitrary external WAV input, inpainting, re-encoding processed WAV, and arbitrary latent transforms were not established. Do not conclude that the underlying model is Riffusion, Stable Audio, EDM, or any other specific architecture.

Observed sampling setting names reported by the session:

| Setting | Reported role |
| --- | --- |
| seed | random generation setting; not proof of bitwise determinism |
| n_steps | sampling step count |
| audio_guidance | guidance strength; scheduling was reported |
| s_churn | sampling noise/churn setting |

Exact supported ranges and scheduling syntax must be validated on the current interface before claiming compatibility. No private tool documentation, authentication details, signed payloads or account-bound identifiers are stored here.

## Initial signal-quality study

Reported DSP analysis of 47 isolated one-shots from three generated packs. The following are sample-set summaries, not service-wide quality guarantees.

| Metric | Tactile (9) | Elastic (16) | Pad Solo |
| --- | ---: | ---: | ---: |
| Median L/R correlation | +1.00 | +1.00 | -0.04 |
| Median Side/Mid energy | -46.0 dB | -50.3 dB | +0.3 dB |
| Median mono summation loss | 0 dB | 0 dB | -3.17 dB |
| Maximum observed mono loss | ~0 dB | ~0 dB | -5.21 dB |
| Median time to -20 dB | 155 ms | 203 ms | 203 ms |
| Median time to -40 dB | 310 ms | 393 ms | 335 ms |

The time-to-decay figures were reported using a 5 ms RMS envelope. The first two packs were effectively dual mono in these measurements; selected Pad samples showed substantial low-frequency phase offsets. The session reported that one Pad sample at 64.1 Hz exhibited about 153° L/R phase difference and -12 dB loss at that frequency when summed to mono. That frequency-specific loss is not the same metric as total signal loss.

Reported output: 48 kHz / 16-bit PCM stereo, clipping not found, maximum estimated true peak -3.79 dBTP. Output format alone does not establish the model's effective bandwidth or internal resolution. Some samples retained low-level residual signal and/or unintended additional hits.

## Digital kicks: one-shot extraction

Two generations were reported, yielding twelve selected kick-style one-shots after segmentation, mono conversion and level/attack-tail cleanup. The processed set was delivered in 48 kHz / 16-bit mono, with reported peak around -4 dBTP. Some sounds were extracted from multiple hits, and some were judged more suitable as attack layers than full kicks.

This is a post-processing/selection workflow, not evidence that the generator reliably outputs exactly one hit or exactly the requested silence. Raw and processed audio must be recorded separately.

## Reproduction artifacts still needed

- Exact generation prompts, durations/settings, original and selected audio file identities and SHA-256 values.
- DSP script, channel/summing conventions, per-sample tables and measurement-window definitions.
- A clear raw-versus-processed distinction; publish only files authorized for public redistribution.
- Independent replay on additional seeds and different prompts.

Continue with the [sine-tone latent extension experiment](2026-12-24-sine-latent-extension.md).

# AudioGen samples as instruments — attack slicing and tuned microloops

2026-12-26 KST · Offline Python DSP on prior OpenAI Sound outputs. No new generation calls or DAT continuation. The [original requests](../data/2026-12-24/runs.json) were D2 and D3 on 2026-12-24. Source hashes matched the [D2 slice records](../data/2026-12-24/derived.csv) and [D3 original](../data/2026-12-24/raw.csv). No audio from the reference repository was used.

## Why these two tests?

The [Hwimori Sound Design Atelier](https://github.com/oseconds/hwimori-strudel/blob/d2d2d039699740f1a399f0c0850dc46355e01051/tracks/v13-sound-design-atelier/README.md) treats different regions of a recording as separate instruments. Session 2C describes 18–32 ms hammer fragments. Its [SuperCollider instrument](https://github.com/oseconds/hwimori-strudel/blob/d2d2d039699740f1a399f0c0850dc46355e01051/tracks/v13-sound-design-atelier/sc/a2c_piano_alchemy_refined.scd) also shapes playback speed, envelope and filtering. We isolated the effect of the cut point. Session 2E describes a 26 ms loop, but [the implementation](https://github.com/oseconds/hwimori-strudel/blob/d2d2d039699740f1a399f0c0850dc46355e01051/tracks/v13-sound-design-atelier/sc/a2e_pedlar_sampler_remix_refined.scd) computes a period from sample rate and target frequency, clips the range, scans the buffer and adds a separate sub. We compared a fixed window with pitch-dependent windows at two fixed positions, without the synth sub or scan modulation.

## Does a fixed attack window work?

[24 cuts](../data/2026-12-26/splits.csv) · Eight pre-trimmed D2 percussion slices averaged to mono. A head includes frames from zero up to, but excluding, the split. Count the absolute sample maximum and measure the fraction of total squared amplitude before applying fades or gain.

| Window | Peaks inside | Misses |
|---|---:|---|
| 18 ms | 2/8 | 01, 02, 04, 06, 07, 08 |
| 26 ms | 7/8 | 06 |
| 32 ms | 7/8 | 06 |

At 26 ms the head held 10.17% of the energy of D2-06 and 73.18% of D2-08. D2-06 peaked at 40.5 ms. Auditioning the separated heads and bodies made it easy to hear how much of the noisy hit remained in the body. A sample maximum is a diagnostic, not a perceptual attack boundary. For a rack, start at 26 ms on this kit and audition 06 with a longer cut before increasing the window globally.

## Does loop frequency predict the strongest partial?

[Six microloops](../data/2026-12-26/loops.csv) · D3 friction recording, 48 kHz. Average channels, blend the next 96 frames following the loop into its first 96 using a linear crossfade, then remove DC. Analyze one period with a rectangular real FFT. Compare the first non-DC bin to the strongest non-DC bin.

| Period | Repeat rate | Strongest at 6.1 s | Strongest at 9.0 s | First bin relative to strongest at 9.0 s |
|---|---:|---:|---:|---:|
| 1,248 frames | 38.46 Hz | 38.46 Hz | 19,961.54 Hz | −10.70 dB |
| 873 frames | 54.98 Hz | 54.98 Hz | 19,958.76 Hz | −11.17 dB |
| 600 frames | 80 Hz | 80 Hz | 19,920 Hz | −13.62 dB |

The 6.1 s position is the stronger candidate for a pitched body by this metric. Audition the 9 s position as a filtered texture. The largest individual FFT bin does not measure perceived pitch or broadband energy. These positions were selected by hand, with the second added after inspecting the first. No general optimum follows from two positions.

## Replay and listening

Run the [script](../scripts/analysis/atelier.py) with Python 3.12, NumPy and SciPy. Use the [historical input layout](../scripts/analysis/README.md). Original recordings remain private.

```sh
python3 scripts/analysis/atelier.py /path/to/session /tmp/atelier-a
python3 scripts/analysis/atelier.py /path/to/session /tmp/atelier-b
diff -qr /tmp/atelier-a /tmp/atelier-b
```

Both renders matched byte for byte in this environment. Derived WAVs use mono PCM16 at 48 kHz, peak 0.55, linear 24-frame edge fades for percussion and 480-frame fades for textures. Each microloop repeats to 800 ms. The 17 s audition file includes an additional 11 kHz sixth-order Butterworth low-pass and gain ×0.32. The charted numbers precede that playback processing. The preview was auditioned. Keep playback low for the bright buzz.

- 0–9 s. Full hit, 26 ms head and remaining body at one-second intervals for D2-01, 06 and 08.
- 9–13 s and 13–17 s. D3 context, 26 ms, 55 Hz and 80 Hz variants for each start position.

## Next tests from Hwimori, still proposed

1. [v11 layer ablation](https://github.com/oseconds/hwimori-strudel/blob/d2d2d039699740f1a399f0c0850dc46355e01051/tracks/v11-resampled-restraint/README.md) and [v12 Strudel roles](https://github.com/oseconds/hwimori-strudel/blob/d2d2d039699740f1a399f0c0850dc46355e01051/tracks/v12-depth-and-parallel/strudel/hwimori_v12_depth_and_parallel.mjs). Hold the event list fixed. Compare a dry low-end skeleton, added attack fragments, added friction, then remove each layer in turn. Match listening level and rate the separation between deong and gung.
2. [v12 depth study](https://github.com/oseconds/hwimori-strudel/blob/d2d2d039699740f1a399f0c0850dc46355e01051/references/stereo-3d-depth-guide.md). Compare a dry center against the same center with an offset background, then route only the background through a fully wet narrow room. Add a separate background-only 3.4 kHz cut condition. Check mono change, bass loss and audible combing independently.
3. [v13 Session 2D](https://github.com/oseconds/hwimori-strudel/blob/d2d2d039699740f1a399f0c0850dc46355e01051/tracks/v13-sound-design-atelier/sc/a2d_real_audio_buffer_refined.scd) and [v14 revision log](https://github.com/oseconds/hwimori-strudel/blob/d2d2d039699740f1a399f0c0850dc46355e01051/tracks/v14-easy-for-you-ukg-remix/README.md). Print an effects-only return, reverse and slice it into a transition. Blind-compare the same section with the transition muted. Retain the dry parent and document the cut and tail.

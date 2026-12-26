# Does prompting for reverb change the hit itself? AudioGen vs a stereo return

2026-12-26 KST · Handoff 02 · ChatGPT Work, OpenAI Sound, generate_audio · 13 original WAVs, 38 private edits and one 40-second audition. No reference audio. The backend version and unreported settings are unknown.

**For an established drum sound, use a return. For a new drum sound, audition the first 80 ms of a deliberately extreme space prompt.** In this set the shimmer instruction gave the most consistent early color across three seeds, even though the requested octave rise and hard gate were elusive. Keep a good fragment and build the precise motion downstream.

[Requests](../data/2026-12-26-space/requests.json) · [Raw](../data/2026-12-26-space/raw.csv) · [All pairs](../data/2026-12-26-space/pairs.csv) · [Controls](../data/2026-12-26-space/comparison.csv) · [Density](../data/2026-12-26-space/density.csv) · [DSP](../scripts/analysis/space.py)

## Question and design

Could room language be useful even if we discard the late reverb? Prompt for the same nominal bamboo-stick strike on a hollow wooden block at 0.25 s. Change only the final sentences. Use the same three seeds (4261, 4262, 4263) for D, T, H and F. Repeat D1 once as D1r with identical settings. Each call requested four seconds with 32 steps, constant audio guidance 3 and churn 0. No sections, transcript or other optional inputs. All returned stereo 48 kHz PCM16, 192,000 frames, no rail samples. All 13 were retained.

These prompts change the whole render. An 80 ms cut includes the source and any early reflections, coloration or baked processing. We cannot recover a dry strike inside a wet take. Same-seed captions are different performances. We therefore also added two synthetic stereo returns to the exact same dry waveform. That second comparison holds the source fixed.

## Original audio

| Suffix | Space instruction | Strongest bin in first 80 ms, Hz, by seed | 250–750 ms RMS relative to first 80 ms, dB | Last −30 dB frame, ms |
|---|---|---|---|---|
| D | Dead booth | 797 / 813 / 776 | −55.2 / −63.8 / −53.7 | 70 / 55 / 65 |
| T | Tiny tiled stairwell | 536 / 885 / 520 | −32.4 / −31.5 / −35.1 | 285 / 255 / 240 |
| H | Huge concrete reservoir | 559 / 959 / 531 | −20.9 / −19.5 / −21.7 | 640 / 635 / 575 |
| F | Gated octave shimmer | 558 / 559 / 544 | −29.9 / −27.8 / −37.5 | 290 / 475 / 195 |

The reservoir retained the most late energy at every seed. Its 1–1.5 s window still measured around 33–35 dB below the attack. Last −30 dB frame is a relative threshold crossing, not RT60 or the audible end. T3 was nearly mono even in the tail. Listen before relying on a spatial word to produce width. Detected starts spanned 22–252 ms, so align hits before switching between them.

### What survived the cut?

Compare the distribution of energy across frequency bands. Distance runs from 0 for identical distributions to 1 for disjoint distributions. See the method below.

| Comparison | Median distance, first 20 ms | Median distance, first 80 ms |
|---|---:|---:|
| D1 and exact request repeat D1r (one pair) | 0.006 | 0.010 |
| Dry across seeds (three pairs) | 0.346 | 0.450 |
| Dry vs T, H or F within seed (nine pairs) | 0.678 | 0.740 |
| F across seeds (three pairs) | 0.134 | 0.105 |

The D1 repeat had a different WAV hash despite similar early spectra. Seed variation matters. D2 vs T2 at 80 ms was just 0.217, below the dry cross-seed median. D vs F was 0.862–0.928 across matched seeds. This is a descriptive comparison of a small set of overlapping pairs. No model internals, statistical significance or separation of cause can be inferred.

### Fixed-source control

| Source and edit | 80 ms distance to aligned D1 | Early peak, Hz | Later peak, Hz |
|---|---:|---:|---:|
| D1 | 0 | 797 | Too quiet to use |
| D1 + synthetic return after 6 ms | 0.118 | 677 | 689 |
| D1 + same return design after 80 ms | 0 | 797 | 691 |
| D1 contact + H1 tail | 0.0006 | 797 | 549 |
| H1 contact + synthetic return after 80 ms | 0.615 | 559 | 556 |

Even ordinary short-delay processing can change the early spectrum. The 80 ms predelay preserves D1's first 3,840 stereo frames exactly in the exported WAV. The short delay is useful if you want coloration. A long delay can expose a gap. Try a shorter delay when the return feels disconnected. The two wet paths were level-calibrated separately over 250–750 ms. This is one synthetic response design, with no claim of equivalence to the generated rooms or any commercial plugin.

## Practical edits and failed controls

**Move the room to the last accent.** Split H1 with complementary fades at 68–80 ms. The later slice contains the remaining source as well as room sound. Add the slices back together and the exported reconstruction differs by at most one PCM16 count. Compare every hit carrying the whole room with identical early slices and only the last tail enabled. Intervals shorten from 300 to 150 ms. With full tails, median level in the 40 ms before each hit rises from −19.8 to −14.9 dB relative to the first attack. With the selective tail these gaps are silent by construction. The latter preserves a sense of scale at the phrase ending. Keep some intermediate tails for a less abrupt space change.

**Trade rooms between sounds.** Combine D1's edge with H1's decay. A secondary pitched sound becomes apparent at the splice. If this reads as two objects, use H1's own head or shorten the borrowed tail. A tail slice is an audio layer, not a measured room impulse response.

**Use failed effect instructions as sound design.** For F1–F3 the 250–750 ms dominant bins were 561, 575 and 559 Hz. None showed octave doubling in that comparison. The 20 ms windows either side of one second changed by less than 3 dB in magnitude, whether timed from file start or contact. No clear hard gate was heard. A weak moving partial could escape this test. We kept F1's first 80 ms, crossfaded a processed return toward a double-speed copy and faded the bus from 990 to 1,000 ms. The dominant bins were now 557 and 1,120 Hz, with exact silence from one second. The final variation places a reversed H1 tail before the strike. The original prompt supplied character and the edit supplied timing.

## Audition map

All originals and the final preview were reviewed through mono listening copies. Stereo observations come from measurements. The cuts are matched on early RMS before adding effects. The complete sounds have different perceived loudness. This is an editing demonstration, with no blind preference or loudspeaker test.

| Start, s | What to listen for |
|---|---|
| 0 / 1 / 3 / 6.5 | Aligned D1, T1, H1 and F1. The booth is a short click, the reservoir leaves a distinct pitched trail. |
| 8.5 / 9.1 / 9.7 / 10.3 | Same order with just the first 80 ms. The F hit still has a rounded pitched body. |
| 11 / 14 | D1 plus synthetic stereo return with 6 and 80 ms predelay. |
| 17 / 20 | D1 with the H1 tail, then the H1 attack in a new synthetic space. |
| 23 / 28 | Full H1 at every hit, then H1 tail on the final hit only. |
| 33 / 35 / 37 | Generated F1, rebuilt octave and gate, then reversed reservoir into the rebuilt effect. |

## Replay

Run from the project root with Python 3, NumPy 2.3.5 and SciPy 1.17.0. Supply the 13 original WAVs named by request ID in one directory. Use a fresh output directory. Same-session rerender reproduced all 39 WAVs and seven CSVs byte for byte. New generations provide a fresh test. No original audio or continuation state is published here.

```sh
python scripts/analysis/space.py path/to/raw new-space
for f in new-space/*.csv; do diff "data/2026-12-26-space/$(basename "$f")" "$f"; done
```

- Raw start is the first non-overlapping stereo 1 ms RMS frame within 20 dB of maximum. Timings are relative to this zero-based start except abs_gate_drop_db. Gate drop is before/after power in adjacent 20 ms windows at one second. Peak and last30 use non-overlapping 5 ms stereo RMS frames. The last qualifying frame is reported by start time. Mono change uses power of the channel average relative to mean channel power. The reporting floor is −150 dB.
- Head, tail and late are 0–80, 250–750 and 1,000–1,500 ms. Peak bins use a Hann window, mean L/R spectral power, 1 Hz zero-padded grid, 100–9,999 Hz. These are spectral maxima, without a fundamental-frequency estimate. Ignore tail frequencies and width near the noise floor.
- For distances, Hann-window each 20 or 80 ms excerpt, average L/R spectral power and normalize the energy in 21 third-octave bands bounded by 125 Hz and 16 kHz. Hellinger distance equals the Euclidean distance between square-root distributions divided by √2. Short windows, onset placement and band boundaries influence results.
- [Alignment](../data/2026-12-26-space/alignment.csv) scales all heads to the quietest 80 ms RMS, retains 3.4 s from onset and applies an eight-frame opening fade and 30 ms closing fade. [Exports](../data/2026-12-26-space/edits.csv) share one final gain placing the largest sample peak at −3 dBFS, rounded to stereo PCM16. Files named head last 80 ms. [Preview](../data/2026-12-26-space/timeline.csv) uses the same gain with a 40 ms slot fade. The original WAVs are separate.
- The synthetic return convolves the first 200 ms of the averaged input with independent stereo noise, frequency-dependent decay and four early taps per side. Wet RMS at 250–750 ms is set 17 dB below the input head. The script defines filter coefficients, seeds, taps, crossfades, pattern and gains. Processing used Python only.

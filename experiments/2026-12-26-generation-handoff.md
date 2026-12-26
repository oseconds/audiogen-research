# How much should AudioGen render before a sampler or synth takes over?

2026-12-26 KST · Handoff 01 · OpenAI Sound in ChatGPT Work · six new renders, four candidates, 37 derived WAVs including a synthetic control. This is a small production test. The backend model and omitted defaults are unknown.

**Start by describing the contact and the way the object rings.** In this batch both such takes were usable at the level screen. For a single low hit, try playback rate and an end fade first. If that slows the attack too much, keep a short slice and give pitch and release to a second voice. Listen to the body alone before deciding the generated layer earns its place.

[Exact requests](../data/2026-12-26-handoff/requests.json) · [Original measurements](../data/2026-12-26-handoff/raw.csv) · [Derived measurements](../data/2026-12-26-handoff/edits.csv) · [DSP script](../scripts/analysis/handoff.py) · [Next comparisons](../docs/hybrid-production.md#what-to-generate-and-what-to-finish-elsewhere)

## Brief and controls

Build a close, brittle bamboo-on-membrane hit. For a dense passage, aim for a strong 110 Hz body and no signal from 300 ms after contact. Then change the pitch to 165 Hz while keeping the articulation. The working hypothesis was that a generated attack could survive a pitch revision more easily if the body were independent. Compare the cost of that extra layer with a single sample at a lower playback rate.

Each call used generate_audio with 1.5 s, 32 sampling steps, constant audio guidance 3 and churn 0. No sections, transcript or reference. Run suffixes 1 and 2 used seeds 4261 and 4262, respectively. A requested only the action, perspective and isolation with a cue at 0.2 s. B appended a description of hollow elastic ringing. C appended a 110 Hz target and fade by 300 ms to B. Same-seed captions produce different waveforms. This is a comparison of production strategies, with no matched source guarantee. Only C was asked to meet the numbers directly. The evaluation clock starts at detected contact, allowing the full 300 ms even if the wording could be read as an absolute endpoint.

## What came back

All originals were 48 kHz stereo PCM16, 72,000 frames. The table uses the unmodified files. The analysis averages channels for the body and end measurements. See the CSV for hashes and absolute levels.

| Run | Request depth | Peak 1 ms RMS, dBFS | Start, ms | Body peak, Hz | Last frame within 30 dB, ms |
|---|---|---:|---:|---:|---:|
| A1 | Contact | −7.0 | 495 | 445 | 107 |
| B1 | Contact + ring | −7.6 | 253 | 387 | 306 |
| C1 | Contact + ring + numbers | −8.2 | 101 | 448 | 436 |
| A2 | Contact | −70.6 | — | — | — |
| B2 | Contact + ring | −7.5 | 253 | 431 | 196 |
| C2 | Contact + ring + numbers | −39.1 | — | — | — |

**Two weak outputs.** After inspecting levels we used a local screening rule of at least −35 dBFS peak 1 ms RMS. A2 was effectively silent at playback level. C2 had a faint short event, more evident with a temporary +25 dB listening boost, and lost 7.42 dB in a full-file mono average. Both remain in the CSV with automatic estimates that are unreliable as musical descriptors. The screen is specific to this batch. A quiet recording can still be useful. Neither failure was replaced.

**The numeric prompt changed more than pitch.** C1 sounded rounder and rang longer than A1. Its 110 Hz bin was 51.8 dB below the dominant body bin. The 448 Hz maximum does not establish the fundamental. The 0.2 s onset also varied across takes. Repositioning each hit was inexpensive. With two seeds, these results cannot rank prompt styles by success probability.

## Compare three ways to finish the same source

| Source | Direct body peak, Hz | Rate change + trim, Hz | Direct → rate + trim → 35 ms hybrid peak time, ms | Rate only, last −30 dB frame, ms |
|---|---:|---:|---|---:|
| A1 | 445 | 108 | 7 → 29 → 11 | 435 |
| B1 | 387 | 110 | 13 → 48 → 16 | 1069 |
| C1 | 448 | 119 | 9 → 56 → 7 | 1836 |
| B2 | 431 | 131 | 9 → 35 → 15 | 779 |

1. **Rate alone** gave B1 a pleasing low knock with a much longer ring. Rate plus a fade met both spectral and duration targets there. Its peak arrived 35 ms later. The rate shift changes which part of a moving pitch occupies the analysis window. For example, B2 measured 131 Hz after a nominal 431-to-110 shift. Check the output before committing a multisample.
2. **Separate body** gave all 12 source/window combinations a dominant bin at 110 Hz, then 165 Hz on the second pass. All were zero from 300 ms by construction. This checks the renderer. It says little about which sound is more musical. With 12 or 35 ms cuts, the source has already ended before the body analysis window. The 85 ms version overlaps that window.
3. **Body alone** supplies the requested tone with a soft onset. In the mono preview B1's 12 ms contact adds a short tick, 35 ms lets more of the knock through and 85 ms leaves a distinct upper ring. For a compact attack try 35 ms first here. At 35 ms, changing the source from A1 to C1 still changes the edge. The original WAV's full decay is unnecessary for that use.

**Why test several cut points?** Before final gain, the 12, 35 and 85 ms B1 slices kept approximately 16%, 59% and 91% of the energy in its first 300 ms. The 35 ms A1 slice kept about 95%. This includes early ringing. It cannot measure how recognizable an object is. Pick a window by the feature that survives, then audition the fastest repetition. No context test in a finished track was performed.

## Listening sequence

Reviewed all six originals and the 14.4 s comparison in mono. Each slot lasts 1.2 s with 100 ms lead-in. The preview uses peak-normalized derived files, with up to 1.05 s per slot and a 20 ms end fade. Slot 4 abbreviates the long decay. These are not loudness-matched preference tests.

| Slots | Sounds in order | Listen for |
|---|---|---|
| 1–3 | A1, B1, C1 direct | What did extra prompt detail change before synthesis? |
| 4–6 | B1 rate, B1 rate + trim, sine body alone | Is the slower impact useful? Is any contact needed? |
| 7–9 | B1 contact for 12, 35, 85 ms over 110 Hz | Where does the upper ring start to compete? |
| 10–12 | B1 35 ms over 165 Hz, then A1 and C1 35 ms over 110 Hz | Compare against slot 8 for a pitch revision and two source swaps. |

## Replay and measurement definitions

Use the six original WAVs named A1.wav through C2.wav in a separate folder. Python 3, NumPy 2.3.5 and SciPy 1.17.0 were used. The output directory must be new. The originals and continuation data stay private. New generations test the workflow with different audio.

```sh
python scripts/analysis/handoff.py path/to/raw new-output
diff data/2026-12-26-handoff/raw.csv new-output/raw.csv
diff data/2026-12-26-handoff/edits.csv new-output/edits.csv
```

- Onset is the first non-overlapping 1 ms stereo RMS frame within 24 dB of the maximum. Start frame is zero-based. All edits use (L+R)/2 from that frame. Peak time and last30 use mono 1 ms RMS relative to the clip's own maximum. Last30 is the start of the last qualifying frame, with time measured from detected onset. Mono loss uses mean mono power over mean per-channel power on the whole original.
- Body peak is the strongest 60–1500 Hz bin of a Hann-windowed 45–205 ms excerpt, zero-padded to a 1 Hz grid. The grid is finer than the resolving power of this short window. Body and tail levels are RMS in 45–205 and 300–600 ms. Exact zeros are reported as −200 dBFS by convention.
- Direct edits align onset, average channels and adjust gain. Rate uses polyphase resampling with output/input length ratio measured peak Hz divided by 110, played at 48 kHz. Rate-cut additionally fades linearly over 280–300 ms and pads to 600 ms.
- Hybrid renders keep 12, 35 or 85 ms from the aligned source, with a final 4 ms linear fade. A zero-phase sine starts at contact at 110 or 165 Hz, scaled by 0.65 × (1 − exp(−t/0.003)) × exp(−t/0.080) for t in seconds. Fade and padding match rate-cut. Contact energy in dB is relative to the first 300 ms of aligned source before mixing. Body-only omits the contact.
- All derived hits are individually scaled to −4 dBFS sample peak and rounded to mono PCM16. Gains and output hashes are in edits.csv. This implementation used Python. Live, SC and plugin equivalents are proposals. No comparative CPU or operator-time benchmark was run.

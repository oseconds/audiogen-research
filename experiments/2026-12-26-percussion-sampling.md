# Do sampling controls recover a missing percussion cue?

2026-12-26 KST · OpenAI Sound / AudioGen in ChatGPT Work · model version unknown. Seven fresh generate_audio calls, no DAT input. [Exact requests](../data/2026-12-26/cue-requests.json) · [Raw WAV hashes and metrics](../data/2026-12-26/cue-sweep.csv) · [Analysis](../scripts/analysis/cue_sweep.py)

We tested whether changing one sampling field improves timed hit coverage. Seed 2601, 4 s, identical caption and sections. Targets were a rubber kick at 200 ms, wooden click at 1,500 ms and metal pin at 2,800 ms. S0 explicitly set 48 steps, guidance 1.5 and churn 0. S6 repeated S0 after the other runs.

| Preview start | Run | Change | Detected starts (ms) | Within ±100 ms | Listening notes from mono review |
|---|---|---|---|---:|---|
| 0 s | S0 | baseline | 175, 2845 | 2 | Kick and short high tick, no middle click |
| 4 s | S1 | 1 step | 0, 130 | 1 | Faint pitched sound. Two threshold groups do not establish two strikes |
| 8 s | S2 | 128 steps | 175, 2845 | 2 | Very close to S0 |
| 12 s | S3 | guidance 0 | 170, 2845 | 2 | Shorter, sharper pair |
| 16 s | S4 | guidance 5 | 345, 2845 | 1 | First hit present but late by 145 ms |
| 20 s | S5 | churn 100 | 1505 | 1 | Only the middle click |
| 24 s | S6 | baseline repeat | 175, 2845 | 2 | Same missing cue as S0 |

## Method and limits

Use the seven untouched 48 kHz stereo PCM16 WAVs in a private folder. Run `python3 scripts/analysis/cue_sweep.py /path/to/folder`. The source files are private. The stereo preview concatenates S0–S6 with 5 ms linear edge fades and gain ×0.65 per take. Only the original files enter the metrics.

Flag 5 ms non-overlapping stereo RMS frames above −50 dBFS. Split if consecutive active frame indices differ by more than 20. Count a target as matched if a group starts within 100 ms. This measures timing coverage, not timbre. S4 illustrates how the tolerance affects the count. Active time sums flagged frames. The high-band ratio uses one-sided rectangular FFT power at and above 8 kHz divided by total one-sided power. Correlation and mono change use the [common conventions](../scripts/analysis/README.md). Residual is full stereo difference power relative to S0 without alignment or gain matching.

S1 had L/R correlation −0.887 and whole-file mono change −12.02 dB. This differs from the single-bin bass finding in P3. The S6 residual was −32.73 dB against S0, versus −26.15 dB for S2. Neither difference implies perceptual improvement. No condition met all three timing targets. On this seed, spending more steps did not recover the missing event. For production, audition S5 as a separate click before requesting another take. Preserve the originals for analysis.

**Next control.** Repeat S0 and S5 across independent seeds. Compare the same three cues with one isolated request per sound. Keep number of calls and seconds generated separate from usable hit count.

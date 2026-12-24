# Reference sources for drum loops and granular resampling

2026-12-24 KST · ChatGPT Work · Sound / AudioGen · unknown model version. Four independent text generations. No continuation was tested on these four parents. This study asks whether timing and isolation are usable before preparing a continuation.

[Requests D0–D3](../data/2026-12-24/runs.json) · [Raw WAV hashes and levels](../data/2026-12-24/raw.csv) · [Onset periods](../data/2026-12-24/period.csv)

All used 48 steps, guidance 1.5 and churn 0. Seeds differ. The 48 kHz PCM16 stereo originals were auditioned and measured separately. The brief listening notes describe this session only.

| ID | Seed | Source and duration | Result | Mono change |
|---|---:|---|---|---:|
| D0 | 12040 | Break, 12 s | Rolling acoustic break with ghost notes. Strongest onset lag 1,500 ms (0.779), consistent with eight 4/4 bars at 160 BPM. | −0.023 dB |
| D1 | 12041 | Machine, 9.6 s | Sparse kick, ticks and rim. Strongest onset lag 2,400 ms (0.745), consistent with four bars at 100 BPM. The last 200 ms are quiet. | −0.171 dB |
| D2 | 12042 | Pads, 12 s | Eight isolated attacks, contrasting woody and metallic transients. Last event near 10.66 s leaves a long quiet tail. | −0.001 dB |
| D3 | 12043 | Grain, 12 s | Audible rubbing, creaks, little gaps and clicks. The requested steady level was uneven. Raw RMS −46.19 dBFS. | ≈0 dB |

The lag test checks repetition, not downbeat alignment or a seamless loop. Listen across two copies before trimming. D2 used eight fixed 1.5 s slots. The editor trimmed around absolute sample peaks above 0.0008 with 100 frames of pre-roll, 2,400 frames of tail allowance and a 960-frame fade-out. The [eight edited slices](../data/2026-12-24/edits.csv) differ from the later [automatic candidates](../data/2026-12-24/candidates-D2.csv), which also found eight regions at −50 dBFS and a 160 ms gap.

The listening montage scaled each take by the lesser of 0.7 divided by sample peak and 0.085 divided by standard deviation, applied a 20 ms end fade and inserted 0.5 s gaps. Do not use that gain-adjusted montage to measure source level. The continuation state belongs to each original recording, including its silence.

**Next control, proposed.** Keep D0 fixed and compare a request for the same groove against a request for granular disintegration with the same seed and settings. Score the 1,500 ms lag and the join separately. D3 would need a separate baseline.

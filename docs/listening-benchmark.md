# Comparing audio input across models

[AW-01 baseline](../experiments/2026-12-26-astra.md) · [Per-trial evidence](../data/2026-12-26-astra/) · [Scorer](../scripts/analysis/listen_compare.py)

## Keep the question fixed

Compare one model or one route at a time. Log a new run ID, date and timezone, displayed model, reasoning setting if known, app, attachment or tool path, format, channel handling, gain, duration, file hash, order, prompt, context resets, retries and omissions. Use a fresh session without the baseline report, keys, screenshots or tool analysis. If possible separate the operator who shuffles files from the listener. Collect the first response before retrying. Retain the unmodified first score.

For each item ask the reviewer to use only the audio, return answers in order and mark uncertainty with a question mark. Keep the words and A/B order hidden. Send only the WAV or MP3 and the relevant task. Shuffle files within a block and keep a mapping to original filenames. Run identical orders across models, then counterbalance across repeats. Record if multiple items share a turn. The prompts below standardize future runs. AW-01 used these tasks with the experimenter also acting as listener.

| Set and file prefix | Prompt to give the listener |
|---|---|
| channel A | Each second contains a spoken word or silence. Write the words, using a dash for silence. |
| channel B–E | Ignore the short marker every second. Is there another tone in that second? Return 1 or 0 per slot. |
| channel F–H | Ignore the short marker every second. Count the remaining pulses, 0 to 3. |
| timing D, monitoring A–D and K–M | Each second contains one or two clicks. Return the count for each second. |
| timing T | Each two-second group has seven hits. Is the fourth early, on time or late? Use E, O or L. |
| timing B | Estimate integer BPM from this eight-second excerpt. Lower tones are quarter notes, high tones are offbeats. |
| timing S, F, G | Which half has the delayed offbeats? Choose A for first or B for second. |
| monitoring E–H | Every two seconds, ignore the short marker and count 0 to 3 pulses. |
| monitoring I, J | In each 1.5-second pair, which tone is louder? Choose A or B. |
| length | Write the five English words in order, separated by spaces. Use a dash for an unheard word. |
| mix, sequence | Each 2.5-second pair contains two one-second sounds separated and followed by 250 ms of silence. Which has three periodic dips in the sustained tone? Use A for first or B for second. |

## Score the same files

The public repository includes six CSVs with SHA-256 identities. The operator retains the audio separately. From the repository root, using Python 3.10 or newer, run

```bash
python scripts/analysis/listen_compare.py baseline
python scripts/analysis/listen_compare.py verify /path/to/audio
python scripts/analysis/listen_compare.py template new-run.csv
# Fill the response column in the copy, then run
python scripts/analysis/listen_compare.py score new-run.csv
```

The operator pack uses the same paths under audio/. The template has 915 rows for 276 items. Preserve file and slot. Use OMIT for each slot of an unavailable file, ? for an abstention and - for silence in the word test. Leave unrun groups as ? and exclude them from comparisons. Report total coverage alongside answered scores. Never treat a transport failure as an auditory miss. The sequence condition reuses mix material. Do not pool these outcomes into a model ranking.

**Channel warning.** The channel table includes cue predictions under a mono and sampling-grid hypothesis. A cue match for a missing word or canceled tone indicates consistency with that prediction. It does not indicate better fidelity. Report words and detections by physical condition with blank false alarms. Timing/B uses absolute BPM error. Other tasks use exact slot matches. For length, compare returned and omitted items first, then per-position word matches. P09 was excluded from AW-01 accuracy because its key appeared early. Omit it from paired comparisons.

## Generate new trials

These examples use NumPy, SciPy and FFmpeg with Flite and libmp3lame. Work in new output folders. Keep keys away from the reviewer. Scripts write only local files.

```bash
python scripts/analysis/listen_length.py check.mp3 30 48000 1 128 3201
python scripts/analysis/listen_mix.py build review D0.wav D1.wav --seed 261226
# Fill review/answers.txt with four A/B responses per file.
python scripts/analysis/listen_mix.py score review
python scripts/analysis/listen_check.py review
python scripts/analysis/listen_sequence.py review 88413
```

Without D0 and D1, run `python scripts/analysis/listen_mix.py build fixture` to use two deterministic noise beds. They validate the method and do not replicate the drum stimulus. Supply any two authorized 48 kHz mono or stereo PCM16 WAVs of at least eight seconds for a new study. Different sources, seeds or builds need their own log. Only compare matched hashes as exact replications. The original mix key, 40-second regrouping and P01 MP3 reproduced locally. Legacy WAVs require the archived files for exact replay.

[Listening-copy utility](../scripts/analysis/listen_proxy.py) takes an unprocessed WAV and writes a new mono 48 kHz PCM16 copy. Select left, right, mid or side before conversion. Preserve the source for measurement. Do not normalize comparisons of loudness.

```bash
python scripts/analysis/listen_proxy.py input.wav air.wav half --band 12000 20000
python scripts/analysis/listen_proxy.py input.wav sub.wav fast --band 20 120
python scripts/analysis/listen_proxy.py input.wav clicks.wav quarter --duration 1
python scripts/analysis/listen_proxy.py input.wav contour.wav env --start 0.3 --duration 0.04 --zoom 64 --normalize
```

## Legacy stimulus notes

All original review items are PCM16, 48 kHz except channel C at 44.1 kHz. Only channel A uses stereo. For channel A, the first five seconds also appeared at 24 kHz before the four 48 kHz excerpts were scored. The three earlier sets used random order with no retained global seed. The archived order, responses and per-item hashes are the replay reference.

- **Channel.** A uses left, right, identical and opposite polarity signals. B and C vary start phase at 12 kHz with 11.8 kHz and blank controls. D sums or subtracts 11,995 and 12,005 Hz. E uses a −50 dBFS RMS noise bed and 640 ms tones. F–H use 540 ms total pulse time per occupied second. Column target holds the physical stimulus.
- **Timing.** D uses 1 ms Hann-windowed 3 kHz hits with equal total energy. T offsets beat four of seven at 250 ms spacing. S shifts every other eighth at 120 BPM. F and G compare straight and triplet swing at 195 BPM sixteenths. G is a four-times-longer resynthesis with lower pitch. Its edge ramps were not scaled.
- **Monitoring.** A–D use peak-aligned 6 ms compound clicks, single or 19.23/38.46 ms apart. C uses Rubber Band at tempo 0.25, crisp transients, percussive detector and short window. E–H change signal speed before adding noise and markers. I/J compare two levels inside one file. K–M compare 1 ms transients at 1, 2, 5 and 10 ms spacing. M expands the analytic magnitude 64 times onto 830 Hz. Archive source IDs are local to related conditions.

Report content failures separately from processing failures. A single successful long recording does not establish stable coverage across files or products.

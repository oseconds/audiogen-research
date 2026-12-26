# Audio review for agents — when to listen, measure or do both

**Choose the evidence for the claim.** A listener can report whether a pickup feels late or a tail steals the next accent. A waveform can establish which sample changed. A decision about what to fix often needs both.

[Two failure cases and review history](../experiments/2026-12-26-listening-and-measurement.md) · [Report template](#report-template) · [Production decisions](production-notes.md) · [Measurement definitions](../scripts/analysis/README.md)

## What counts as direct listening?

Direct model listening means the reviewer received audio content in the current context and evaluated it. Name the actual representation and interval. A file link, successful conversion, playback command, plot, transcript, generation prompt or previous agent's description alone establishes no listening. If a tool invocation returns no accessible audio, mark the review unconfirmed. Do not infer the model's internal codec, audio token count, hearing limits or stereo preservation from a successful upload.

A producer listening on monitors and an agent reviewing an audio input are separate reviewers. An agent can suggest a preference and describe what stood out. Only the producer can report what they heard in their room and whether it fits their intent. A direct review is necessary for a claim about a listening impression. Perceptual estimates can help choose where to listen.

For a session checklist, see [human monitoring, model audio input and stereo meter traps](monitoring.md). The [hidden-order checks](../experiments/2026-12-26-monitoring.md) include missed 16 kHz bursts and an unresolved left/right test.

## Decide by question

| Production question | First pass | Follow-up and limit |
|---|---|---|
| Does the groove pull forward? Does a break feel earned? | Listen through the lead-in, transition and recovery in order | Check onset offsets, energy and density if the change feels wrong. A beat grid cannot decide intent. |
| Does a scrape feel like rubber, a voice or a machine? Is the repetition tiring? | Listen without the prompt first when possible. Loop in context. | Use spectra and envelopes to find replaceable parts. A plausible sound cannot prove its physical origin. |
| Does a sample match its prompt? | Listen for the action and unwanted extra sources | Check cue times, silences, repeats and tails on the original. Report timbre and timing separately. |
| Are the file, duration, gain, format and rerender correct? | Inspect headers, frames, hashes, sample peaks, RMS and null residuals | Distinguish identical file bytes from identical decoded samples. A clean meter cannot establish a clean-sounding edit. |
| Is the ending clipped or is a loop clicking? | Listen across repeated seams and the full exit | Zoom in on the waveform, endpoint steps, transient energy and spectrogram. Audition the revised splice at the target rate. |
| Is a bass note wrong or a chord clashing? | Listen to the harmonic turn with and without the suspect layer | Check a pitched stem or MIDI against the bass, moving partials, tuning and onset overlap. Keep alternative readings if ambiguous. |
| Is a drum weak in mono or is the room too wide? | Measure stereo first, then audition stereo and a defined fold separately | Check L/R and mid/side by window and band. If only mono is available, report the mono impression and leave perceived width unverified. |
| Did an EQ move hurt punch? | Level-match and alternate in the phrase | Inspect envelopes and pre/post peaks. For related signals compare path delays and the recombined response. A phase plot alone cannot prove the cause. |
| Can I ship this file? | Measure the target render and listen through the intended release format | Check boundaries, intelligibility, distortion, translation and the actual delivery spec. Flag any playback environment still untested. |

## Match the method to the time scale

- **Waveform and envelope.** Inspect start offsets, cuts and local dynamics. Sample peak is a maximum. RMS needs a time interval and channel rule. Neither gives a listening verdict. Use an appropriate [BS.1770 meter](https://www.itu.int/rec/R-REC-BS.1770) for specified loudness and true-peak checks. Label oversampled estimates as such.
- **Spectrum and spectrogram.** A full-file magnitude FFT collapses timing. A short-time Fourier transform (STFT) preserves a time axis. Start with a short window for attacks and a longer window on stable low notes. State sample rate, actual window length, FFT length, hop and taper. A spectrogram image can localize a feature but a color scale may hide quiet detail. Measure exact values from the signal.
- **Pitch and harmony.** At 48 kHz a 65,536-point FFT has 0.7324 Hz bin spacing. A full 65,536-sample window spans 1.365 s and can cross a chord boundary. [Zero padding](https://www.mathworks.com/help/signal/ug/amplitude-estimation-and-zero-padding.html) gives a denser grid without adding observation time. A [chroma representation](https://www.audiolabs-erlangen.de/resources/MIR/FMP/C3/C3S1_SpecLogFreq-Chromagram.html) folds octaves together. Several high peaks may be harmonics of one note. Treat key, voicing and bass-note conflicts as separate questions. Verify against isolated stems or the score where available.
- **Stereo and phase.** Inspect a vectorscope for patterns, then check short-window correlation, band energy, polarity and delays. Record whether the fold is (L+R)/2. A global positive reading can hide a local bass null. Restoring gain before the comparison can hide the loss. Do one fixed-gain fold and, if necessary, another gain-matched pass for timbre. A mono review cannot verify stereo localization.

## Prepare the right listening copy

1. Keep the original and record its identity. Separate the generated take, the actual edit, the audition montage and the delivery encode. Store edited and source timestamps separately.
2. For form, start with a continuous passage containing enough lead-in and aftermath. If file size is the bottleneck, a 160–192 kbps MP3 can be a practical review copy when accepted. File size, accepted duration and model context are distinct limits. Never assume a smaller file gives more audio tokens or that a displayed segment proves complete coverage.
3. For a click, breath, tail, clipping, timing or codec question, return to a lossless excerpt at the source rate. If the task is to judge the encode, compare the actual decoded delivery file against its source. Keep review gain and normalization explicit. Do not measure the source's crest factor on a normalized proxy.
4. If a passage must be split, keep order and overlap. One example is 0–9, 8–17, 16–25 s. Report the union of received intervals, including gaps. A full set of chunks supports a coverage claim. It does not recreate one uninterrupted listen. Put a disputed transition inside a fresh excerpt.
5. Write a time-coded impression, then check it against a measurement. If the answers disagree, check file versions, alignment, channel folding, codec and gain before inventing a cause. Audition the smallest repair in the same phrase.

## Report template

Copy the relevant lines. Use “unknown”, “not heard” or “not measured” for missing evidence.

```text
Question and decision to make —
Source ID, version, format and time origin —
Direct listening — reviewer, actual file/proxy, channels, rate, gain, intervals, gaps
Impression — timestamp and what changed in context
Measurement — file, channels, range, method, units, result
Inference — proposed cause, competing explanation and confidence
Decision — keep, edit, replace or defer, and the check that could reverse it
Still unverified — stereo transport, uncovered sections, translation, version or other limit
```

**Example.** In the Handoff 03 mono preview at 17.00–25.25 s, both voices share a stuttering gesture and the second rings more. The [timeline](../data/2026-12-26-motion/timeline.csv) places the second entry at 21.25 s. The [renderer](../scripts/analysis/motion.py) establishes that both use the R2 controls. Similarity by ear alone cannot establish shared control data.

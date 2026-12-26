# Research contribution guidance

This public repository documents independent black-box experiments in AI audio generation, model listening and perception, and hybrid audio production with measurement and DSP. Initial studies focus on OpenAI Sound / AudioGen and GPT-6.3 Astra audio input. Read README.md and docs/experiment-protocol.md first. Prefer primary run data and actual output measurements over previous chat summaries.

- Record exact reproducible comparisons and failures. Mark session-reported, independently verified, and proposed observations separately. Do not convert tentative interpretations into service specifications.
- Preserve original output and separate derived files; do not regenerate missing audio or claim listening when only DSP inspection was done.
- Never commit signed .dat continuation data, account-specific identifiers, authorization headers, credentials, signed links, private conversation transcripts, protected reference material, or unrelated project files.
- Use normal supported generation/extension and read-only analysis of authorized output. No assumptions about undocumented model architecture, serialization, or determinism.
- The maintainer may approve public release of sanitized samples, metrics, and analysis scripts separately. Avoid committing audio binaries by default.
- Update the README experiment index when adding a new report. Use descriptive English titles and stable terms (AudioGen, Sound, latent extension, audio DSP, sampling, phase coherence, model listening, audio evaluation, reproducibility), not keyword spam.

Follow the [audio review guide](docs/listening-and-measurement.md). Label direct impressions, measurements and inferences separately. Record received intervals, review format, channel path and gain. Only claim stereo or full coverage when supported. Mark unavailable audio explicitly.

For Foley analysis, gesture extraction, MIDI CC, phase modulation or resonator synthesis, start with the [single-file tutorial](docs/motion-transfer.md). Distinguish the generated test fixture from the original private R2 recording.

If a session yields a reusable production technique, add it to [production notes](docs/production-notes.md). Include the symptom, what to preserve, a listening test, when to reverse the move and a link to evidence. Keep project preferences separate from measurements.

## Recording new work

For each new audio experiment performed for this repository, use the KST session date. Add an English report in experiments/YYYY-MM-DD-topic.md and a row in the root README in the same commit. Link the run IDs to public-safe requests, results and method versions. Keep separate studies on the same day in distinct folders or use unique IDs. Preserve the historical snapshot and explain corrections.

Choose [audio-model-evaluation](skills/audio-model-evaluation/SKILL.md) for model experiments or [audio-production-workflow](skills/audio-production-workflow/SKILL.md) for creative production. The legacy [audiogen-research](skills/audiogen-research/SKILL.md) remains repo-based. For edits include the source ID, channel policy, frame offsets, fades and gain. Record automatic candidates separately from accepted edits. Before pushing, run the applicable checks, review the diff for private data and verify the destination branch. For authorized repository updates commit and push the report, safe data, script changes and index together. Verify the pushed revision.

## Packaging and licensing

Keep canonical study documents, run data and reusable code in their existing paths. Each new skill folder must work independently when copied alone: all required relative links resolve inside the folder, its name matches the directory, and the MIT notice travels with it. Optional canonical resources are external links. Do not copy historical answer keys into an installable skill. Follow [licensing scope](LICENSE.md); do not relicense third-party content or private assets.

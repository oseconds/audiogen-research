# Research contribution guidance

This public repository documents independent black-box experiments with OpenAI Sound / AudioGen. Read README.md and docs/experiment-protocol.md first. Prefer primary run data and actual output measurements over previous chat summaries.

- Record exact reproducible comparisons and failures. Mark session-reported, independently verified, and proposed observations separately. Do not convert tentative interpretations into service specifications.
- Preserve original output and separate derived files; do not regenerate missing audio or claim listening when only DSP inspection was done.
- Never commit signed .dat continuation data, account-specific identifiers, authorization headers, credentials, signed links, private conversation transcripts, protected reference material, or unrelated project files.
- Use normal supported generation/extension and read-only analysis of authorized output. No assumptions about undocumented model architecture, serialization, or determinism.
- The maintainer may approve public release of sanitized samples, metrics, and analysis scripts separately. Avoid committing audio binaries by default.
- Update the README experiment index when adding a new report. Use descriptive English titles and stable terms (AudioGen, Sound, latent extension, audio DSP, sampling, phase coherence, reproducibility), not keyword spam.

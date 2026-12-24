# Experiment recording protocol

This repository is an experiment index, not a claim that an interface or model is universally available. Every run should identify its test environment and date.

## Required for each study

1. Research question and hypothesis, distinguished from observed result.
2. Test date, product surface, available generation capability, model if actually identified, input mode; never guess the model.
3. Exact public-safe prompt, duration, seed, sampling steps, guidance, churn and other settings actually used; list unknown values as unknown.
4. Reference condition (none, continuation from an authorized generated output, etc.), source provenance and intended changed variable. Avoid publishing signed latent data, private IDs or signed URLs.
5. Original output format and hashes; separately record any trim, gain change, mono downmix, resampling, normalisation or other review processing.
6. Analysis method and script version, windows, sample rate, thresholds, units and channel conventions. Report outcomes for every variant including failures. Keep machine-readable CSV/JSON alongside the report when available.
7. A/B or baseline/control comparison, measured results, subjective listening notes and limitations. Distinguish what was directly listened to from plots/DSP inspection.
8. Reproducibility: identify the exact raw materials needed, tests that were rerun, and which are unavailable or private.

## Suggested layout

```
experiments/YYYY-MM-DD-short-title.md
data/YYYY-MM-DD-short-title/metrics.csv
scripts/analysis/  # read-only DSP analysis of supplied/generated files
```

Raw output and media are optional; do not include them by default without confirmed authorization for public redistribution. Do not include latent .dat, tokens, account identifiers, signed URLs, private chat logs, protected reference audio, or unrelated work files.

Add dated, clearly linked reports rather than rewriting historical results without explanation. Correct errors transparently. Keep the root README short, discoverable, and linked to the latest validated evidence.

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

Use the [listening and measurement template](listening-and-measurement.md#report-template) for review evidence. Preserve source and audition timecodes separately. Plot-only, transcript-only and prior-session evidence should be labeled as such.

## Suggested layout

```
experiments/YYYY-MM-DD-short-title.md
data/YYYY-MM-DD-short-title/metrics.csv
scripts/analysis/  # read-only DSP analysis of supplied/generated files
```

Raw output and media are optional; do not include them by default without confirmed authorization for public redistribution. Do not include latent .dat, tokens, account identifiers, signed URLs, private chat logs, protected reference audio, or unrelated work files.

Add dated, clearly linked reports rather than rewriting historical results without explanation. Correct errors transparently. Keep the root README short, discoverable, and linked to the latest validated evidence.

## Public evidence levels

- **Request object** means the executed inputs were retained with private reference paths replaced by a parent ID.
- **Call code** means the operator reconstructed arguments from the actual invocation code, including evaluated section times.
- **Same-session replay** means reanalysis of the original files or reconstruction of edits from those same files. State whether the WAV bytes matched.
- **Independent replication** needs a separate execution and its own provenance. Record both success and failure.
- **Proposed** marks unexecuted prompts, controls or parameter sweeps.

For each new study include a short production decision. Specify which step benefits from another generation, which step is deterministic editing, and what requires listening. Use the [worked example](prompt-and-dsp-workflow.md). Keep unknown server defaults separate from explicitly chosen baseline values.

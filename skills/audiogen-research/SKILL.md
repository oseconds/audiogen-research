---
name: audiogen-research
description: Plan and record reproducible OpenAI Sound (AudioGen in ChatGPT Work) prompt tests, DAT continuation comparisons, one-shot edits and Python WAV analysis. Use for research or production QA when the user asks for a controlled comparison or reproducible audio workflow.
---

# AudioGen experiment workflow

Read the [repository index](../../README.md), [protocol](../../docs/experiment-protocol.md) and [prompt and editing guide](../../docs/prompt-and-dsp-workflow.md). This skill supplies a research procedure. Generation requires an available Sound interface.

Choose [listening, signal analysis or both](../../docs/listening-and-measurement.md) by the claim. Log which audio the reviewer actually received, channel conversion, time coverage and any gaps. Keep proxy impressions, original-file measurements and inferred causes distinct.

For [monitoring](../../docs/monitoring.md), hide expected outcomes before auditioning when possible. Distinguish model input checks from human playback. If localization is uncertain, audition separate channels and leave perceived position open. Verify a claimed mono repair against the original Mid at fixed gain.

For production work, start with [edit, layer, replace or resample](../../docs/hybrid-production.md) and the [playable kit roadmap](../../docs/production-roadmap.md). Identify the detail worth keeping and the controls needed for later revisions. Compare a small edit with a replacement in the phrase. Add a layer for a named missing function. Leave room effects adjustable when they serve placement. Print them when the effect itself becomes playable material. Tie new generation to a missing gesture or an explicit exploration brief.

For a mix decision, consult [production notes](../../docs/production-notes.md). Check the fader, timing and competing layers before adding processing. For corrective EQ, try cutting the competing source first. Compare the sum at matched level, then measure the peak after any makeup gain.

For audio-to-control work, use the [motion transfer tutorial](../../docs/motion-transfer.md). Run its built-in fixture to verify the pipeline or pass one authorized WAV. The dated batch replay requires the original recordings.

For [handoff tests](../../docs/hybrid-production.md#what-to-generate-and-what-to-finish-elsewhere), compare how much detail to request and how much of the output to keep. Use the same WAV across post-processing paths. Try one realistic revision and a control without the generated part. Separate demonstrated tools from suggested equivalents.

Before requesting a sound, identify its role and the neighboring part to protect. Use the [selection guide](../../docs/sample-selection.md) to compare a programmed voice, an existing sample, a new recording or an AudioGen take. Record which source survived a level-matched mute test and which checks remain pending.

1. Identify the goal and one observable success criterion. For existing WAV analysis use only the supplied recordings. For a new comparison choose a baseline, a single change, a repeat and a control when appropriate.
2. Choose the closest public example in [runs.json](../../data/2026-12-24/runs.json). Inspect the current interface. Keep unknown defaults unknown. Preserve the exact public-safe caption, seconds, sections and numeric inputs. For extensions resolve the parent privately. Confirm the returned audio scope before joining.
3. Keep raw files intact. Record sample rate, channels and byte hashes. Use [analysis commands](../../scripts/analysis/README.md) on matching formats. Listen to transient edges, tails, loops and joins. State which checks were performed. Record missing events, failed controls and errors.
4. Use the DAW for individual edits or Python for repeatable batches. Review candidate cuts. Record start frames, fades, levels and any conversion for each derivative. Compare against the original. Keep audition processing out of the measurement inputs.
5. When maintaining this repository, follow [AGENTS.md](../../AGENTS.md). Publish only authorized public-safe findings. Add a dated report and README row, then validate metrics, links and staged changes. Keep planned work separate.

Return the measured difference with units, a production recommendation, limitations and links to the report and inputs. Do not infer architecture, universal availability or repeatability from one session.

---
name: audiogen-research
description: Plan and record reproducible OpenAI Sound (AudioGen in ChatGPT Work) prompt tests, DAT continuation comparisons, one-shot edits and Python WAV analysis. Use for research or production QA when the user asks for a controlled comparison or reproducible audio workflow.
---

# AudioGen experiment workflow

Read the [repository index](../../README.md), [protocol](../../docs/experiment-protocol.md) and [prompt and editing guide](../../docs/prompt-and-dsp-workflow.md). This skill supplies a research procedure. Generation requires an available Sound interface.

For production work, start with the [playable kit roadmap](../../docs/production-roadmap.md). Audition existing material in context first. Tie any new generation or comparison to a specific missing part or editing decision.

Before requesting a sound, identify its role and the neighboring part to protect. Use the [selection guide](../../docs/sample-selection.md) to compare a programmed voice, an existing sample, a new recording or an AudioGen take. Record which source survived a level-matched mute test and which checks remain pending.

1. Identify the goal and one observable success criterion. For existing WAV analysis use only the supplied recordings. For a new comparison choose a baseline, a single change, a repeat and a control when appropriate.
2. Choose the closest public example in [runs.json](../../data/2026-12-24/runs.json). Inspect the current interface. Keep unknown defaults unknown. Preserve the exact public-safe caption, seconds, sections and numeric inputs. For extensions resolve the parent privately. Confirm the returned audio scope before joining.
3. Keep raw files intact. Record sample rate, channels and byte hashes. Use [analysis commands](../../scripts/analysis/README.md) on matching formats. Listen to transient edges, tails, loops and joins. State which checks were performed. Record missing events, failed controls and errors.
4. Use Python for separable edits. Review candidate cuts. Record start frames, fades, levels and any conversion for each derivative. Compare against the original. Keep audition processing out of the measurement inputs.
5. When maintaining this repository, follow [AGENTS.md](../../AGENTS.md). Publish only authorized public-safe findings. Add a dated report and README row, then validate metrics, links and staged changes. Keep planned work separate.

Return the measured difference with units, a production recommendation, limitations and links to the report and inputs. Do not infer architecture, universal availability or repeatability from one session.

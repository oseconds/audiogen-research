# From AudioGen to a playable kit and a finished cue

Proposed production roadmap · 2026-12-26 KST · No new generation or listening results in this plan.

Start with **a dry eight-pad instrument and a 16-bar arrangement at 100 BPM**. The first listening decision is whether the heavy accent and answering low voice stay distinct when played together. Keep the pattern fixed while choosing the sounds. Use the same kit in a faster break and a picture cue before investing in more automation.

## 1. Get a groove playing first

Start with the [sample selection guide](sample-selection.md). Decide which part needs a sample. For close calls, [compare the current hit, a short edit and a swap](hybrid-production.md#audition-in-ableton-live) over the same pattern. Keep a simple programmed voice and a muted-layer version as controls. Use the [selection sheet](sample-audition.csv) to record decisions.

Reuse the existing [slice catalogue](../data/2026-12-24/derived.csv) and [source map](../data/2026-12-24/edits.csv). These IDs identify private WAVs. Someone starting fresh can substitute their own dry hits or use the [original prompts](../data/2026-12-24/runs.json). The Korean labels below are creative roles for this arrangement. They do not prescribe a traditional transcription.

| MIDI | Musical job | Audition first | Decision in context |
|---|---|---|---|
| 36 | Deong, heavy accent | K-09 vs K-01 | Does the tail leave room for the answer? |
| 37 | Gung, low reply | P2-04 vs P3-03 | Can you follow the reply on small speakers and in mono? |
| 38 | Tta, clear rim | P1-03 | Can the accent cut through without turning up the whole kit? |
| 39 | Gi, soft pickup | D2-06 | Does the softer lead-in still pull into the next hit? |
| 40 | Short body | D2-01 | Does this still work with the main kick muted? |
| 41 | Dry high tick | D2-08 | Does it keep time without filling every gap? |
| 42 | Liquid answer | P2-05 | Does it change the phrase ending? |
| 43 | Grain or breath | P2-12 vs a short D3 cut | Can the space between phrases carry the transition? |

The [47-hit and kick study](../experiments/2026-12-24-initial-observations.md) and [attack slicing test](../experiments/2026-12-26-sample-as-instrument.md) suggest useful starting points. K-09 and K-01 both peak near 46 Hz in the bass band, but their last −20 dB frames occur 170 and 415 ms after the envelope peak. Compare that contrast before reaching for EQ. Preserve D2-06's slower attack during the first pass.

**First playable cut.** Use the [D1 machine loop](../experiments/2026-12-24-reference-sources.md) as a timing reference. Write a two-bar call and response with pads 36–39. Bounce it dry, swap only the low pair, and level-match the two versions. If the reply disappears, shorten the overlapping tail or move the accent before requesting new material.

**Arrange the winning take.** At 100 BPM in 4/4, 16 bars last 38.4 seconds before tails.

| Bars | Arrangement | Listening decision |
|---|---|---|
| 1–4 | Expose the four-voice groove | Can you tap the pulse and hear the answering phrase? |
| 5–8 | Add one upper layer and vary the answer | Mute the layer. Keep it only if it changes the feel. |
| 9–12 | Leave a hole for a D3 friction gesture and one wet return | Does the dry hit still read in front? |
| 13–16 | Shift from two to three subdivisions, then land on the opening accent | Check the return over two consecutive passes. |

**Private handoff.** Eight trimmed WAVs, a pad map with MIDI numbers and source IDs, two-bar and 16-bar MIDI clips, an editable Strudel pattern, a dry loop and a listening mix. Map the same numbers in Ableton Drum Rack. Call a native preset verified only after loading it in Live and checking sample links. Keep release tails on a separate render if the loop needs an exact boundary.

## 2. Reuse the kit in two different jobs

| Job | Build | Ship when |
|---|---|---|
| 160 BPM break edit | Slice D0 around transients. Use one eight-bar pass for the original pocket and one for a response with the new kit. Print drums, accents and FX from the same start. | The 24 s edit loops twice cleanly, the break still swings, and the added accents survive a mono check. |
| 15 s motion or installation cue | Pick three picture markers, or use provisional markers at 0, 6 and 12 s. Give D3 a background role. Use a D2 impact in front and a reversed wet return at one transition. | The dry hits align with the markers, the tail clears the cut, and the stereo and mono versions both leave the foreground legible. |

Reuse the [Hwimori atelier techniques](../experiments/2026-12-26-sample-as-instrument.md) for these jobs. Keep dry originals and effects returns separate. Try the same passage without the extra layer before making the arrangement denser.

## 3. Let production problems choose the research

| Problem heard | First action | Smallest useful comparison |
|---|---|---|
| Missing hit | Pull a clean hit from another take and place it on the grid | If the role is still empty, compare one isolated request against a timed batch. [S0–S6](../experiments/2026-12-26-percussion-sampling.md) missed at least one target each. |
| Bass disappears in mono | [Compare left, right and the average](prompt-and-dsp-workflow.md#mono-check-for-kicks-bass-and-low-pads) | Audition the chosen channel and the downmix at equal level in the same phrase. |
| Loop feels stiff | Restore the original timing of ghost notes | Compare the same pattern before and after quantization. |
| Variation loses the source character | Try a slice or a rate change | Compare one continuation and one fresh take. Inspect the [join](../experiments/2026-12-24-sine-latent-extension.md) before any crossfade. |
| No source has the required texture | Request one missing sound with a specific physical action | Change one prompt detail, then pick in context. Expand a parameter sweep only if it can change the production choice. |

Keep a short session log with the render, the decision, source IDs, generation calls and seconds, hands-on editing time, and parts retained in the arrangement. Record failures once. Automate a step when it recurs across jobs. Publish the reusable recipe, scripts and public-safe observations under the [protocol](experiment-protocol.md). Keep account-bound state and audio private by default.

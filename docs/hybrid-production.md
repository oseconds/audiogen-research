# Edit, layer, replace or resample? A hybrid audio production guide

2026-12-26 · A decision guide for producers and agents using Ableton Live, SuperCollider (SC), Python, sample libraries, recording and OpenAI Sound / AudioGen.

**Choose the part you would miss if you replaced the sound.** Protect that part. Find the simplest way to change the rest. If you cannot name anything worth keeping, audition a replacement early.

[Generation and handoff tests](#what-to-generate-and-what-to-finish-elsewhere) · [Decisions at a glance](#decisions-at-a-glance) · [Tool choice](#where-to-do-the-work) · [Live setup](#audition-in-ableton-live) · [Space](#three-ways-to-treat-space) · [Worked decisions](#worked-decisions) · [Reading notes](producer-reading-notes.md)

This is a proposed workflow derived from interviews, community discussions and our previous WAV studies. It makes no claim that one tool wins every comparison. Handoffs 01–03 have new renders. The worked decisions are production briefs.

## What to generate and what to finish elsewhere

The practical question is **how much of the gesture must be generated together for the next edit to work?** Ask for coupled details together, such as a scrape, catch and rebound. Separate controls you expect to revise independently. A useful prompt may describe a complete object even when the final sampler keeps only its first 35 ms.

[Handoff 01](../experiments/2026-12-26-generation-handoff.md) tested this with a pitched impact. A full render, a sampler-style rate change with a fade and an independent synth body each served different purposes. [Handoff 02](../experiments/2026-12-26-space-and-timbre.md) found useful changes in the first 80 ms of space prompts. It also tested two returns on one identical waveform. [Handoff 03](../experiments/2026-12-26-motion-transfer.md) transferred the motion of metal and rubber friction to a synth without mixing in the original waveform. Rows 04–06 are proposed comparisons. No Live, SC or plugin performance is implied.

| Job | Candidate stopping point for AudioGen | Finish and compare | Revision that reveals the boundary |
|---|---|---|---|
| **01 · Tuned impact, measured** | Material, force, contact and hollow ring | Direct vs playback rate + fade vs 12/35/85 ms into a separate pitched layer | Move 110 to 165 Hz. Check attack time and room for the next hit. |
| **02 · Space, measured** | Close action or action in a distinctive location | Same dry take through a wet return vs a generated room vs triggering an extracted tail | Double hit density, then keep the tail only on the last accent. Compare loss of identity and unwanted overlaps. |
| **03 · Motion, measured** | Friction with catches, speed changes and gaps | Extract level, brightness and edge to drive oscillators or noise resonators | Reverse or double the speed of the controls while keeping the carrier fixed. Check how finely the catches need to be sampled. |
| **04 · Groove, proposed** | A continuous interaction between accents, ghost notes and spill | Keep the performance vs extract timing and retrigger a kit vs program the same roles in Strudel | Move one accent and accelerate the phrase. Check which small interactions disappear. |
| **05 · Transitions, proposed** | A distinctive burst, inhalation or mechanical release | Direct timed swell vs reversed printed return vs a stretched texture under automation | Move the picture cut by six frames. Check the sync point and whether the preceding texture still makes sense. |
| **06 · Pitched texture, proposed** | An evolving color with a stable interior | Direct note vs loop + sampler vs use the recording as an exciter for a resonator | Play a wide interval and sustain it. Check beating, loop landmarks and transient smearing. |

For each job, first render a usable version, then request **one change**. Compare the full generation, an ordinary edit or device, a split version and the simplest version with the generated component muted. Hold the input WAV fixed when comparing processing. Log the exact section kept, editable controls, failed outputs, listening notes, extra calls and hands-on time if measured. Preserve the most useful intermediate. A faster first draft can be slower to revise.

See [production notes](production-notes.md) for listening tests, EQ placement, layer removal and conditions for undoing a change.

## Decisions at a glance

Ask what the listener must hear, which neighboring sound must stay clear, and what will still need to change tomorrow.

| What you hear in the phrase | Try first | Switch course when… |
|---|---|---|
| It works at playing level. Solo reveals a little grit. | Keep it. Check the exposed section too. | The grit repeatedly draws attention or limits later processing. |
| Right contact and weight, wrong length. | Move the end point and fade. Check the next note. | A shorter tail removes the characteristic bend. Try a different body or change the spacing. |
| Right body, no readable edge. | Add one short edge with the main body unchanged. | The combined hit flams or only seems better because it is louder. |
| Right sound in isolation, wrong in every busy bar. | Mute the competing part, shorten its release or move one accent. | The part still fails in a sparse bar. Audition another source. |
| The main gesture, articulation or baked space fights the brief. | Swap or re-record before building a repair chain. | An irreplaceable performance is at stake. Preserve the gesture and repair just the damaged section. |
| The strange effect is the hook. | Print a copy, cut the best phrase and play it back as a new instrument. | You still need to perform the effect continuously. Keep the patch live. |
| The task is discovering an unfamiliar sound. | Explore recording, synthesis, radical processing or generation freely. | A recognizable idea emerges. Save the gesture and return to the arrangement. |
| The part does nothing when removed. | Leave it muted through the transition. | The listener loses a cue, motion or sense of scale. Restore only that function. |

### Two kinds of time spent

**Writing or delivery.** A usable placeholder keeps the phrase moving. First compare the current part, one minimally edited version and one replacement in the same loop. If the next effect mainly repairs damage caused by the last effect, bypass the chain and try the replacement. If the sound defines the hook or dictates the player's timing, resolve it early.

**Exploration.** Elaborate processing can be the work. A single-source challenge can develop an instrument family or an unmistakable transition. Keep an unprocessed take, print promising states and leave with a few labeled assets. During arrangement, reopen the patch only for a specific musical change. See [Lusine, Henke and Beatrice](producer-reading-notes.md#when-deep-processing-earns-its-time).

## Where to do the work

| What must survive or remain adjustable? | Starting point | Handoff |
|---|---|---|
| A real place, performer, room or surface | Record it or license a documented source | Preserve a full take and room tone. Separate useful actions and tails. Generated material cannot document the event. |
| A common, already well-recorded action | Search the current kit, prior bounces or a library at working tempo | Audition a near match after one meaningful edit. Check provenance before delivery. |
| An unfamiliar physical gesture or imagined combination of materials | Try AudioGen if recording or manually modeling it costs more than auditioning a take | Ask for the gesture, perspective and isolation. Extract only the useful region. A full generated phrase is fine when the whole performance works. |
| An exact pitch trajectory, note-dependent damping or sensor response | Use a familiar synth, SC or Max | Feed it a recorded burst if the excitation is too generic. Keep parameters live if the performance depends on them. |
| A familiar effect with useful controls | Use an existing device or plugin, including a good preset | Tune the envelope, filter, mix and output in context. Code a custom process only when the required behavior is missing or reuse warrants it. |
| One awkward splice or syllable | Edit the waveform in the DAW | Save the edited clip. Automate in Python once repeated work has a stable rule. |
| Many candidates or repeated export checks | Use Python to locate onsets, flag tails, measure mono changes and produce comparable cuts | Audition outliers and overrides. A detector cannot choose the groove. |
| Exact events, accents, repeats and scene changes | Strudel, MIDI or the host timeline | Preserve expressive timing where it carries the groove. Keep free-time source audio if it already works. |
| Shared depth or a room that will change with the scene | Send to a return or process on a separate bus | Keep foreground and wet return independently printable. Use custom spatial routing for a real speaker layout. |

A recording can be faster than synthesis for contact detail. A stock envelope can be faster than finding a shorter recording. An existing library can be faster than writing a prompt. Include browsing, rejected generations, debugging, editing, revision and recall in the comparison.

## Audition in Ableton Live

A proposed rack for the same two bars, using Live's [chain selector](https://www.ableton.com/en/live-manual/12/instrument-drum-and-effect-racks/) and [Simpler controls](https://www.ableton.com/en/live-manual/12/live-instrument-reference/).

1. Loop one exposed phrase and its busiest answer. Use the real bass and tempo. If the groove is the source itself, keep an unwarped reference.
2. Put an Instrument Rack on the test MIDI track. Use three Simpler chains named **Current**, **Edit** and **Swap**. Assign non-overlapping chain zones at 0, 1 and 2. Map a macro to that range. Keep pitch, trigger mode, Warp state and downstream bus comparable. Change the selector **before** the next hit and allow old tails to clear.
3. Adjust per-chain gain at working velocity. Do one pass in the mix and one solo inspection. Check the whole groove at comparable perceived loudness. Equal sample peaks alone do not accomplish that.
4. In Edit, fix only the suspected problem. For a layer test, use a second active voice inside that candidate or a separate track. Mute the new layer and compensate for loudness. If necessary, adjust timing and polarity, then listen again after filtering.
5. Make the choice from the musical context. A muted alternative and a level-matched alternative answer different questions. Save the selected clip and the editable parent when recall matters. Use the [audition sheet](sample-audition.csv) only for decisions worth revisiting.

A rack pays off if you revisit this task. For two isolated edits, duplicate the clip and alternate the lanes. Avoid a large template if dragging a new sound onto a copy is quicker.

## Three ways to treat space

**Try a wet prompt even if the final part is short.** In [our wooden block test](../experiments/2026-12-26-space-and-timbre.md), the generated shimmer was useful as a short pitched attack. Audition the first 80 ms alongside the dry candidate at comparable RMS. Keep the whole gesture if it works. For a new release, fade the early slice and trigger a separate tail. That cut still contains early room information. For an unchanged attack, apply a delayed wet return to the chosen waveform.

**Space as placement.** A kick must stay close while the kit shares a room. Start dry enough to control the distance, route selected tracks to a common wet return and set the balance while listening to the phrase. Check whether a shorter return, darker decay or less send on dense hits opens up the next accent. Keep the spatial scene editable.

**Space as identity.** A door closing down a concrete stairwell may owe its identity to the reflections. Compare the intact recording with a gated copy. If the room wins, keep it. If it masks only the next hit, extract the useful tail and trigger it at phrase ends. If the embedded space contradicts the scene and overlaps the attack, try a closer take before any heavy restoration.

**Space as playable material.** Send one impact into a fully wet return. Record that return alone, then reverse, pitch or gate the print. Move the resulting swell to the cue. In Live, route a new audio track from the return's Post FX tap for the processed signal before its mixer, or Post Mixer if the return's fader and pan matter. Monitor through a single path and leave the recording track's sends down. Live's Resampling input captures Main, so isolate the intended path first if using it. Keep the dry original separate. [Routing](https://www.ableton.com/en/manual/routing-and-i-o/) · [Returns](https://www.ableton.com/en/live-manual/12/mixing/)

## Worked decisions

### A. Deong and gung, 100 BPM

The accent needs contact and the answer needs low-end space. In our [edited samples](../data/2026-12-24/derived.csv), K-01 and K-09 have similar bass peaks but their last frames above −20 dB occur 415 and 170 ms after their respective envelope peaks. Two sixteenths last 300 ms at 100 BPM. Audition K-01, K-01 with an earlier release and K-09 under the same answer. The statistic only suggests where to listen. It does not measure masking.

If shortening K-01 kills its pitch fall, keep the edge and swap the body. If the short version still hides the answer, mute the bass sustain and test the arrangement. If the problem occurs only on strong accents, try selective ducking before replacing every hit. A fourth option is the original hit with no added edge. Use the [mono and layer checks](sample-selection.md#make-a-selection-in-one-phrase).

### B. Break at 160 BPM

Protect the hand timing, ride spill or ghost notes that made the break attractive. Compare the intact phrase, its upper movement over your own kick and just the selected accents. If the double kicks collapse at final speed, look for a different performance before rebuilding every ghost. If one misplaced hit is the only flaw, slip that hit on a copy. When the timing is the useful part, keep the timing and replace the instrument.

### C. A voice, chord or tonal chop

First audition the phrase against the harmonic turn. An attractive vowel or attack may survive a local pitch edit. A phrase with incompatible contour, stress and room tone can be quicker to replace. If you only need the timbre, loop a stable interior region and replay the contour from MIDI. Check the consonant or onset separately and audition the extreme notes in the intended range.

### D. Tactile interactive installation

A contact sensor must feel immediate and respond to pressure. Start with a short controllable voice. Compare a noise excitation and a selected friction fragment into the same resonator. Keep the fragment if it makes pressure changes easier to hear. Keep trigger time, damping and speaker routing adjustable. If the goal is to present the actual installed material, record it. If it is a fictional surface, a generated scrape is a candidate. Test rapid retriggers, overlapping tails and repeated exposure.

## When to call AudioGen

Ask for the smallest missing piece, unless the relationship between gestures is what you need. For a missing rim edge ask for isolated contacts. For a convincing stick rebound ask for the contact and rebound together. For groove ask for a continuous performance with room for the intended bass part. For a distant machine whose room is the hook, explicitly request the environment.

Our [percussion sweep](../experiments/2026-12-26-percussion-sampling.md) left one or more timed slots unmatched on every run. The [tone trials](../experiments/2026-12-24-sine-latent-extension.md) missed a numerical pitch target and exposed a join dip. Use a sequencer for must-hit events and inspect continuation seams. These tests have a narrow scope. They do not settle how other sources will behave.

**Stop once the phrase works.** If two approaches survive the same listening test, choose the one easier to revise or perform. Record one reason for the choice and one condition that would make you reopen it.

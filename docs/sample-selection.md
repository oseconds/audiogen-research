# Sample selection for electronic music, breaks and interactive sound

Field guide · 2026-12-26 · Literature review and proposed production decisions. The artists below describe their own workflows. They did not evaluate AudioGen. The recommendations for OpenAI Sound are our synthesis, informed by the linked session measurements.

**Before browsing, finish this sentence.** “At ___ in the phrase, I need the listener to hear ___, while ___ stays clear.” If there is no missing part, try a mute first. If the brief is exploratory, save a small set of interesting gestures and defer selection until there is a musical context.

Already have a promising source? [Compare edits, layers and replacements in the phrase](hybrid-production.md) or [read the producer and community examples](producer-reading-notes.md).

## What a sample buys

A recorded gesture can preserve the relationship between force, contact, resonance, noise, room and timing in a single event. Reconstructing those interactions parameter by parameter can take longer than finding one good recording. A generated WAV can suggest a similar relationship. It cannot document which player, object or space caused an event.

| Need | First choice | Reason to switch |
|---|---|---|
| An actual performer, a particular hall, a site-specific machine or an identifiable tradition | Record it or obtain a documented recording | If only a fictional impression is needed, audition generated material. Keep its provenance explicit. |
| Repeatable articulations across dynamics, surfaces, notes or microphone positions | A recorded session or a suitable multisample library | Check the available articulations first. Generated variants need curation for consistent identity. |
| Exact pitch sweep, controllable damping, stable low end, tempo lock or response to a sensor | SuperCollider (SC) or another controllable instrument, scheduled by Strudel or the host | Feed a sample into the instrument when the excitation needs detail. |
| A particular dry impact already on disk | Search by action and role, then test in the phrase | Generate a missing articulation only after a short search. |
| Unfamiliar combinations of surfaces, gestures, creaks, granular changes or imagined mechanics | Audition AudioGen as a source of candidate recordings | If the same object must respond predictably to repeated gestures, move the rendering logic to a sampler or model. |
| Precise boundaries, fades, time maps, candidate ranking, rendered variations and QA | Python or a DAW for edits and measurements | Keep the raw signal. Choose by ear in the mix after editing. |

SC and Python can both synthesize, process and play recordings. The dividing line is the cost of authoring versus the cost of steering, editing and verifying a candidate. For example, [Klank](https://doc.sccode.org/Classes/Klank.html) exposes resonant modes and decay times. [GrainBuf](https://doc.sccode.org/Classes/GrainBuf.html) gives the player control over grain triggering, rate and position. A short scrape can supply the irregular excitation for either approach. Exact replication of an unobserved historical performance is beyond what a plausible synthetic replacement can establish.

## What working producers listen for

| Practitioner and source | Reported decision | Application here |
|---|---|---|
| [Paul Maurer, Uppercussion](https://www.ableton.com/en/blog/interview-uppercussions-paul-maurer-creator-bomblastic-and-digicussion/) | Combines a rim transient, conga resonance and garage door ambience with a synthesized component. Tunes and crossfades components. | Search separately for the point of contact, ringing body and location. A mediocre complete drum may have the winning first few milliseconds. |
| [ASHRR](https://blog.native-instruments.com/ashrr/) | Reinforces a played kick selectively. Velocity changes can call up a softer attack or more room. | Preserve the performance's accents. Compare reinforcement only on strong hits against reinforcement on every hit. |
| [Paradox](https://www.ableton.com/fr/blog/paradox-breakbeat-mastery/) | Considers ride spill useful when repitching. Closely spaced double kicks can lose their swing at high tempo. | Audition the break at final speed and pitch. Check the space between kicks before spending time slicing. |
| [Minor Science](https://www.ableton.com/en/blog/minor-science-language-sampling/) | Saves long sampler passes for later use and changes which sounds double the kick between sections. | Keep one anchor through A/B sections. Change the accent layer to signal a change of scale. |
| [Bonobo](https://www.ableton.com/en/blog/bonobo-path-to-migration/) | Looks for atmosphere and repitches acoustic material beyond ordinary playing ranges. Sometimes removes the original organizing layer. | Judge a candidate at playback rate, including half speed. Mute the guide loop before committing the arrangement. |
| [Katie Gately](https://www.ableton.com/en/blog/katie-gately-sampling-her-world/) | Transforms everyday recordings into playable racks and uses animal calls as pitched layers. | Sort by gesture and tonal stability as well as object name. Test several notes before mapping the whole keyboard. |
| [Rhyw](https://www.musicradar.com/news/rhyw-interview) | Combines an engine recording with synth and processed versions of the recording. | Preserve the recognizable acceleration contour while a controlled voice supports pitch or weight. |
| [Pythius](https://www.native-instruments.com/blogs/blog/pythius) | Gives one synth responsibility for sub energy and makes space around the drums in the other layers. | Start with one low-frequency anchor. Add competing low end only if it helps the phrase. |
| [Ainonow](https://blog.native-instruments.com/ainonow/) | Designs transient-rich percussion through operator routing, ratios and envelopes in FM synthesis. | Use a programmed click as the control. A complex sound alone is no reason to generate a sample. |
| [A.Fruit](https://www.ableton.com/fr/blog/challenge-accepted-how-fruit-combines-sound-design-games-bass-forward-production/) | Uses Foley constraints for practice and accounts for continuous looping in games. | Test the action under rapid retriggering and listen for landmarks that become tiring in an installation. |

## Layer cards

Use these as audition questions. A frequency range or duration from one take is a starting point for that role only.

| Role | Keep when | Failure to listen for | First edit or alternative |
|---|---|---|---|
| Timing edge / beater | The intended beat reads at low volume under the other drums | Flams, pre-noise, a hard click on every ghost note | Align perceived contact, shorten the tail, reduce velocity on quiet hits. Try shaped noise first. |
| Weight / sub | The tail supports the next note without swallowing it | Alternating hollow and huge hits, bass disappearing in mono | Compare the pair in mono, adjust timing, polarity and release, then reserve the sub for one voice. |
| Resonant body | The material and low-voice reply remain distinguishable on small speakers | A pitched ring fights the bass or one note dominates | Retune or damp the body independently. Keep the original attack if it changes too much. |
| Surface / dirt | A scrape, skin noise or crack makes the impact identifiable | Harshness, permanent hiss, same scratch repeated | Gate from the main hit, vary the start or keep the texture only on accents. |
| Soft pickup / grace note | The lead-in pulls toward the next accent | A clipped swell becomes another loud beat | Keep a pre-roll handle and adjust the trigger. Do not align every waveform maximum. |
| Groove / break | Ghosts, cymbal spill and hand timing still work together at destination tempo | Baked kicks fight the new downbeat or adjacent hits merge | Keep a phrase intact, extract the top or change the source before hard quantizing. |
| Repeated playable voice | Soft to loud changes feel related, repeated notes vary naturally | Randomly switching objects or a mechanical roll | Group by articulation first. Map dynamics by velocity and alternate similar takes within one dynamic level. |
| Pitched sustain / microloop | Stable tone persists under transposition and loop motion | Chirps at the boundary, whistles, misleading spectral peaks | Move the loop start at fixed period. Filter, crossfade, or use only the upper texture. |
| Grain cloud / pad | Several windows have different densities but a compatible timbre | A transient becomes a metronome or noise masks the lead | Separate noisy and quiet zones. Control scan rate and density outside the generator. |
| Room / distance | The lead stays readable while the background moves back | Competing early reflections, phasey mono, tails at every cut | Keep a dry anchor. Audition a wet-only return against the same passage without it. |
| Transition / motion | Energy leads to the intended visual or musical marker | The swell peaks early or covers the landing | Mark the impact first, back-time the rise and print a separate tail. |
| Interactive cue | The listener can distinguish actions under quick repetition | Feedback feels late or repeated tails stack | Trigger contact immediately, vary secondary detail and cap simultaneous tails. |

Additional craft references: [Bruce Aisher on complementary kicks](https://www.attackmagazine.com/technique/tutorials/layering-kick-drum-samples/), [Sonarworks on alignment and rechecking phase after EQ](https://www.sonarworks.com/blog/learn/killer-drum-tracks-with-layered-samples), [Spitfire on round robins](https://support.spitfireaudio.com/en/articles/11816087-what-is-a-round-robin), [Drum Booth recording variations](https://www.ableton.com/en/packs/drum-booth/), [Ableton on impacts for picture](https://www.ableton.com/en/blog/learn-how-to-make-high-impact-sounds-for-movies-and-trailers/).

## Make a selection in one phrase

1. **Set the context.** Use the intended tempo, bass line and busiest two bars. Identify the adjacent sound to protect. Also keep a sparse passage to expose tails.
2. **Keep an inexpensive control.** Start with the current sound or a simple SC voice. Choose two alternatives that differ in one useful way. Preserve an option with the proposed layer muted.
3. **Audition at working pitch.** Match perceived level of the whole comparison. Use solo to diagnose the contact, bleed and tail. Decide with the neighboring parts playing. Hide filenames for close calls.
4. **Check two kinds of cancellation.** Fold each stereo sample down, then check the combined layers. Two individually mono-safe tracks can still cancel each other. Adjust timing or polarity by ear and recheck after filtering. Our [−4 dB band check](prompt-and-dsp-workflow.md#mono-check-for-kicks-bass-and-low-pads) applies to the stereo fold of bass-bearing material only. It cannot score the musical value of a layer.
5. **Stress the edit.** Play soft, hard, repeated and overlapping triggers. Check a small speaker, mono, and a system that reproduces the intended low register. Mark any unavailable listening check as pending.
6. **Decide.** If muting removes no useful cue, drop the layer. If the role is right but the cut is wrong, edit it. If the needed gesture is absent, record, search or generate it. Retain the alternative only when it serves a different section.

## Three production briefs for the current collection

These are proposals. The previous measurements support candidate selection, not musical approval.

**A. Hwimori low conversation, 100 BPM.** Keep a controlled low envelope. Try K-09 before K-01 when the answer arrives soon. Their measured last −20 dB frames occur 170 and 415 ms after the peak. A sixteenth here lasts 150 ms. Check the actual overlap rather than inferring it from either figure. Hold the bass constant and compare a programmed edge, a dry D2-08 fragment and no added edge. Use D2-06 as a pickup with its slower rise intact. Keep the one that makes the answer easier to follow. See the [pad map](production-roadmap.md).

**B. Break at 160 BPM.** D0 has a 1.5 s onset period. Compare the natural break, the same break with selected low hits reinforced, and a version using only its upper movement over the same low pattern. Listen for snare drag, hat continuity and whether the two kicks still read. If only the upper movement survives, file it under groove rather than kit. See [source observations](../experiments/2026-12-24-reference-sources.md).

**C. Installation contact and decay.** Let a sensor control onset, strength and release. Compare short noise against a D3 friction excerpt exciting the same resonant body. Keep the recording if touch feels more legible under repeated gestures. Use a real contact recording if identifying the installed object matters. For a sustained layer compare the [6.1 and 9.0 second regions](../experiments/2026-12-26-sample-as-instrument.md) after appropriate filtering. Do not select a bass voice solely by the strongest FFT bin.

## Request the missing ingredient

Examples below are untested. Ask for a longer clean handle than the intended cut. Keep timing, pitch and velocity mapping editable in the host.

- **Surface for a programmed low hit.** “Four separated soft wooden mallet contacts on a coarse stretched membrane. Same object and distance, very close dry perspective. Short papery contact, little sustained low resonance. Leave silence around each strike.”
- **Continuous excitation.** “Close contact microphone on one rough metal spring under a slow uneven bow. Move from fine friction to occasional sticking and release. No beat or room tail. Keep the surface audible between gestures.”
- **Break top.** “One drummer at 160 BPM playing soft ghost snare strokes against a lightly splashing ride. Preserve the small shifts of hand pressure. Dry close perspective, leave the bass drum silent.”

Count usable parts retained after a level-matched mute test, time to the first useful take, editing time and failed requests. In [the cue sweep](../experiments/2026-12-26-percussion-sampling.md), no take covered all three intended slots. In [the sine study](../experiments/2026-12-24-sine-latent-extension.md), the requested absolute pitch and uninterrupted continuation both failed. These cases justify keeping a fallback. They do not rank the generator against synthesis across all tasks.

For the next session copy [the selection sheet](sample-audition.csv) outside the checkout. Replace proposed rows with actual decisions. Store source rights and recording provenance privately where needed.

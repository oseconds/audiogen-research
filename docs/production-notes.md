# Production notes for AudioGen, samplers and synths

Use these notes during a session. Pick the symptom, make one change, compare it in the same phrase, then decide whether to keep it. The measurements belong to the linked cases. Suggested listening tests are starting points.

| What is happening? | First move | Evidence |
|---|---|---|
| A sound is buried in the mix | [Cut the competing part first](#cut-the-competing-part-first) | [Two-layer EQ comparison](../experiments/2026-12-26-eq-placement.md) |
| A boost makes a layer sound hollow | [Check the two paths](#when-a-boost-makes-a-layer-sound-hollow) | [Bell phase test](../experiments/2026-12-26-eq-phase.md) |
| The groove gets smaller as the kit grows | [Remove a layer for one pass](#remove-a-layer-for-one-pass) | [Hwimori v11](https://github.com/oseconds/hwimori-strudel/blob/d2d2d039699740f1a399f0c0850dc46355e01051/JOURNAL.md#L153) |
| A low hit starts to feel late | [Keep the contact at its original speed](#keep-the-contact-at-its-original-speed) | [Pitch and attack timing](../experiments/2026-12-26-generation-handoff.md) |
| Repeated hits wash out the accents | [Give one hit the long room](#give-one-hit-the-long-room) | [Dense retriggers](../experiments/2026-12-26-space-and-timbre.md) |
| A synth follows the rhythm but loses its tone | [Mute one control at a time](#mute-one-control-at-a-time) | [Motion transfer](../experiments/2026-12-26-motion-transfer.md) |
| The room looks narrow but sounds hollow | [Bypass the delay before the room](monitoring.md#try-the-short-room-technique-in-a-session) | [Identical mono outputs](../experiments/2026-12-26-monitoring.md) |
| The sub disappears in mono | [Compare channels before EQ](#compare-channels-before-eq) | [P3 mono checks](prompt-and-dsp-workflow.md#mono-check-for-kicks-bass-and-low-pads) |

For a review that other agents can check, use [the listening and measurement guide](listening-and-measurement.md).

## When a model misses a detail

Keep the original audio and mark the disputed moment. For high ticks, audition a half-speed copy from the lossless source. For a rapid pair, compare quarter speed against the original. Ask for the count before disclosing the edit. Check the original waveform if the two reports disagree. Discard the listening copy when judging pitch, brightness or stereo width. In the [Astra Work study](../experiments/2026-12-26-astra.md) these changes helped on isolated pulses. A band-pass alone gave no gain on a mixed bass task.

## Cut the competing part first

**Default for balance fixes.** When an accent disappears, leave the accent alone for one pass. Mute the suspected neighbor. If the accent returns, find the smallest change on that neighbor that keeps the accent audible. This preserves the chosen foreground sound and makes each EQ decision answer a specific mix problem.

1. **Check the whole part.** If it is too loud throughout, move its fader. If a release crosses just one accent, shorten that tail or automate that moment. If a double adds no audible role, leave it out.
2. **Find the overlap.** Loop the collision and a passage where the neighbor is exposed. Start with a modest cut on that neighbor. Bypass at comparable listening level. Ask whether you can follow the accent and still recognize the neighbor. Check in mono too.
3. **Choose where to compensate.** For a listening comparison, trim the monitor path after the chain. If a compressor or saturator is involved, also inspect its input. Gain restored before that device can change its behavior. Keep track of the peak at the actual output.
4. **Stop or switch.** If the cut hollows out a sound you like, undo it. A local boost on the featured instrument may preserve the rest of the arrangement better. If the same color change is wanted across the whole mix, a bus EQ may be the right scope. If a harmonic is missing, try a different source, oscillator or saturation stage.

**Why start here?** Repeated boosts on the master also lift competing material. The louder pass can be persuasive even when little changed between the parts. Keeping the featured instrument fixed makes it easier to hear which part is in its way. Avoid automatic makeup on every channel. Compare the sum, then set the final gain once the balance works.

**What a cut cannot promise.** A negative EQ value alone guarantees neither lower peak after makeup nor phase transparency. In [our test](../experiments/2026-12-26-eq-placement.md), cutting the bass voice improved the ring-to-bass ratio by 5.30 dB in the target band. Boosting the ring improved it by 5.92 dB. After mix RMS matching, both had almost identical peak levels. Their low ends still differed. Choose the sound you want to protect.

### Where this practice came from

The [Hwimori v9.3 journal](https://github.com/oseconds/hwimori-strudel/blob/d2d2d039699740f1a399f0c0850dc46355e01051/JOURNAL.md#L132-L133) describes removing stacked low boosts, filtering chords and returns and revising sidechain movement. Several things changed together. The journal's reported punch improvement cannot be attributed to the EQ sign alone.

The [v10 SuperCollider master](https://github.com/oseconds/hwimori-strudel/blob/d2d2d039699740f1a399f0c0850dc46355e01051/tracks/v10-blind-hwimori/sc/v10_blind_synths.scd#L396-L413) applies cuts at 280 Hz, 580 Hz, 2.6 kHz and a high shelf at 9.5 kHz on the upper branch, then recombines, applies gain and limits. The values suit that project. Inspect the crossover and limiter separately. The [later journal](https://github.com/oseconds/hwimori-strudel/blob/d2d2d039699740f1a399f0c0850dc46355e01051/JOURNAL.md#L190) records a crossover cancellation problem in another study.

Further reading — [iZotope on corrective and creative EQ](https://izotope.com/community/blog/eq-tips-when-to-boost-when-to-cut) and [FabFilter on gain compensation and metering](https://www.fabfilter.com/help/pro-q/using/output).

## When a boost makes a layer sound hollow

Solo the affected branch, then restore the dry copy, parallel bus or related mic. If the weight disappears only together, check sample offsets, polarity, plugin delay compensation and filters on each path. Compare the same EQ after recombination at matched listening level. Keep that placement if it solves the problem and both signals need the same color. If the solo sound is already harsh, check resonance and downstream drive too.

Our [phase test](../experiments/2026-12-26-eq-phase.md) found two different behaviors at fixed settings. The reciprocal bell mirrored the phase angles. The SC MidEQ model spread the boost over more frequencies. A delay on one branch could make either sign cancel more. Check the actual routing before treating subtractive EQ as a phase remedy.

**For a split bus, bypass both branches’ processing first.** Check the recombined signal against the unsplit input. The [Hwimori v9.2 reconstruction](../experiments/2026-12-26-hwimori-crossover.md) showed a notch before any low boost was added. The boost deepened it. Monitor limiter gain reduction separately from the number of samples close to its ceiling.

## Remove a layer for one pass

If more detail makes the pulse hard to follow, record the loop once with every layer and once without the constant subdivision. Match playback level. Listen through the next transition. If the main accents become easier to follow but the transition loses momentum, bring the subdivision back only at the transition. Hwimori's [v11 layer study](https://github.com/oseconds/hwimori-strudel/blob/d2d2d039699740f1a399f0c0850dc46355e01051/JOURNAL.md#L153) is a project example. The retrieval of one accent is our suggested edit.

## Keep the contact at its original speed

If lowering a sample by playback rate makes the beat feel late, compare the rate-shifted sound with an original-speed attack over a tuned body. In [B1](../experiments/2026-12-26-generation-handoff.md), peak time moved from 13 to 48 ms with rate tuning. A 35 ms contact layer over a 110 Hz body peaked at 16 ms. Keep the slower hit if the drag is the point. A peak is only a clue to perceived timing.

## Give one hit the long room

For a rapid fill, mute the hall and check whether the dry sequence has enough contrast. Keep a short return for cohesion if needed. Send the last accent to the long room. For a baked recording, crossfade between an early slice and its remainder. In [H1](../experiments/2026-12-26-space-and-timbre.md), the median level in the gaps rose almost 5 dB as the spacing halved. Keep more tails if a continuous wash carries the phrase. See also [Hwimori v12's depth and parallel buses](https://github.com/oseconds/hwimori-strudel/blob/d2d2d039699740f1a399f0c0850dc46355e01051/tracks/v12-depth-and-parallel/README.md).

## Mute one control at a time

If a gesture-driven synth loses a vowel-like sweep, freeze the fast edge control before reaching for treble EQ. In the [motion study](motion-transfer.md), edge and color drove the same modulation depth. Restoring edge made the attacks clearer but reduced measured brightness tracking. Move edge to a separate transient voice if both details matter.

## Compare channels before EQ

If the low end collapses on fold-down, listen to L, R and the channel average at matched levels. In [P3-22](prompt-and-dsp-workflow.md#mono-check-for-kicks-bass-and-low-pads) the 64.05 Hz bin lost 12.02 dB while the whole 20–120 Hz band lost 6.24 dB. A clean single channel can anchor a mono kick. Keep the stereo original for other roles. A master boost also raises surviving bass elsewhere.

## Reuse this production sequence

Keep the source, the playable edit, the effect return and a listening print separate when they need different revisions. Put them under the same short ID. Start with a phrase, change one part and audition a second section where the decision could fail. Try one revision such as doubling the density or changing the root. Save the useful intermediate and a sentence about what would make you undo the change.

For a new note, record the symptom, the element to protect, the first move, the audible check, a reason to reverse it and a link to the evidence. Label a project preference, a measured result and an untested suggestion separately. Add a [dated experiment](experiment-protocol.md) when the note includes a new measurement.

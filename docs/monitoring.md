# Monitoring a mix with human ears, model audio input and meters

A useful listening note names the listener, the signal they received and the decision at stake. For example, “The scrape still interrupts the kick on my headphones” and “the stereo return loses 0.26 dB when folded” can both be true. They answer different questions.

[Thirty-second test and hidden-order input checks](../experiments/2026-12-26-monitoring.md) · [Review template](listening-and-measurement.md#report-template) · [Producer techniques](production-notes.md)

## One loop, three passes

1. **Hide the display.** Include the bar before the change and the next downbeat. Hide the playhead, EQ curve, preset name and spectrum. Ask which part drew attention, whether the pickup seems early and whether the next hit still lands. Write one time and one symptom. For a model, withhold the prompt, processing labels, expected results and other reviewers' opinions when possible. Include a repeat under a new label. Report disagreement.
2. **Look for a cause.** Solo the suspect return, then bring back the foreground. Check the actual stereo file at the same instant. Examine the attack and tail separately. Measure the spread by band, fold the pair, and compare against a control without the suspect process. Change one thing. If you cannot name a problem or a delivery requirement, leave the curve alone.
3. **Hide the display again.** Switch A/B order. Compare at similar perceived level for tone, then restore real fader levels for the mix. Switch from stereo to a fixed-gain mono fold. Use one physical speaker if available, then headphones and familiar monitors. If a change only helps in solo, reconsider it. If the test is whether two versions can be distinguished, use repeated randomized trials with a hidden reference before asking for preference.

[Paul White](https://www.soundonsound.com/people/sight-sound) describes looking away during mix checks. [Mixing on headphones](https://www.soundonsound.com/techniques/mixing-on-headphones-pro-perspective) recommends learning the analyzer against multiple references. [Hugh Robjohns](https://www.soundonsound.com/sound-advice/q-what-difference-between-mono-one-speaker-and-mono-two) discusses single-speaker monitoring. These are practical checks. Formal small-impairment assessment has more stringent [listening conditions and controls](https://www.itu.int/rec/R-REC-BS.1116).

## Which reviewer can answer?

| Decision | Human monitoring | Model with actual audio | Signal measurement |
|---|---|---|---|
| Keep this AudioGen take? | Does the material feel convincing and sit in the phrase? | Describe the gesture before reading the prompt. Flag repeats and competing events to audition. | Verify event times, tail overlap and unwanted channels. |
| Is the lead forward enough? | Listen quietly in context. Check intelligibility when the room comes in. | Compare what stands out in shuffled versions. A mono copy can still convey attack softness and masking. | Compare the overlapping window, level and envelope of lead and bed. Check the return alone. |
| Does the image wrap around the listener? | Check center stability, extent, depth and movement separately on monitors and headphones. | If channel transport is unknown, defer localization. Separate L/R and M/S copies can identify content in each. | Examine channel gains, lag, correlation by band and side energy over time. |
| Does the kick translate? | Compare familiar playback, quiet playback, a small speaker and a system that reproduces the sub. | Report whether a rhythmic cue remains in that copy. Body vibration, room pressure and monitor SPL are unavailable. | Check the fundamental, harmonics, sub headroom and fold at each hit. A missing fundamental can leave a recognizable rhythm. |
| Is there a faint hiss, tiring top or ringing tail? | Check the actual delivery codec at a familiar level and revisit after a break. | Mark suspected spots. Silence in a proxy leaves the source unresolved. | Verify bandwidth, time-local peaks, noise floor, decay and encode differences on the right file. |

A person hears the loudspeaker and room or the headphone and ear coupling. Speaker crosstalk, reflections, head movement and ear shape affect perception. L/R in a file need not match the pressures at the two ears. If a bass dip moves when the listener moves, inspect [room cancellations](https://support.genelec.com/hc/en-us/articles/360013434539-I-am-not-getting-enough-bass-do-I-have-a-backwall-cancellation) before boosting the master.

The familiar [20 Hz to 20 kHz](https://www.ncbi.nlm.nih.gov/books/NBK10924/) human range is approximate. Sensitivity changes with frequency, level and listener. [Equal-loudness contours](https://www.iso.org/standard/83117.html) help explain why a balance can change at lower playback levels. The [outer ear](https://www.ncbi.nlm.nih.gov/books/NBK10908/) shapes spatial cues. Adjusting 3.4 kHz can expose a hit or make it sharper. Assigning a fixed front or overhead coordinate to an EQ frequency overstates the result.

Model audio input has no established human hearing curve here. The file, any review conversion, transport, internal representation and task can all limit a response. A 24 kHz review copy has a 12 kHz Nyquist frequency. A 48 kHz header alone cannot certify access to 16 kHz or stereo. Do not infer the internal token rate from either. Test the path with hidden labels and silent controls. [Research on text priors in other audio models](https://arxiv.org/abs/2604.24401) motivates hiding descriptions. It supplies no score for this session.

## Common display traps

| Tempting reading | What to check instead |
|---|---|
| “Correlation +1 means centered.” | A quieter positive copy gives +1 even with a strong level imbalance. Check L/R levels and swap channels. |
| “A wide vectorscope means a wide lead.” | The [scope](https://help.izotope.com/docs/izotope-insight-help.pdf#page=27) plots channel relationships. A quiet wide tail and a centered attack can belong to one sound. Gate the first 30 ms, then the tail. A scope has no calibrated distance axis. |
| “The correlation and fold meters both agree.” | With zero-mean equal-power channels, fold power relative to mean channel power equals (1 + correlation)/2. These are related observations. A loud mono kick can hide a disappearing stereo pad. Check the pad and its fundamental separately. |
| “A smaller mono drop means the original tone came back.” | Turning down Side leaves Mid unchanged and lowers the stereo reference. Null the two folds at fixed gain. Compare the offset return against the same room fed without delay. |
| “The line is flat, so the tonal balance is neutral.” | FFT size, slope compensation, averaging, octave smoothing and peak hold change the view. Use identical display settings and comparable sections of level-matched references. Avoid matching a whole track to one isolated stem. |
| “The grid or waveform looks wrong.” | Listen across the edit before quantizing. The first sample, largest peak and perceived accent may fall at different times. Check clicks and boundary steps independently. |

## Try the short-room technique in a session

Keep a dry foreground. Route the background through a fully wet short, dark room with the parallel dry path muted. Print **A** with no offset and **B** with one copy delayed by 18 ms before the same room. Print **C** with only B's output Side reduced. Keep the input level and downstream dynamics fixed for the null test. Match return levels separately for preference. Try one muted pass as well.

- If A already makes space and keeps the body, skip the extra delay. If B's hollow rhythm helps the texture, keep it. For a stable mono body, try a separate dry anchor or decorrelate only the Side return after the room.
- Compare B and C in mono at fixed gain. Linear M/S narrowing preserves Mid. A difference suggests a gain change, modulation, nonlinear processing or a routing mismatch. Freeze a moving return before testing.
- To expose the lead, compare a small bed cut against a lead boost within the same phrase. Keep a bypass and check the bed between hits. Try automation when a permanent cut leaves a hole.

[Distance cues](https://pmc.ncbi.nlm.nih.gov/articles/PMC4744263/) include level, direct-to-reverberant energy and spectrum. A wet-only setting removes the dry branch on that route. A direct/reverberant energy ratio of zero in linear units tends to minus infinity in dB. Zero dB means equal energies. A room-size knob, a stereo width or a wet percentage cannot establish a physical listening distance.

**Check the implementation.** A side injection L = x + s, R = x − s retains x in the average if subsequent processing preserves the symmetry. It is a useful model for a test. [Polyverse](https://polyversemusic.com/docs/wider-manual/) describes both all-pass and comb filters. [iZotope](https://izotope.com/community/blog/6-tips-for-using-imager-in-ozone-9) describes both Stereoize modes of the free Imager as adding Side content. A plain delayed copy on one channel has a different fold. Verify a particular plug-in and version with a bypass, a mono null and a level check before attributing an exact circuit to it.

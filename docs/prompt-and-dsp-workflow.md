# AudioGen prompting and Python post-production

**Choose the tool by the deliverable.** Ask Sound for material whose character is difficult to specify numerically. Use an editor for precise boundaries, gain and placement. Measure the result before generating another variation. This division of labor worked in one session. Its efficiency has not been benchmarked.

| Goal | Prompt for | Inspect or edit locally | When another take helps |
|---|---|---|---|
| One-shot kit | Individual physical actions, close perspective, silence and decay per slot | Count separated events, audition attacks and cut before the transient | A slot is empty or two sources overlap inseparably |
| Kick | Attack material, body, tail character, no room | Check the bass bin in mono, select one hit, set the release, then gain-match | The required body is missing or folding loses the fundamental |
| Break or IDM loop | Tempo, meter, bars, instrumentation, cut through the groove | Compare onset period with bar length. Audition two copies at the seam. Adjust start and length on a copy | The groove or instrumentation is wrong |
| Granular source | Contact material, motion, changes in density | Save the unprocessed source, gain-match a listening copy and mark regions with different grain sizes | The source has little spectral or temporal contrast |
| Tone continuation | Existing sound plus one requested change | Measure pitch, harmonic power, first 200 ms and stereo separately | A new seed or parent tests a defined hypothesis |

## Find a usable starting prompt

Read [runs.json](../data/2026-12-24/runs.json). Each entry has `method`, `parent`, `provenance` and `request`. A request contains the caption, length and optional timed sections. Use D2 for eight separate hits, D0 for a rolling break, D1 for a sparse machine loop and D3 for friction. K1 documents a failed attempt to obtain twelve isolated kicks. Use the actual timed sections when comparing it with K2.

```sh
python3 -c 'import json; print(json.dumps(next(r["request"] for r in json.load(open("data/2026-12-24/runs.json")) if r["id"]=="D2"), indent=2))'
```

**Adaptable example, untested.** “Dry contact microphone recording of a single rubber mallet on a hollow shell. One clean attack per slot followed by complete silence. Vary shell size, keep microphone distance fixed. No backing track or room tail.” Add explicit start/end times for each variation if available. A cue is an instruction, not a guaranteed onset.

## Fast path from isolated hits to a sampler

Save the recording as `/tmp/takes/Kit.wav` outside the checkout. In these examples replace the paths with your own. Keep a copy of the candidate CSV before adjusting it.

```sh
python3 scripts/analysis/candidates.py /tmp/takes/Kit.wav --threshold -50 --gap 160 > /tmp/cuts.csv
# Review start_frame and frames in the CSV before continuing.
python3 scripts/analysis/slice_wav.py /tmp/takes /tmp/cuts.csv /tmp/kit-a
python3 scripts/analysis/measure.py summary /tmp/kit-a/*.wav > /tmp/kit-a.csv
```

The detector uses sample peaks across both channels. It keeps up to 3 ms before and 50 ms after each region. Lower the threshold for quiet attacks. Increase the gap to keep adjacent grains together. Inspect soft tails before accepting fades. It will combine hits in a continuous break. For a break, mark transients on the timeline instead.

On D2 it found eight candidates. On P3 even a reviewed cut retained a second event. Fewer slots or different descriptions will not fix a bad slice boundary. Check for clicks and lost attacks by alternating each slice with its source. In Ableton Live start with Warp disabled for shots. For D0 and D1 check the actual downbeat and listen at the target tempo before applying warp markers.

## Continue or edit?

Use an original account-authorized continuation when the question concerns the next sound. Pair the private state with the exact parent WAV. Set the new duration and describe both the source and the desired change. Log the parent ID locally. A normalized, trimmed or re-sequenced review WAV does not update the original state. Check whether a returned WAV contains only the extension before appending.

Use the same parent for sibling comparisons. For a chain, update the parent at every step. Keep the raw join intact for DSP. Make a separate crossfaded copy for listening if appropriate. A phase match cannot rule out an amplitude dip, as [T1–T7](../experiments/2026-12-24-sine-latent-extension.md) show.

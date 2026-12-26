# Test design and reporting

| Claim | Comparison | Primary evidence |
| --- | --- | --- |
| Generation adherence | Fixed prompt/duration/seed where supported; one changed setting and baseline repeat | Correct event count/order, onset error, misses and extra detections against a declared tolerance |
| Pitch or tempo | Known synthetic tones or pulse grids, randomized trials | Hz/BPM error, octave errors, misses |
| Listening accuracy | Independent blind sessions, randomized A/B or absolute questions | Correct/total, abstentions, omissions and order effects |
| Input representation | Same source with documented PCM/MP3, crop, resampling, mono/stereo or gain | Coverage and accuracy by condition, comparison of original and actual audition signal |
| Continuation | Authorized generated reference with new duration vs text-only control | Returned scope, boundary timing/level/phase and repeat variation |

Declare the score and tolerance before the run. A clip may contain many scored slots; slots are not independent samples. Keep answer keys, identifying filenames and analysis outputs out of blind-listener context. A missing input is not a wrong audible answer: report coverage and accuracy separately.

## Run record

- Run ID, date/timezone, hypothesis, baseline, changed factor, repeats, score/tolerance.
- Actual product/interface, input route and tool availability, displayed model and known settings, exact prompt.
- Source and derivative IDs/hashes, provenance, duration, sample rate, bit depth/codec, channels, level, transformations and received intervals.
- Session boundaries, order, retries, interruptions, omissions, first response, access to tools or keys.
- Per trial: target, response/measurement, score, method/version, uncertainty and failure reason. Mark abstentions and absent inputs distinctly.
- Totals attempted/presented/scored/omitted/abstained, variability, limitations and replication requirements.

## Evidence labels and pitfalls

- **Direct listening:** the relevant audio and interval were received by the reviewer.
- **DSP measurement:** a signal property measured with a stated method and units.
- **Inference:** interpretation, not measured fact.
- **Proposed:** a test or choice not yet verified.

Upload success does not prove full temporal or stereo coverage. State fold-down conventions (e.g., `(L+R)/2`) and energy references; correlation alone is not a mono compatibility score. Preserve the first response before retries. Do not infer internal codecs, model architecture or determinism from observed output alone.

Optional canonical resources: [experiment protocol](https://github.com/oseconds/audio-model-lab/blob/main/docs/experiment-protocol.md), [listening benchmark](https://github.com/oseconds/audio-model-lab/blob/main/docs/listening-benchmark.md), [analysis scripts](https://github.com/oseconds/audio-model-lab/tree/main/scripts/analysis). Keep historical keys operator-side during new blind tests; these links are not prerequisites.

# Hwimori v9.2 and v9.3 — boost, crossover cancellation and limiter telemetry

2026-12-26 KST · Production technique 03 · Historical source review and offline small-signal model. No AudioGen call, SC render or listening test. Results below describe a transfer function. No historical audio was measured here.

**A low boost can deepen an existing crossover notch.** In the v9.2 model, the summed response at 153 Hz fell from −16.89 dB with the low EQ bypassed to −33.09 dB with it engaged. This is a narrow, frequency-specific interaction. It does not imply a 16 dB change in the whole kick or a general rule about the sign of EQ.

[Python model](../scripts/analysis/hwimori_split.py) · [Results](../data/2026-12-26-eq-phase/hwimori.csv) · [Two-path phase test](2026-12-26-eq-phase.md)

## What the public record establishes

| Source | Low branch after mono sum | Upper branch and output | Reported LimHits (>0.88) |
|---|---|---|---:|
| [v9.2 master](https://github.com/oseconds/hwimori-strudel/blob/b56119ddd4e6ff8f88ab5fd70838b6fdeec60fa7/tracks/v9-liquid-breath/sc/v9_liquid_synths.scd#L339-L357) | Shelf +1 dB at 62 Hz, MidEQ +1.2 dB at 108 Hz, ×0.90 then softclip | Upper gain ×1.18, makeup ×1.56 | [160 / 12,669,120](https://github.com/oseconds/hwimori-strudel/blob/b56119ddd4e6ff8f88ab5fd70838b6fdeec60fa7/tracks/v9-liquid-breath/README.md#L45-L49) |
| [v9.3 master](https://github.com/oseconds/hwimori-strudel/blob/d7c5faaed598a3ac062d11911def628f6815f90f/tracks/v9-liquid-breath/sc/v9_liquid_synths.scd#L339-L358) | No low EQ, ×0.96 then softclip | New 250 Hz cut, revised upper EQ, no ×1.18, makeup ×1.66 | [176 / 12,669,120](https://github.com/oseconds/hwimori-strudel/blob/d7c5faaed598a3ac062d11911def628f6815f90f/tracks/v9-liquid-breath/README.md#L45-L49) |

Both use 165 Hz in the source. The older prose summary also mentions 155 Hz. The [v9.3 render entry point](https://github.com/oseconds/hwimori-strudel/blob/d7c5faaed598a3ac062d11911def628f6815f90f/tracks/v9-liquid-breath/src/render_v9_liquid_breath.mjs#L26-L31) passes 1.66, overriding the 1.64 SynthDef default.

Both use [Limiter](https://doc.sccode.org/Classes/Limiter.html) with a 0.89 ceiling and 0.014 s duration. The reported threshold of 0.88 does not measure gain reduction or count separate limiter activations. The denominator equals the number of stereo frames at 48 kHz over 263.94 s. The exact counting routine was not located. Several parameters changed together, so these two counters cannot isolate why an attack felt different.

## Controlled reconstruction

Start immediately after LeakDC. Use identical left and right inputs, steady filter coefficients, unity small-signal slope for softclip, full fade and the actual render makeup. Stop before the limiter. Test the summed complex response at every integer frequency from 20 through 500 Hz. Inputs are mathematical probes. The table reports dB relative to the input at the same frequency.

| Configuration | Minimum on grid | At 153 Hz | At 165 Hz |
|---|---:|---:|---:|
| v9.2 | −33.09 dB at 153 Hz | −33.09 | −14.45 |
| v9.2 bypass just the two low EQs | −21.66 dB at 145 Hz | −16.89 | −10.58 |
| v9.2 keep low EQ magnitude, remove only its phase | −20.72 dB at 153 Hz | −20.72 | −13.44 |
| v9.3 | −14.87 dB at 172 Hz | −10.83 | −14.12 |

The magnitude-only row is a frequency-domain diagnostic. It holds the low EQ magnitude fixed while removing its phase contribution. At 153 Hz the resulting 12.37 dB difference shows why phase matters here. A static causal IIR's response to an isolated impulse starts at or after that impulse. This model supplies no evidence for pre-ringing or a universal +2 dB threshold.

The [LPF](https://doc.sccode.org/Classes/LPF.html) and [HPF](https://doc.sccode.org/Classes/HPF.html) are second-order Butterworth filters. Before additional processing each is about −3 dB at the shared cutoff and they are 180 degrees apart. Their bare same-polarity sum cancels there. Gains, phase changes and nonlinear drive affect the residual and the frequency of minimum output. A notch remains even without the boosts. A real stereo performance, soft clipping and limiting can change these numbers.

For a mono low end alone, consider preserving the mid signal and high-passing only the side. For independent band processing, check the unprocessed split and recombination first. Measure pre-limiter peaks and time-aligned gain reduction separately from output threshold counts. Check listen copies at comparable levels.

## Replay

Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0. The [SC 3.14.1 filter source](https://github.com/supercollider/supercollider/blob/Version-3.14.1/server/plugins/FilterUGens.cpp) supplies the fixed-coefficient forms. The script checks the bare crossover and uses the earlier MidEQ model. Use a new output file.

```sh
python3 scripts/analysis/hwimori_split.py ../split.csv
diff data/2026-12-26-eq-phase/hwimori.csv ../split.csv
```

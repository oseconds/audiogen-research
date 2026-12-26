// Handoff 03. Open this saved file from the unpacked kit, then evaluate the block.
// The three WAVs are unipolar control data. Keep them off the monitor bus.
// Change "R2" to P1, M1, M2 or R1. Stop an active run before starting another.
(
var folder = PathName(thisProcess.nowExecutingPath).pathOnly +/+ "../controls";
var source = "R2";
var paths = ["level", "color", "edge"].collect { |lane|
    folder +/+ (source ++ "-cv-" ++ lane ++ ".wav")
};
if(paths.every { |path| File.exists(path) }, {
    s.waitForBoot {
        Routine({
            var buffers, voice;
            buffers = paths.collect { |path| Buffer.read(s, path) };
            SynthDef(\motionVoice, { |out=0, levelBuf=0, colorBuf=0, edgeBuf=0, freq=110, speed=1, amp=0.14|
                var readLane, level, color, edge, phase, index, sound, env;
                readLane = { |buf| PlayBuf.ar(1, buf, BufRateScale.kr(buf) * speed, loop: 0).clip(0, 1) };
                level = readLane.value(levelBuf);
                color = readLane.value(colorBuf);
                edge = readLane.value(edgeBuf);
                phase = Phasor.ar(0, freq * SampleDur.ir, 0, 100) * 2pi;
                index = 0.35 + (4 * color.pow(1.4)) + (2.6 * edge);
                sound = (0.72 * (phase + (index * ((2 * phase) + (0.4 * edge * (11 * phase).sin)).sin)).sin)
                    + (0.24 * (phase * 0.5).sin) + (0.14 * edge * (phase * 17.21).sin);
                env = EnvGen.ar(Env.linen(0.005, (BufDur.kr(levelBuf) / speed - 0.025).max(0), 0.02), doneAction: 2);
                Out.ar(out, (sound * level * amp * env) ! 2);
            }).add;
            s.sync;
            voice = Synth(\motionVoice, [\levelBuf, buffers[0].bufnum, \colorBuf, buffers[1].bufnum,
                \edgeBuf, buffers[2].bufnum, \freq, 110, \speed, 1]);
            voice.onFree { buffers.do { |b| b.free } };
        }).play;
    };
}, { "Missing control files. Open examples/motion.scd inside the unpacked kit.".warn });
)

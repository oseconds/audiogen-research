"""Optional plot from the monitoring demo WAV and the ideal fixed-delay response."""
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from scipy.io import wavfile

path = Path(sys.argv[1])
rate, pcm = wavfile.read(path / "Monitor-Depth.wav")
clips = pcm.astype(float).reshape(10, 3 * rate, 2) / 32768
assert np.array_equal(clips[4], clips[5])
plt.rcParams.update({"font.size": 12, "text.color": "#172337", "axes.edgecolor": "#c1cbd2",
                     "xtick.color": "#49586b", "ytick.color": "#49586b"})
fig = plt.figure(figsize=(10, 7.6))
fig.text(.06, .935, "Different stereo images, identical mono audio", size=21, weight="bold")
fig.text(.06, .89, "One source with an 18 ms delay on the right. Only Side gain changes.", size=13)
colors = ["#156a9c", "#b64124"]
for i, (clip, color) in enumerate(zip(clips[2:4], colors)):
    ax = fig.add_axes([.09 + .47*i, .485, .35, .32])
    m, s = clip.mean(axis=1), (clip[:, 0] - clip[:, 1]) / 2
    ax.axhline(0, lw=.8, color="#a5b2bd")
    ax.axvline(0, lw=.8, color="#a5b2bd")
    ax.scatter(s, m, s=1.8, c=color, alpha=.27, edgecolors="none")
    ax.set(xlim=(-.42, .42), ylim=(-.42, .42), xticks=[], yticks=[], aspect="equal")
    ax.set_title(["Wide   /   Side 100%", "Narrow   /   Side 25%"][i], color=color, weight="bold")
    ax.set_xlabel("Side")
    ax.set_ylabel("Mid")
    corr = np.corrcoef(clip.T)[0, 1]
    fold = 10*np.log10(np.mean(m*m)/np.mean(clip*clip))
    fig.text(.265+i*.47, .41, f"L/R correlation {corr:.3f}     Fold {fold:.2f} dB",
             color=color, ha="center", weight="bold")
ax = fig.add_axes([.12,.112,.81,.208])
f = np.linspace(0, 400, 16001)
response = 20*np.log10(np.maximum(1e-8, np.abs(np.cos(np.pi*f*.018))))
for c, style, lw, title in zip(colors, ["-", "--"], [4, 2], ["Wide", "Narrow"]):
    ax.plot(f, response, style, color=c, lw=lw, label=title)
ax.set(xlim=(0,400), ylim=(-36,2), yticks=[0,-12,-24,-36], xlabel="Frequency (Hz)", ylabel="Gain (dB)")
ax.grid(axis="y",alpha=.28)
ax.set_title("Ideal mono response relative to dry", loc="left", weight="bold", pad=10)
ax.legend(loc="lower right", ncol=2, framealpha=1, bbox_to_anchor=(1,1), frameon=False)
fig.text(.525,.018,"Both traces overlap. The first null is at 27.78 Hz. Nulls repeat every 55.56 Hz.",
         ha="center",size=11)
with (path / "Monitor-Depth.png").open("xb") as stream:
    fig.savefig(stream, format="png", dpi=165)

"""List thumbnail for the COEN 498 entry: four real plots drawn one after another.

  1. Report Fig. 10  signal restoration, running (EarSet P2, left ear)      two lines drawn left to right
  2. Report Fig. 13  HeartPy beat detection at rest (cleaned_ppg_data.csv)  line with beats popping in, BPM score
  3. Assignment 1    activity class distribution (df_train.csv)             bars growing
  4. Entry Fig. 5    SVM F1 over window size and overlap (tutorial 3 grid)  heatmap filling in, best score

Run:  python tools/captured/coen-thumb.py
Needs numpy, pandas, scipy, matplotlib, heartpy, pillow and ffmpeg on PATH.
"""
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import FancyBboxPatch
from PIL import Image
from scipy import signal

COURSE = Path("D:/Desktop/Classes/Winter 2026/COEN 498")
OUT = Path(__file__).resolve().parent / "coen-thumb.mp4"
FRAMES = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("D:/ClaudeTemp/claude/s/959315674182/scratchpad/coen/frames")

W, H, FPS = 1120, 700, 30
BG, AXC, TXT, MUTED = "#111214", "#8E8E93", "#F2F2F7", "#A1A1A8"
BLUE, ORANGE, GREEN, RED, PURPLE, TEAL, PINK = "#2997FF", "#FF9F0A", "#30D158", "#FF453A", "#BF5AF2", "#64D2FF", "#FF375F"
DRAW, HOLD, FADE = 2.2, 0.7, 0.2          # seconds per plot
ND, NH, NF = round(DRAW * FPS), round(HOLD * FPS), round(FADE * FPS)

plt.rcParams.update({
    "font.family": "DejaVu Sans", "text.color": TXT,
    "axes.edgecolor": AXC, "axes.labelcolor": MUTED,
    "xtick.color": MUTED, "ytick.color": MUTED,
})


# ---------------------------------------------------------------- data
def fig10_data():
    """Same steps as evaluate_activity('running') in the Stage 2 notebook."""
    fs = 100
    df = pd.read_csv(COURSE / "assignment_2/Dataset/P2/EARBUDS/2-running-ppg-left.csv")
    g = pd.to_numeric(df["green"], errors="coerce").interpolate(limit_direction="both").values
    ir = pd.to_numeric(df["ir"], errors="coerce").interpolate(limit_direction="both").values
    sos = signal.butter(4, [0.5 / (fs / 2), 5.0 / (fs / 2)], btype="band", output="sos")
    gn = signal.sosfilt(sos, g); gn = (gn - gn.mean()) / gn.std()
    irn = signal.sosfilt(sos, ir); irn = (irn - irn.mean()) / irn.std()
    clean = gn - np.corrcoef(gn, irn)[0, 1] * irn
    t = np.arange(1000) / fs
    return t, gn[1000:2000], clean[1000:2000]


def fig13_data():
    """Same steps as the HeartPy validation cell in the Stage 1 notebook."""
    import heartpy as hp
    raw = hp.get_data(str(COURSE / "assignment_2/Dataset/cleaned_ppg_data.csv"))
    filt = hp.filter_signal(raw, cutoff=[0.5, 5.0], sample_rate=100.0, filtertype="bandpass")
    wd, m = hp.process(filt, 100.0)
    y = np.asarray(wd["hr"], float)
    peaks = np.asarray(wd["peaklist"], int)
    rejected = set(int(p) for p in wd["removed_beats"])
    return np.arange(len(y)) / 100.0, y, peaks, rejected, float(m["bpm"])


def bars_data():
    lab = pd.read_csv(COURSE / "assignment_1/df_train.csv", usecols=["user_activity_label"])
    c = lab["user_activity_label"].value_counts().sort_values(ascending=False)
    return list(c.index), c.values.astype(float)


def heat_data():
    df = pd.read_csv(COURSE / "tutorial_3_submission/results/run_20260205_145510_GOOD_HEAT_MAP/"
                     "grid_search_results_20260205_145510.csv")
    return df.pivot(index="overlap", columns="window_size", values="svm_f1").sort_index()


# ---------------------------------------------------------------- drawing
def new_fig(title, sub):
    fig = plt.figure(figsize=(W / 100, H / 100), dpi=100, facecolor=BG)
    ax = fig.add_axes([0.105, 0.145, 0.81, 0.615], facecolor=BG)
    fig.text(0.105, 0.885, title, fontsize=30, fontweight="bold", color=TXT, va="center")
    fig.text(0.105, 0.812, sub, fontsize=18, color=MUTED, va="center")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_linewidth(1.2)
    ax.tick_params(labelsize=17, length=5, width=1.2, pad=7)
    return fig, ax


def ease(p):
    p = min(max(p, 0.0), 1.0)
    return p * p * (3 - 2 * p)


def plot_lines(p, d):
    t, raw, clean = d
    fig, ax = new_fig("Pulse signal while running", "in-ear sensor, before and after motion cleaning")
    n = max(2, int(round(p * len(t))))
    ax.plot(t[:n], clean[:n], color=ORANGE, lw=3.4, solid_capstyle="round")
    ax.plot(t[:n], raw[:n], color=BLUE, lw=2.6, solid_capstyle="round")
    if n < len(t):
        ax.plot([t[n - 1]], [raw[n - 1]], "o", color=BLUE, ms=9)
        ax.plot([t[n - 1]], [clean[n - 1]], "o", color=ORANGE, ms=9)
    lim = 1.12 * max(np.abs(raw).max(), np.abs(clean).max())
    ax.set_xlim(0, 10); ax.set_ylim(-lim, lim)
    ax.set_xticks([0, 5, 10]); ax.set_xticklabels(["0 s", "5 s", "10 s"]); ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    fig.text(0.915, 0.885, "raw", fontsize=21, fontweight="bold", color=BLUE, ha="right", va="center")
    fig.text(0.915, 0.812, "cleaned", fontsize=21, fontweight="bold", color=ORANGE, ha="right", va="center")
    return fig


def plot_beats(p, d):
    t, y, peaks, rejected, bpm = d
    t0 = 2.0                                  # skip the filter start-up spike so the beats are visible
    fig, ax = new_fig("Beat detection at rest", "every pulse found by the HeartPy reference")
    sel = t >= t0
    tt, yy = t[sel], y[sel]
    n = max(2, int(round(min(p / 0.92, 1.0) * len(tt))))
    ax.plot(tt[:n], yy[:n], color=GREEN, lw=2.8, solid_capstyle="round")
    tnow = tt[n - 1]
    shown = 0
    for pk in peaks:
        if t[pk] < t0 or t[pk] > tnow:
            continue
        age = min((tnow - t[pk]) / 0.7, 1.0)     # pop in
        bad = int(pk) in rejected
        ax.plot([t[pk]], [y[pk]], "o", color=RED if bad else PURPLE, ms=6 + 9 * ease(age),
                mec=BG, mew=1.5, zorder=5)
        shown += 0 if bad else 1
    lo, hi = yy.min(), yy.max()
    ax.set_xlim(t0, 30.3); ax.set_ylim(lo - 0.25 * (hi - lo), hi + 0.22 * (hi - lo))
    ax.set_xticks([10, 20, 30]); ax.set_xticklabels(["10 s", "20 s", "30 s"]); ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    a = ease((p - 0.9) / 0.1)
    fig.text(0.915, 0.885, f"{bpm:.1f} bpm", fontsize=30, fontweight="bold", color=PURPLE,
             ha="right", va="center", alpha=a)
    fig.text(0.915, 0.812, f"{shown} beats", fontsize=18, color=MUTED, ha="right", va="center")
    return fig


def plot_bars(p, d):
    names, counts = d
    fig, ax = new_fig("What the wrist was doing", "33 days of smartwatch data, samples per activity")
    cols = [BLUE, ORANGE, GREEN, PURPLE, RED, TEAL, PINK]
    k = len(names)
    for i in range(k):
        q = ease(p * 2.0 - 1.0 * i / (k - 1))   # staggered growth
        ax.bar(i, counts[i] * q, width=0.66, color=cols[i % len(cols)], zorder=3)
        if q > 0.98:
            ax.text(i, counts[i] + counts.max() * 0.025, f"{100 * counts[i] / counts.sum():.0f}%",
                    ha="center", va="bottom", fontsize=17, color=TXT, fontweight="bold")
    ax.set_xlim(-0.6, k - 0.4); ax.set_ylim(0, counts.max() * 1.16)
    ax.set_xticks(range(k)); ax.set_xticklabels(names, fontsize=18, color=TXT)
    ax.tick_params(axis="x", length=0, pad=10)
    ax.set_yticks([]); ax.spines["left"].set_visible(False)
    return fig


CMAP = LinearSegmentedColormap.from_list("site", ["#1B2B45", "#1F5FA8", BLUE, "#7CC4FF"])


def plot_heat(p, piv):
    fig, ax = new_fig("Tuning the classifier", "F1 score by window size and overlap")
    vals = piv.values
    r, c = vals.shape
    lo, hi = vals.min(), vals.max()
    order = np.argsort(vals, axis=None)        # fill from worst to best
    best = order[-1]
    for rank, flat in enumerate(order):
        i, j = divmod(int(flat), c)
        q = ease((p / 0.85 * (len(order) + 0.4) - rank) / 1.4)
        if q <= 0:
            continue
        col = CMAP((vals[i, j] - lo) / (hi - lo))
        s = 0.5 + 0.44 * q                      # cell grows to full size
        ax.add_patch(FancyBboxPatch((j - s / 2, i - s / 2), s, s, boxstyle="round,pad=0,rounding_size=0.05",
                                    fc=col, ec="none", alpha=q, zorder=2))
        dark = (vals[i, j] - lo) / (hi - lo) > 0.8
        ax.text(j, i, f"{vals[i, j]:.3f}", ha="center", va="center", fontsize=23, fontweight="bold",
                color="#0B1A2B" if dark else TXT, alpha=q, zorder=4)
    a = ease((p - 0.9) / 0.1)
    if a > 0:
        i, j = divmod(int(best), c)
        ax.add_patch(FancyBboxPatch((j - 0.47, i - 0.47), 0.94, 0.94, boxstyle="round,pad=0,rounding_size=0.05",
                                    fc="none", ec=ORANGE, lw=5, alpha=a, zorder=6))
        fig.text(0.915, 0.885, f"best F1 {vals.max():.2f}", fontsize=30, fontweight="bold", color=ORANGE,
                 ha="right", va="center", alpha=a)
    ax.set_xlim(-0.55, c - 0.45); ax.set_ylim(r - 0.45, -0.55)
    ax.set_xticks(range(c)); ax.set_xticklabels([f"window {w}" for w in piv.columns], fontsize=17)
    ax.set_yticks(range(r)); ax.set_yticklabels([str(o) for o in piv.index], fontsize=17)
    ax.tick_params(length=0, pad=10)
    for s in ax.spines.values():
        s.set_visible(False)
    fig.text(0.05, 0.4525, "overlap", fontsize=17, color=MUTED, rotation=90, ha="center", va="center")
    return fig


# ---------------------------------------------------------------- render
def main():
    if FRAMES.exists():
        shutil.rmtree(FRAMES)
    FRAMES.mkdir(parents=True)
    plots = [(plot_lines, fig10_data()), (plot_beats, fig13_data()),
             (plot_bars, bars_data()), (plot_heat, heat_data())]
    bg = Image.new("RGB", (W, H), BG)
    k = 0
    for fn, data in plots:
        last = None
        for f in range(ND + 1):
            fig = fn(f / ND, data)
            path = FRAMES / f"f{k:04d}.png"
            fig.savefig(path, dpi=100, facecolor=BG)
            plt.close(fig)
            last = path; k += 1
        final = Image.open(last).convert("RGB")
        assert final.size == (W, H), final.size
        for _ in range(NH - 1):
            final.save(FRAMES / f"f{k:04d}.png"); k += 1
        for f in range(1, NF + 1):
            Image.blend(final, bg, f / NF).save(FRAMES / f"f{k:04d}.png"); k += 1
    print("frames", k, "seconds", k / FPS)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", str(FRAMES / "f%04d.png"),
                    "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p",
                    "-r", str(FPS), "-an", "-movflags", "+faststart", str(OUT)], check=True)
    print("wrote", OUT)


if __name__ == "__main__":
    main()

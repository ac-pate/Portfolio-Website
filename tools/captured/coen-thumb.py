"""List thumbnail for the COEN 498 entry: a 2x2 grid of four real plots that draw at the same time.

  top left      Report Fig. 10  signal restoration, running (EarSet P2, left ear)
  top right     Report Fig. 13  HeartPy beat detection at rest (cleaned_ppg_data.csv)
  bottom left   Assignment 1    activity class distribution (df_train.csv)
  bottom right  Entry Fig. 5    SVM F1 over window size and overlap (tutorial 3 grid search)

Run:  python tools/captured/coen-thumb.py
Needs numpy, pandas, scipy, matplotlib, heartpy and ffmpeg on PATH.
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
from scipy import signal

COURSE = Path("D:/Desktop/Classes/Winter 2026/COEN 498")
OUT = Path(__file__).resolve().parent / "coen-thumb.mp4"
FRAMES = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("D:/ClaudeTemp/claude/s/959315674182/scratchpad/coen/frames")

W, H, FPS = 1120, 700, 30
DRAW, HOLD = 4.0, 10.0
ND, NH = round(DRAW * FPS), round(HOLD * FPS)
BLUE, ORANGE, GREEN, RED, PURPLE, TEAL, MAGENTA = (
    "#0A84FF", "#FF8A00", "#1DB954", "#FF3B30", "#AF52DE", "#00B8D9", "#FF2D92")
HEAT = LinearSegmentedColormap.from_list("vivid_blue", ["#CFE6FF", "#0A6CFF"])
TITLE = 16        # default matplotlib title style, sized for a 560 px wide thumbnail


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
def ease(p):
    p = min(max(p, 0.0), 1.0)
    return p * p * (3 - 2 * p)


def bare(ax):
    ax.set_xticks([]); ax.set_yticks([])


def label(ax, text, right=False, box=False):
    """Short title inside the panel, top-left (or top-right)."""
    ax.text(0.98 if right else 0.02, 0.965, text, transform=ax.transAxes, fontsize=TITLE,
            ha="right" if right else "left", va="top", zorder=10,
            bbox=dict(fc="white", ec="none", alpha=0.8, pad=3) if box else None)


def plot_lines(ax, p, d):
    t, raw, clean = d
    n = max(2, int(round(p * len(t))))
    ax.plot(t[:n], raw[:n], color=BLUE, lw=2.0, label="raw")
    ax.plot(t[:n], clean[:n], color=ORANGE, lw=2.0, label="cleaned")
    lim = 1.1 * max(np.abs(raw).max(), np.abs(clean).max())
    ax.set_xlim(0, 10); ax.set_ylim(-lim, lim * 1.36)
    ax.legend(loc="upper right", ncol=2, fontsize=TITLE, frameon=False, handlelength=1.4, columnspacing=1.2,
              borderaxespad=0.25)
    label(ax, "Running pulse")
    bare(ax)


def plot_beats(ax, p, d):
    t, y, peaks, rejected, bpm = d
    t0 = 2.0                                  # skip the filter start-up spike so the beats are visible
    sel = t >= t0
    tt, yy = t[sel], y[sel]
    n = max(2, int(round(min(p / 0.95, 1.0) * len(tt))))
    ax.plot(tt[:n], yy[:n], color=GREEN, lw=2.0)
    tnow = tt[n - 1]
    for pk in peaks:
        if t[pk] < t0 or t[pk] > tnow:
            continue
        age = ease(min((tnow - t[pk]) / 0.7, 1.0))     # pop in
        ax.plot([t[pk]], [y[pk]], "o", color=RED if int(pk) in rejected else PURPLE,
                ms=4 + 6 * age, zorder=5)
    lo, hi = yy.min(), yy.max()
    ax.set_xlim(t0 - 0.4, 30.4); ax.set_ylim(lo - 0.12 * (hi - lo), hi + 0.3 * (hi - lo))
    if p >= 0.97:
        label(ax, f"{bpm:.1f} bpm", right=True)
    label(ax, "Beat detection")
    bare(ax)


def plot_bars(ax, p, d):
    names, counts = d
    cols = [BLUE, ORANGE, GREEN, RED, PURPLE, TEAL, MAGENTA]
    k = len(names)
    for i in range(k):
        q = ease(p * 2.0 - 1.0 * i / (k - 1))   # staggered growth
        w = counts[i] * q
        ax.barh(i, w, height=0.74, color=cols[i % len(cols)])
        if counts[i] / counts.max() > 0.3:      # long bar: name inside, clipped to the bar while it grows
            txt = ax.text(counts.max() * 0.015, i, names[i], color="white", fontsize=TITLE, va="center", ha="left")
            txt.set_clip_path(ax.patches[-1])
        else:                                   # short bar: name just past its end
            ax.text(w + counts.max() * 0.012, i, names[i], color="black", fontsize=TITLE, va="center", ha="left")
    ax.set_ylim(k - 0.45, -1.35); ax.set_xlim(0, counts.max() * 1.04)
    label(ax, "Activity classes")
    bare(ax)


def plot_heat(ax, p, piv):
    vals = piv.values
    r, c = vals.shape
    order = np.argsort(vals, axis=None)        # fill from worst to best
    shown = np.full(vals.shape, np.nan)
    alpha = np.zeros(vals.shape)
    for rank, flat in enumerate(order):
        i, j = divmod(int(flat), c)
        q = ease((p / 0.9 * (len(order) + 0.4) - rank) / 1.4)
        if q > 0:
            shown[i, j] = vals[i, j]; alpha[i, j] = q
    pad = 0.35 * (vals.max() - vals.min())
    ax.imshow(shown, cmap=HEAT, vmin=vals.min(), vmax=vals.max(), alpha=alpha, aspect="auto")
    mid = (vals.min() + vals.max()) / 2
    for i in range(r):
        for j in range(c):
            if alpha[i, j] > 0:
                ax.text(j, i, f"{vals[i, j]:.2f}", ha="center", va="center", fontsize=17,
                        color="white" if vals[i, j] > mid else "black", alpha=alpha[i, j])
    ax.set_xlim(-0.5, c - 0.5); ax.set_ylim(r - 0.5, -0.5)
    label(ax, "Grid search", box=True)
    label(ax, f"best F1 {vals.max():.2f}", right=True, box=True)
    bare(ax)


# ---------------------------------------------------------------- render
def main():
    if FRAMES.exists():
        shutil.rmtree(FRAMES)
    FRAMES.mkdir(parents=True)
    plots = [(plot_lines, fig10_data()), (plot_beats, fig13_data()),
             (plot_bars, bars_data()), (plot_heat, heat_data())]
    plt.rcdefaults()
    fig = plt.figure(figsize=(W / 100, H / 100), dpi=100, facecolor="white")
    M, G = 36, 14                                   # outer margin and gutter, px
    aw, ah = (W - 2 * M - G) / 2, (H - 2 * M - G) / 2
    axes = [fig.add_axes([(M + c * (aw + G)) / W, (H - M - ah - r * (ah + G)) / H, aw / W, ah / H])
            for r in range(2) for c in range(2)]
    k = 0
    for f in range(ND + 1):
        for ax, (fn, data) in zip(axes, plots):
            ax.clear()
            fn(ax, f / ND, data)
        fig.savefig(FRAMES / f"f{k:04d}.png", dpi=100, facecolor="white"); k += 1
    for _ in range(NH - 1):
        shutil.copy(FRAMES / f"f{ND:04d}.png", FRAMES / f"f{k:04d}.png"); k += 1
    print("frames", k, "seconds", k / FPS)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", str(FRAMES / "f%04d.png"),
                    "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p",
                    "-r", str(FPS), "-an", "-movflags", "+faststart", str(OUT)], check=True)
    print("wrote", OUT)


if __name__ == "__main__":
    main()

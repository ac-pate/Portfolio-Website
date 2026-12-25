"""Animated thumbnail for the ELEC 481 entry: the lab photo, with the trace on
the monitor's plot drawing itself left to right, then the untouched photo holds.

Route B (from the still alone): the curves are removed from the plot on the
monitor (colour/brightness mask, grid re-synthesised from a fitted perspective
grid and line profiles measured in the photo), then the original pixels are
revealed along the plot's own time axis with a feathered front.

Usage: python linear-thumb.py   (writes tools/captured/linear-thumb.mp4)
"""
import os, subprocess, sys
import cv2, numpy as np
from PIL import Image, ImageOps
from scipy.optimize import minimize
from scipy.ndimage import map_coordinates

SRC = "D:/Desktop/Classes/Fall_2025/ELEC_481/Lab_Project/Report/Other_figures/Lab_ECP_Equipment.jpg"
OUT = "D:/Desktop/Projects/Portfolio/portfolio-v2/tools/captured/linear-thumb.mp4"
WORK = "D:/ClaudeTemp/claude/s/959315674182/scratchpad/linear"
W, H, FPS = 1120, 700, 30
T_PRE, T_DRAW, T_HOLD = 0.3, 3.0, 2.2
X0, Y0, X1, Y1 = 440, 1270, 800, 1530          # monitor plot window in the photo
P0 = np.array([28.6, 23.8, 335.8, 43.9, 336.7, 229.7, 31.3, 204.4])  # axes box corners TL,TR,BR,BL (crop px)
NV, NH = 10, 11                                 # grid lines incl. borders
WT, RT = 10, 32                                 # curve tests: warmth / brightness above the clean model
FEATHER = 0.03                                  # reveal feather, in plot-width units

os.makedirs(WORK, exist_ok=True)
full = cv2.cvtColor(np.array(ImageOps.exif_transpose(Image.open(SRC)).convert("RGB")), cv2.COLOR_RGB2BGR)
c = full[Y0:Y1, X0:X1].astype(np.float32)
h, w = c.shape[:2]
L = c.mean(2)

# ---- fit the perspective grid --------------------------------------------
def Hm(p):
    return cv2.getPerspectiveTransform(np.float32([[0, 0], [1, 0], [1, 1], [0, 1]]), np.float32(p).reshape(4, 2))
def grid_pts(p, n=200):
    t = np.linspace(0.01, 0.99, n); out = []
    for i in range(1, NV - 1): out.append(np.c_[np.full(n, i / (NV - 1)), t])
    for j in range(0, NH - 1): out.append(np.c_[t, np.full(n, j / (NH - 1))])
    uv = np.vstack(out); q = np.c_[uv, np.ones(len(uv))] @ Hm(p).T
    return q[:, :2] / q[:, 2:]
Lc = cv2.GaussianBlur(np.minimum(L, 110), (0, 0), 1.0)
def cost(p):
    q = grid_pts(p); return -map_coordinates(Lc, [q[:, 1], q[:, 0]], order=1).mean()
P = minimize(cost, P0, method="Powell", options=dict(xtol=1e-3, ftol=1e-6)).x
M = Hm(P); Mi = np.linalg.inv(M)

yy, xx = np.mgrid[0:h, 0:w].astype(np.float64)
q = np.stack([xx, yy, np.ones_like(xx)], -1) @ Mi.T
U, V = q[..., 0] / q[..., 2], q[..., 1] / q[..., 2]
# local pixel scale of u and v (px per unit)
su = 1.0 / np.maximum(np.hypot(np.gradient(U, axis=1), np.gradient(U, axis=0)), 1e-9)
sv = 1.0 / np.maximum(np.hypot(np.gradient(V, axis=1), np.gradient(V, axis=0)), 1e-9)
iu = np.clip(np.round(U * (NV - 1)), 1, NV - 2); dV = np.abs(U - iu / (NV - 1)) * su   # px to nearest inner vertical line
jv = np.clip(np.round(V * (NH - 1)), 0, NH - 2); dH = np.abs(V - jv / (NH - 1)) * sv   # px to nearest horizontal line
zero = (jv == (NH - 1) // 2)
dB = (V - 1) * sv                                                                    # signed px from bottom axis
dA = U * su                                                                          # signed px from left axis

# ---- curve mask + synthetic clean plot (dark base + measured line profiles) ----
B, G, R = c[..., 0], c[..., 1], c[..., 2]
warm = np.maximum(R, G) - B
inbox = (U > -0.012) & (U < 0.965) & (V > -0.025) & (V < 1.0)
cursor = (np.abs(xx - 53) < 9) & (np.abs(yy - 105) < 11)           # mouse pointer on the plot: leave it alone
BINS = np.arange(0, 5.01, 0.5); ABINS = np.arange(-4, 8.01, 0.5); BBINS = np.arange(-9, 4.01, 0.5)
ELL = lambda k: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))

def synthesize(md):
    ok = inbox & (md == 0) & ~cursor
    far = ok & (dV > 4.5) & (dH > 4.5) & (dA > 8) & (dB < -9)
    wgt = cv2.GaussianBlur(far.astype(np.float32), (0, 0), 12)
    base = np.dstack([cv2.GaussianBlur(c[..., k] * far, (0, 0), 12) / np.maximum(wgt, 1e-3) for k in range(3)])
    exc = c - base
    med = lambda sel: np.median(exc[sel], 0) if sel.sum() > 10 else np.zeros(3)
    def profile(d, sel):
        out = np.array([med(sel & (np.abs(d - b) < 0.3)) for b in BINS]); out[-1] = 0
        return out
    ap = lambda prof, d: np.dstack([np.interp(d, BINS, prof[:, k], right=0) for k in range(3)])
    pv = profile(dV, ok & (dH > 4.5) & (dA > 8))
    ph = profile(dH, ok & (dV > 4.5) & ~zero & (dA > 8))
    pz = profile(dH, ok & (dV > 4.5) & zero & (dA > 8))
    asel = (U > -0.03) & (U < 0.05) & (V > 0.56) & (V < 0.95) & (dH > 3) & (warm < 8)
    pa = np.array([med(asel & (np.abs(dA - b) < 0.3)) for b in ABINS])
    ea = np.dstack([np.interp(dA, ABINS, pa[:, k], left=pa[0, k], right=0) for k in range(3)]); ea[dA > 8] = 0
    bsel = (U > 0.03) & (U < 0.97) & (dV > 4) & (warm < 8) & (V > 0.9)
    pb = np.array([med(bsel & (np.abs(dB - b) < 0.3)) for b in BBINS])
    eb = np.dstack([np.interp(dB, BBINS, pb[:, k], left=0, right=pb[-1, k]) for k in range(3)]); eb[dB < -9] = 0
    ea = np.maximum(ea, eb)
    eh = np.where(zero[..., None], ap(pz, dH), ap(ph, dH))
    return base + np.maximum(np.maximum(eh, ap(pv, dV)), ea)

def clean(m):
    n, lab, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), connectivity=8)
    return np.isin(lab, [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] >= 4])

m = inbox & (warm > 12) & ~cursor
edge = (dA < 5) | (dB > -7)                               # next to the white axes: colour test only
for it in range(2):
    md = cv2.dilate(clean(m).astype(np.uint8), ELL(7))
    synth = synthesize(md)
    res = (c - synth)
    wres = warm - (np.maximum(synth[..., 1], synth[..., 2]) - synth[..., 0])
    m = inbox & ~cursor & ((wres > WT) & (warm > 6) | ((res.max(2) > RT) & ~edge))
    print("mask px", int(m.sum()), "of", int(inbox.sum()))
md = cv2.dilate(clean(m).astype(np.uint8), ELL(9))
synth = synthesize(md)
alpha_m = cv2.GaussianBlur(cv2.dilate(md, ELL(5)).astype(np.float32), (0, 0), 2.0)
alpha_m = (alpha_m * np.clip((dA + 4.5) / 2, 0, 1) * np.clip((3.5 - dB) / 2, 0, 1))[..., None]   # never reach the tick labels
bg_c = np.clip(c * (1 - alpha_m) + synth * alpha_m, 0, 255)

# ---- frames -----------------------------------------------------------------
fh, fw = full.shape[:2]
ch = int(round(fw * H / W)); cy = (fh - ch) // 2          # the site's centred 16:10 cover crop
final = full[cy:cy + ch].astype(np.float32)
bgf = final.copy(); bgf[Y0 - cy:Y1 - cy, X0:X1] = bg_c
diff = final - bgf
def small(a): return cv2.resize(np.clip(a, 0, 255).astype(np.uint8), (W, H), interpolation=cv2.INTER_AREA)
Ufull = np.full((ch, fw), 9.0, np.float32); Ufull[Y0 - cy:Y1 - cy, X0:X1] = U
rows = np.where(np.abs(diff).sum(2).max(1) > 0)[0]; cols = np.where(np.abs(diff).sum(2).max(0) > 0)[0]
ya, yb, xa, xb = rows[0], rows[-1] + 1, cols[0], cols[-1] + 1

def frame(front):
    a = np.clip((front - Ufull[ya:yb, xa:xb]) / FEATHER, 0, 1); a = a * a * (3 - 2 * a)
    f = bgf.copy(); f[ya:yb, xa:xb] += diff[ya:yb, xa:xb] * a[..., None]
    return small(f)
def ease(x, k=0.12):                                    # constant-speed sweep with a soft start and stop
    x = float(np.clip(x, 0, 1)); v = 1 / (1 - k)
    if x < k: return v * x * x / (2 * k)
    if x > 1 - k: return 1 - v * (1 - x) ** 2 / (2 * k)
    return v * (x - k / 2)

if __name__ == "__main__":
    cv2.imwrite(f"{WORK}/bg_crop.png", cv2.resize(np.hstack([c, bg_c]).astype(np.uint8), None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC))
    cv2.imwrite(f"{WORK}/mask.png", cv2.resize(md * 255, None, fx=3, fy=3, interpolation=cv2.INTER_NEAREST))
    if "--probe" in sys.argv: sys.exit()
    n = int(round((T_PRE + T_DRAW + T_HOLD) * FPS))
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", "-preset", "slow",
                           "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
    last = small(final)
    for i in range(n):
        t = i / FPS
        x = (t - T_PRE) / T_DRAW
        fr = last if x >= 1 else frame(-FEATHER + ease(x) * (1 + 2 * FEATHER) if x > 0 else -1)
        ff.stdin.write(fr.tobytes())
    ff.stdin.close(); ff.wait()
    print("wrote", OUT, n, "frames")

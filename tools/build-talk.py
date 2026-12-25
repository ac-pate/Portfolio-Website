#!/usr/bin/env python3
"""Turn a Canva-exported .pptx into assets for the in-page slide viewer.

    python -I tools/build-talk.py "<deck.pptx>" --slug dreamer [--work <scratch dir>] [--skip-export]

Writes  public/talks/<slug>/slide-NN.webp, m-NN-K.mp4 (+ m-NN-K.webp poster)
and     src/data/talks/<slug>.json

Needs: Windows + Microsoft PowerPoint (COM export of slide PNGs), ffmpeg/ffprobe on PATH, Pillow.
See tools/build-talk.md.
"""
import argparse, html, json, os, re, shutil, subprocess, sys, tempfile, zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
NS = {
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "p14": "http://schemas.microsoft.com/office/powerpoint/2010/main",
}
P = "{%s}" % NS["p"]
A = "{%s}" % NS["a"]
R = "{%s}" % NS["r"]

# Hand-written alt text per slide (falls back to the slide's biggest text when missing).
ALT = {
    "dreamer": {
        "title": "Dream to Control: Learning Behaviors by Latent Imagination",
        1: "Title slide. Dream to Control: Learning Behaviors by Latent Imagination, by Danijar Hafner, Timothy Lillicrap, Jimmy Ba and Mohammad Norouzi. Presented by Achal Patel for COMP 598. A strip of five DeepMind Control tasks plays underneath.",
        2: "First page of the Dreamer paper with the abstract highlighted, above the same strip of control tasks.",
        3: "Reinforcement Learning. The agent-environment loop diagram (state, reward, action) next to a clip of a puppy being trained for a treat.",
        4: "Robot Learning Today. Left: simulation-based robot learning, a grid of simulated robots. Right: real-world data for robot learning, a robot arm sorting objects on a table.",
        5: "Just dream. And learn in that dream. Imagined rollouts of a walking agent, beside a meme: reject collecting 10 million real environment steps, prefer dreaming about the environment and learning there.",
        6: "What we already know from the RL lecture slides: a 12-stop map from MDPs, returns and value functions through Q-learning, policy gradients and actor-critic to model-based RL and world models, ending at Dreamer.",
        7: "MDPs. Highlighted excerpts from the paper's sections on control with world models and latent imagination, with two memes about MDPs being everywhere and Sutton, 1991.",
        8: "The lecture map again: what we already know from the RL lecture slides, ending at Dreamer.",
        9: "World Model: predict next state from current action. A sketch-rnn drawing demo plays beside the first page of the World Models paper by Ha and Schmidhuber.",
        10: "Dreamer in one picture: learn the world, imagine the world, learn behavior in imagination, act in the world, collect experience. Below, the paper's three-panel figure: learn dynamics from experience, learn behavior in imagination, act in the environment.",
        11: "Learning the World Model (PlaNet). Representation, transition and reward model equations, with an animation of encoding images, computing latent states and predicting rewards.",
        12: "Long-Term Video Prediction. True frames against model predictions out to 50 steps for two control tasks.",
        13: "Learning Behaviors by Latent Imagination. Animation: encode one image, then imagine ahead in latent space, predicting rewards and actions.",
        14: "Value estimation: scoring a dream. The V_R, V_N^k and V_lambda equations with plain-language explanations, a confused-math meme, and the note: just Bellman equations, running inside the dream.",
        15: "Actor and critic. The action model and value model equations, the learning objectives (equations 7 and 8), and a meme labelled Critic and Actor.",
        16: "Comparison to other actor-critic methods: A3C and PPO use the critic as a baseline, DDPG and SAC backprop through Q for one step, Dreamer backprops through V over 15 imagined steps. No Q-function needed.",
        17: "Training the world model. The reconstruction, reward and KL terms of the loss, each with a plain-language reading.",
        18: "Representation learning: what should the state remember? Reward only fails, contrastive solves about half the tasks, reconstruction is best. Learning curves for eight tasks.",
        19: "Experiments. 20 DeepMind Control tasks from 64 by 64 pixels, same hyperparameters, 5 seeds, one V100 GPU. Images of the cup, acrobot, hopper, walker and quadruped tasks.",
        20: "Results. Average score 823 for Dreamer at 5M steps, 786 for D4PG at 100M steps, 332 for PlaNet at 5M steps. Bar chart of per-task returns.",
        21: "Does the critic matter? Return against imagination horizon on four tasks: without a value model performance collapses at short horizons, Dreamer stays flat.",
        22: "Fine print. Baselines copied from another paper with different step budgets, A3C got true state, only 5 seeds, best on average only, Atari and DMLab in the appendix. With a meme: Dreamer beats every baseline, more than 5 seeds, right?",
        23: "Limitations. Weak on discrete-action games, per-domain hyperparameters, capacity spent redrawing pixels, still needs online interaction at 64 by 64, naive exploration, policy can exploit errors in its own dream.",
        24: "DreamerV2, ICLR 2021. Fixes weakness on discrete games with discrete latents; first world-model agent at human level on 55 Atari games.",
        25: "DreamerV3, 2023 (Nature 2025). Fixes per-domain tuning: one set of hyperparameters across 150+ tasks, first to mine diamonds in Minecraft from scratch. With a meme about using the same hyperparameters on every domain.",
        26: "Dreamer 4, 2025. Fixes the need for online interaction: a scalable transformer world model trained on recorded Minecraft play gets diamonds purely offline.",
        27: "World models in 2026. The Dreamer line, JEPA, video world simulators such as Genie 3 and NVIDIA Cosmos, and planning-centric methods such as MuZero and TD-MPC2.",
        28: "Conclusion. Learn the world. Dream the future. Backprop through the dream. Benchmarks: not too bad. Idea: foundational. With a distracted-boyfriend meme about AI labs in 2026 and world models.",
        29: "Closing meme: No questions?",
    }
}
# Slides that are unused template leftovers ("Heading here", "Point here"). Kept in the JSON with
# "placeholder": true so the page can drop them.
PLACEHOLDER = {"dreamer": set(range(30, 38))}


def is_silent(path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path), "-af", "volumedetect", "-vn", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf8", errors="replace")
    m = re.search(r"max_volume: (-?[\d.]+) dB", r.stderr)
    return (not m) or float(m.group(1)) < -60


def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf8", errors="replace", **kw)
    if r.returncode:
        sys.exit("FAILED: %s\n%s" % (" ".join(map(str, cmd)), r.stderr[-2000:]))
    return r.stdout


def rels_of(root, part):
    """part like 'ppt/slides/slide1.xml' -> {rId: (type, normalised target path)}"""
    d, f = os.path.split(part)
    rp = root / d / "_rels" / (f + ".rels")
    out = {}
    if not rp.exists():
        return out
    for rel in ET.parse(rp).getroot():
        tgt = rel.get("Target")
        if rel.get("TargetMode") != "External":
            tgt = os.path.normpath(os.path.join(d, tgt)).replace("\\", "/")
        out[rel.get("Id")] = (rel.get("Type").rsplit("/", 1)[-1], tgt)
    return out


def xfrm_of(el):
    """(off_x, off_y, ext_x, ext_y, rot, flip, chOff, chExt) for sp / pic / grpSp."""
    x = el.find("p:spPr/a:xfrm", NS)
    if x is None:
        x = el.find("p:grpSpPr/a:xfrm", NS)
    if x is None:
        return None
    off, ext = x.find("a:off", NS), x.find("a:ext", NS)
    if off is None or ext is None:
        return None
    d = dict(x=int(off.get("x")), y=int(off.get("y")), w=int(ext.get("cx")), h=int(ext.get("cy")),
             rot=int(x.get("rot") or 0), flip=(x.get("flipH") in ("1", "true")) or (x.get("flipV") in ("1", "true")))
    co, ce = x.find("a:chOff", NS), x.find("a:chExt", NS)
    if co is not None and ce is not None:
        d.update(cx=int(co.get("x")), cy=int(co.get("y")), cw=int(ce.get("cx")), ch=int(ce.get("cy")))
    return d


def walk(tree, tf=(1.0, 0.0, 1.0, 0.0), rot=0, depth=0):
    """Yield (element, abs box dict, accumulated rotation, depth) for every leaf in z-order.
    tf = (sx, tx, sy, ty) maps local coords to slide coords."""
    for el in tree:
        tag = el.tag.replace(P, "")
        if tag not in ("sp", "pic", "grpSp", "cxnSp", "graphicFrame"):
            continue
        x = xfrm_of(el)
        if x is None:
            continue
        sx, tx, sy, ty = tf
        box = dict(x=x["x"] * sx + tx, y=x["y"] * sy + ty, w=x["w"] * sx, h=x["h"] * sy)
        r = rot + x["rot"]
        if tag == "grpSp":
            if "cw" in x and x["cw"] and x["ch"]:
                gx, gy = x["w"] / x["cw"], x["h"] / x["ch"]
                ntf = (sx * gx, (x["x"] - x["cx"] * gx) * sx + tx, sy * gy, (x["y"] - x["cy"] * gy) * sy + ty)
            else:
                ntf = tf
            yield from walk(el, ntf, r, depth + 1)
        else:
            yield el, box, r, x["flip"], depth


def paragraphs(el):
    out = []
    for p in el.iter(A + "p"):
        t = "".join(x.text or "" for x in p.iter(A + "t")).strip()
        if t:
            out.append(t)
    return out


def probe(path):
    j = json.loads(run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)]))
    v = next(s for s in j["streams"] if s["codec_type"] == "video")
    return dict(w=int(v["width"]), h=int(v["height"]), dur=float(j["format"]["duration"]),
                audio=any(s["codec_type"] == "audio" for s in j["streams"]))


def gif_frames(path):
    from PIL import Image
    try:
        with Image.open(path) as im:
            return getattr(im, "n_frames", 1)
    except Exception:
        return 1


def export_pngs(pptx, outdir, width, height):
    """Slide PNGs through PowerPoint COM. Quits PowerPoint only if it was not already running."""
    ps = r"""
$ErrorActionPreference='Stop'
$before=@(Get-Process POWERPNT -ErrorAction SilentlyContinue | ForEach-Object Id)
$pp=New-Object -ComObject PowerPoint.Application
$pres=$pp.Presentations.Open('%s',-1,0,0)
foreach($s in $pres.Slides){ $s.Export((Join-Path '%s' ('slide-{0:d2}.png' -f $s.SlideIndex)),'PNG',%d,%d) }
$pres.Close()
if($before.Count -eq 0){ $pp.Quit() }
[void][Runtime.InteropServices.Marshal]::ReleaseComObject($pp)
""" % (pptx, outdir, width, height)
    run(["powershell", "-NoProfile", "-NonInteractive", "-Command", ps])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pptx")
    ap.add_argument("--slug", default="dreamer")
    ap.add_argument("--work", default=None, help="scratch dir (default: temp dir)")
    ap.add_argument("--width", type=int, default=1920)
    ap.add_argument("--skip-export", action="store_true", help="reuse PNGs already in <work>/png")
    ap.add_argument("--dump-text", action="store_true", help="also write <work>/text.txt with all slide text + notes")
    a = ap.parse_args()

    from PIL import Image
    work = Path(a.work or tempfile.mkdtemp(prefix="talk-")).resolve()
    xdir, pngdir = work / "x", work / "png"
    pngdir.mkdir(parents=True, exist_ok=True)
    src = work / "deck.pptx"
    shutil.copyfile(a.pptx, src)
    if xdir.exists():
        shutil.rmtree(xdir)
    with zipfile.ZipFile(src) as z:
        z.extractall(xdir)

    pres = ET.parse(xdir / "ppt/presentation.xml").getroot()
    sz = pres.find("p:sldSz", NS)
    SW, SH = int(sz.get("cx")), int(sz.get("cy"))
    aspect = SW / SH
    W, H = a.width, round(a.width / aspect)
    prels = rels_of(xdir, "ppt/presentation.xml")
    slide_parts = [prels[s.get(R + "id")][1] for s in pres.find("p:sldIdLst", NS)]

    if not a.skip_export:
        export_pngs(src, pngdir, W, H)

    pub = REPO / "public" / "talks" / a.slug
    pub.mkdir(parents=True, exist_ok=True)
    for old in pub.glob("*"):
        if re.fullmatch(r"(slide-\d+\.webp|m-\d+-\d+\.(mp4|webp))", old.name):
            old.unlink()
    datadir = REPO / "src" / "data" / "talks"
    datadir.mkdir(parents=True, exist_ok=True)
    base = "/talks/%s/" % a.slug

    slides, report, dump = [], [], []
    for n, part in enumerate(slide_parts, 1):
        root = ET.parse(xdir / part).getroot()
        rels = rels_of(xdir, part)
        tree = root.find("p:cSld/p:spTree", NS)
        leaves = list(walk(tree))

        # ---- text: title = text of the run with the biggest font size, else first text
        best, texts = (0, ""), []
        for el, box, *_ in leaves:
            ps_ = paragraphs(el)
            texts += ps_
            sizes = [int(rp.get("sz")) for rp in el.iter(A + "rPr") if rp.get("sz")]
            if ps_ and sizes and max(sizes) > best[0]:
                best = (max(sizes), ps_[0])
        title = best[1] or (texts[0] if texts else "")

        # ---- speaker notes (body placeholder only; skips slide-number/date fields)
        notes = ""
        for typ, tgt in rels.values():
            if typ == "notesSlide":
                nroot = ET.parse(xdir / tgt).getroot()
                for sp in nroot.iter(P + "sp"):
                    ph = sp.find("p:nvSpPr/p:nvPr/p:ph", NS)
                    if ph is not None and ph.get("type") == "body":
                        notes = "\n".join(paragraphs(sp))
        dump.append("== %d  [%s]\n%s\n-- notes: %s\n" % (n, title, " | ".join(texts), notes))

        # ---- transitions / animations (reported, not reproduced)
        raw = (xdir / part).read_text(encoding="utf8")
        trans = re.search(r"<p:transition[^>]*>(?:<p:(\w+))?", raw)
        if trans:
            report.append("slide %d: transition '%s' not reproduced" % (n, trans.group(1) or "default"))
        if re.search(r"<p:(anim|animEffect|animMotion|animScale|set)\b", raw):
            report.append("slide %d: has entrance/emphasis animations (not reproduced)" % n)

        # ---- per-video volume from the timing tree
        vol = {m.group(2): int(m.group(1)) for m in
               re.finditer(r'<p:cMediaNode[^>]*vol="(\d+)".*?<p:spTgt spid="(\d+)"', raw, re.S)}

        media, k = [], 0
        for idx, (el, box, rot, flip, depth) in enumerate(leaves):
            # any picture fill (p:pic or a shape with blipFill)
            blip = el.find(".//a:blip", NS)
            emb = rels.get(blip.get(R + "embed"), (None, None))[1] if blip is not None and blip.get(R + "embed") else None
            vid = el.find("p:nvPicPr/p:nvPr/p14:media/..", NS)
            m14 = el.find(".//p14:media", NS)
            vfile = None
            if m14 is not None:
                vfile = rels.get(m14.get(R + "embed"), (None, None))[1]
            elif emb and emb.lower().endswith(".gif") and gif_frames(xdir / emb) > 1:
                vfile = emb
            if not vfile:
                continue
            k += 1
            srcp = xdir / vfile
            info = probe(srcp)
            sr = el.find(".//a:srcRect", NS)
            l, t, r_, b = [(int(sr.get(q) or 0) / 100000.0 if sr is not None else 0.0) for q in "ltrb"]
            # crop (a:srcRect) is baked into the encode so the overlay box is the plain picture box
            cw, ch = info["w"] * (1 - l - r_), info["h"] * (1 - t - b)
            cx, cy = info["w"] * l, info["h"] * t
            ow = min(1280, cw)
            ow = int(round(ow / 2)) * 2
            oh = int(round(ow * ch / cw / 2)) * 2
            vf = "crop=%d:%d:%d:%d,scale=%d:%d:flags=lanczos,format=yuv420p" % (round(cw), round(ch), round(cx), round(cy), ow, oh)
            trim = el.find(".//p14:trim", NS)
            st = float(trim.get("st") or 0) / 1000 if trim is not None else 0.0
            en = info["dur"] - (float(trim.get("end") or 0) / 1000 if trim is not None else 0.0)
            is_gif = vfile.lower().endswith(".gif")
            spid = el.find("p:nvPicPr/p:cNvPr", NS)
            spid = spid.get("id") if spid is not None else ""
            audio = info["audio"] and vol.get(spid, 100000) > 0 and not is_silent(srcp)
            name = "m-%02d-%d" % (n, k)
            cmd = ["ffmpeg", "-y", "-v", "error"]
            if not is_gif and (st > 0 or en < info["dur"] - 0.01):
                cmd += ["-ss", "%.3f" % st, "-t", "%.3f" % (en - st)]
            cmd += ["-i", str(srcp), "-vf", vf, "-c:v", "libx264", "-preset", "slow",
                    "-crf", "26" if audio else "28", "-movflags", "+faststart"]
            cmd += ["-c:a", "aac", "-b:a", "96k"] if audio else ["-an"]
            run(cmd + [str(pub / (name + ".mp4"))])
            run(["ffmpeg", "-y", "-v", "error", "-i", str(pub / (name + ".mp4")), "-frames:v", "1",
                 "-c:v", "libwebp", "-quality", "80", str(pub / (name + ".webp"))])

            item = dict(src=base + name + ".mp4", poster=base + name + ".webp",
                        x=round(100 * box["x"] / SW, 3), y=round(100 * box["y"] / SH, 3),
                        w=round(100 * box["w"] / SW, 3), h=round(100 * box["h"] / SH, 3),
                        audio=bool(audio), loop=not audio)
            media.append(item)

            # ---- things a plain rectangular overlay cannot reproduce
            warn = []
            if rot % 21600000:
                warn.append("rotated %.1f deg" % (rot / 60000))
            if flip:
                warn.append("flipped")
            geom = el.find("p:spPr/a:prstGeom", NS)
            if el.find("p:spPr/a:custGeom", NS) is not None or (geom is not None and geom.get("prst") != "rect"):
                warn.append("non-rectangular mask (%s)" % (geom.get("prst") if geom is not None else "custom"))
            if any((l, t, r_, b)):
                warn.append("cropped l/t/r/b=%.1f/%.1f/%.1f/%.1f%% (baked into mp4)" % (l * 100, t * 100, r_ * 100, b * 100))
            if st or en < info["dur"] - 0.01:
                warn.append("trimmed to %.2f-%.2fs (baked into mp4)" % (st, en))
            for el2, b2, *_ in leaves[idx + 1:]:
                ix = min(box["x"] + box["w"], b2["x"] + b2["w"]) - max(box["x"], b2["x"])
                iy = min(box["y"] + box["h"], b2["y"] + b2["h"]) - max(box["y"], b2["y"])
                if ix > 0 and iy > 0 and ix * iy > 0.002 * box["w"] * box["h"]:
                    nm = el2.find(".//p:cNvPr", NS)
                    warn.append("overlapped by later shape '%s' (%.0f%% of its area) %s" % (
                        nm.get("name") if nm is not None else "?", 100 * ix * iy / (box["w"] * box["h"]),
                        (paragraphs(el2) or [""])[0][:40]))
            report.append("slide %d %s: %s %dx%d %.1fs audio=%s -> %dx%d  box %.2f,%.2f %.2fx%.2f %s" % (
                n, name, os.path.basename(vfile), info["w"], info["h"], info["dur"], audio, ow, oh,
                item["x"], item["y"], item["w"], item["h"], ("; ".join(warn))))

        # ---- slide image
        img = "slide-%02d.webp" % n
        with Image.open(pngdir / ("slide-%02d.png" % n)) as im:
            im = im.convert("RGB")
            if im.width != W:
                im = im.resize((W, H), Image.LANCZOS)
            im.save(pub / img, "WEBP", quality=82, method=6)
        alt = ALT.get(a.slug, {}).get(n) or title or ("Slide %d" % n)
        slide = dict(n=n, img=base + img, alt=alt, notes=notes, media=media)
        if n in PLACEHOLDER.get(a.slug, ()):
            slide["placeholder"] = True
        slides.append(slide)

    deck_title = ALT.get(a.slug, {}).get("title") or slides[0]["alt"]
    out = dict(title=deck_title, aspect=round(aspect, 4), slides=slides)
    (datadir / (a.slug + ".json")).write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf8")
    (work / "report.txt").write_text("\n".join(report) + "\n", encoding="utf8")
    if a.dump_text:
        (work / "text.txt").write_text("\n".join(dump), encoding="utf8")
    total = sum(f.stat().st_size for f in pub.iterdir())
    print("slides=%d aspect=%.4f media=%d total=%.2f MB  work=%s" % (
        len(slides), aspect, sum(len(s["media"]) for s in slides), total / 1e6, work))


if __name__ == "__main__":
    main()

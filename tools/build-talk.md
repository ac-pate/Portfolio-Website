# Rebuilding a talk (slide viewer assets)

`tools/build-talk.py` turns a Canva-exported `.pptx` into the files the in-page slide viewer reads.

```
python -I tools/build-talk.py "D:\Downloads\LATEST COMP 598 - Paper presentation.pptx" --slug dreamer --work D:\some\scratch\dir --dump-text
```

Needs Windows with Microsoft PowerPoint, `ffmpeg`/`ffprobe` on PATH, Python 3 with Pillow.
Flags: `--skip-export` reuses the PNGs already in `<work>/png`; `--dump-text` writes `<work>/text.txt`
(all slide text and notes, handy for writing alt text). `<work>/report.txt` lists every moving element,
its box, and anything a plain overlay cannot reproduce (crop, trim, rotation, mask, shapes on top, transitions).

## What it does

1. Copies the pptx to the work dir and unzips it.
2. Exports every slide to PNG (1920 px wide) through PowerPoint COM (`Slide.Export`), windowless.
   PowerPoint is only quit if it was not already running.
3. Walks each slide's shape tree in z-order, composing group transforms (`a:off/a:ext` against
   `a:chOff/a:chExt`), and picks every picture that carries a video (`p14:media`) or an animated GIF.
   Canva exports GIFs as silent MP4s, so in this deck everything is a video.
   The box is `off/ext` over `p:sldSz`, in percent.
4. Encodes each one to H.264 (`yuv420p`, crf 28, max 1280 wide, `+faststart`). `a:srcRect` crops and
   `p14:trim` in/out points are baked into the encode, so the JSON box is simply where to put the `<video>`.
   Audio is kept only if the stream exists, the slide volume is not 0, and the track is not silent.
   A first-frame poster (`m-NN-K.webp`) is written next to each MP4.
5. Converts slide PNGs to WebP (quality 82).
6. Reads speaker notes (body placeholder of the linked notes slide) and writes
   `src/data/talks/<slug>.json`.

## Per-deck bits kept in the script

- `ALT[slug]`: hand-written alt text per slide plus the deck `title`. Without an entry the slide's
  largest text is used.
- `PLACEHOLDER[slug]`: slide numbers that are unused template leftovers; they get `"placeholder": true`.

## Outputs

- `public/talks/<slug>/slide-NN.webp`, `m-NN-K.mp4`, `m-NN-K.webp`
- `src/data/talks/<slug>.json`: `{ title, aspect, slides: [{ n, img, alt, notes, media: [{ src, poster, x, y, w, h, audio, loop }], placeholder? }] }`

## Notes for the viewer

- The slide image already contains a still of each video (Canva's poster, usually a mid-clip frame), so
  the page can lay a muted, looping, `playsinline` `<video>` over it at `left/top/width/height` in percent.
  The MP4's first frame differs from that still, so use `object-fit: fill` and let it autoplay.
- Slides 1 and 2 use the same clip (two files, identical content).
- Not reproduced: the fade transitions on slides 2 and 11. Canva's own animations are not in the pptx.

// Media pipeline. Turns the original, heavy source files into small web files.
//
//   node tools/media.mjs            convert anything new
//   node tools/media.mjs --force    reconvert everything
//
// Inputs
//   1. Every /images/... /videos/... /pdf/... path mentioned in src/content/**/*.md.
//      These are looked up in the old site's public folder (V1_PUBLIC below).
//   2. tools/media-extra.json: a list of { "key": "/x/name.ext", "src": "D:/abs/path", ...options }
//      for files that live elsewhere (capstone site, course folders, robot videos).
//      Options: "mute": true (drop audio), "maxHeight": 720, "crf": 27, "start": s, "duration": s,
//      "poster": seconds into the clip for the poster frame, "vf": extra ffmpeg filter applied first
//      (for example a crop), "loop": true (plays muted in a loop like a GIF),
//      "clipStart" / "clipDur" / "clipVf": which part becomes the small looping thumbnail clip
//      (clipVf is a filter on the converted file, for example a crop or a speed-up).
//      An entry with a key from the content files and no "src" only sets options for that file.
//   3. tools/captured/*.mp4: screen recordings of animated figures from the project sites.
// Outputs
//   public/media/*            images as WebP (max 1600 px wide) plus a 560 px thumbnail,
//                             GIFs and videos as H.264 MP4 plus a WebP poster, PDFs copied.
//                             A video used as a `thumb:` in an entry also gets a 560 px, 8 s silent clip.
//   src/data/media.json       key -> { type, src, thumb, poster, width, height, duration }
//                             Pages and the markdown plugin read this to emit correct tags.
// Requires ffmpeg and ffprobe on PATH. Images use sharp, which ships with Astro.
import { execFileSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import sharp from "sharp";

const ROOT = path.resolve(import.meta.dirname, "..");
const V1_PUBLIC = "D:/Desktop/Projects/Portfolio/portfolio_site/public";
const OUT = path.join(ROOT, "public/media");
const MANIFEST = path.join(ROOT, "src/data/media.json");
const FORCE = process.argv.includes("--force");
const MAX_W = 1600, THUMB_W = 560;

fs.mkdirSync(OUT, { recursive: true });
fs.mkdirSync(path.dirname(MANIFEST), { recursive: true });
const manifest = fs.existsSync(MANIFEST) && !FORCE ? JSON.parse(fs.readFileSync(MANIFEST, "utf8")) : {};

// ---- collect jobs ----
const jobs = new Map();
const thumbKeys = new Set();
const walk = (d) => fs.readdirSync(d, { withFileTypes: true }).flatMap((e) =>
  e.isDirectory() ? walk(path.join(d, e.name)) : e.name.endsWith(".md") ? [path.join(d, e.name)] : []);
for (const file of walk(path.join(ROOT, "src/content"))) {
  const text = fs.readFileSync(file, "utf8");
  for (const t of text.matchAll(/^thumb:\s*["']?(\/[^\s"']+)/gm)) thumbKeys.add(t[1]);
  for (const m of text.matchAll(/\/(?:images|videos|pdf|cads|gifs)\/[^\s"')\]]+/g)) {
    jobs.set(m[0], { key: m[0], src: path.join(V1_PUBLIC, decodeURIComponent(m[0])) });
  }
}
const extraFile = path.join(ROOT, "tools/media-extra.json");
if (fs.existsSync(extraFile)) for (const e of JSON.parse(fs.readFileSync(extraFile, "utf8"))) jobs.set(e.key, { ...jobs.get(e.key), ...e });

// ---- helpers ----
const slug = (key) => key.replace(/^\/+/, "").replace(/\.[^.]+$/, "")
  .replace(/^images\/uploads\//, "").replace(/[^a-zA-Z0-9]+/g, "-").replace(/^-|-$/g, "").toLowerCase();
const ff = (args) => execFileSync("ffmpeg", ["-v", "error", "-y", ...args], { stdio: ["ignore", "ignore", "inherit"] });
const probe = (file) => JSON.parse(execFileSync("ffprobe",
  ["-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height:format=duration", "-of", "json", file], { encoding: "utf8" }));
const kb = (f) => Math.round(fs.statSync(f).size / 1024);

async function image(job, name) {
  const src = `${name}.webp`, thumb = `${name}-t.webp`;
  const img = sharp(job.src, { failOn: "none" }).rotate();
  const meta = await img.metadata();
  const rotated = (meta.orientation ?? 1) >= 5;
  const w0 = rotated ? meta.height : meta.width, h0 = rotated ? meta.width : meta.height;
  const w = Math.min(w0, job.maxWidth ?? MAX_W), h = Math.round((h0 * w) / w0);
  await img.clone().resize({ width: w }).webp({ quality: job.quality ?? 78 }).toFile(path.join(OUT, src));
  await img.clone().resize({ width: Math.min(w0, THUMB_W) }).webp({ quality: 72 }).toFile(path.join(OUT, thumb));
  return { type: "image", src: `/media/${src}`, thumb: `/media/${thumb}`, width: w, height: h };
}

async function video(job, name) {
  const out = `${name}.mp4`, poster = `${name}-p.webp`, thumb = `${name}-t.webp`;
  const isGif = /\.gif$/i.test(job.src);
  const maxH = job.maxHeight ?? (isGif ? 540 : 720);
  const cut = [...(job.start != null ? ["-ss", String(job.start)] : []), ...(job.duration != null ? ["-t", String(job.duration)] : [])];
  ff([...cut, "-i", job.src,
    "-vf", `${job.vf ? job.vf + "," : ""}scale=-2:'min(${maxH},trunc(ih/2)*2)',fps=${job.fps ?? 30}`,
    "-c:v", "libx264", "-preset", "slow", "-crf", String(job.crf ?? 27), "-pix_fmt", "yuv420p",
    ...(isGif || job.mute ? ["-an"] : ["-c:a", "aac", "-b:a", "96k", "-ac", "2"]),
    "-movflags", "+faststart", path.join(OUT, out)]);
  const info = probe(path.join(OUT, out));
  const { width, height } = info.streams[0];
  const duration = Math.round(Number(info.format.duration) * 10) / 10;
  const at = Math.min(job.poster ?? 1, Math.max(0, duration - 0.2));
  const tmp = path.join(OUT, `${name}-p.png`);
  ff(["-ss", String(at), "-i", path.join(OUT, out), "-frames:v", "1", tmp]);
  await sharp(tmp).webp({ quality: 76 }).toFile(path.join(OUT, poster));
  await sharp(tmp).resize({ width: THUMB_W }).webp({ quality: 72 }).toFile(path.join(OUT, thumb));
  fs.rmSync(tmp);
  return { type: "video", loop: isGif || !!job.loop, src: `/media/${out}`, poster: `/media/${poster}`, thumb: `/media/${thumb}`, width, height, duration };
}

// Small silent clip for list thumbnails, cut from the converted file.
function clip(job, entry) {
  const out = entry.src.replace(/\.mp4$/, "-c.mp4");
  ff(["-ss", String(job.clipStart ?? 0), "-t", String(job.clipDur ?? 8), "-i", path.join(ROOT, "public", entry.src),
    "-vf", `${job.clipVf ? job.clipVf + "," : ""}scale=560:-2,fps=20`, "-c:v", "libx264", "-preset", "slow", "-crf", "30", "-pix_fmt", "yuv420p", "-an",
    "-movflags", "+faststart", path.join(ROOT, "public", out)]);
  return out;
}

// ---- run ----
let done = 0, skipped = 0, failed = [];
for (const job of jobs.values()) {
  const have = manifest[job.key];
  if (have && fs.existsSync(path.join(ROOT, "public", have.src))) { skipped++; continue; }
  if (!fs.existsSync(job.src)) { failed.push(`${job.key} (source missing: ${job.src})`); continue; }
  const ext = path.extname(job.src).toLowerCase(), name = job.name ?? slug(job.key);
  try {
    if ([".jpg", ".jpeg", ".png", ".webp", ".avif"].includes(ext)) manifest[job.key] = await image(job, name);
    else if ([".gif", ".mp4", ".mov", ".webm", ".mkv"].includes(ext)) manifest[job.key] = await video(job, name);
    else { fs.copyFileSync(job.src, path.join(OUT, `${name}${ext}`)); manifest[job.key] = { type: "file", src: `/media/${name}${ext}` }; }
    console.log(`${job.key} -> ${manifest[job.key].src} (${kb(path.join(ROOT, "public", manifest[job.key].src))} KB)`);
    done++;
    fs.writeFileSync(MANIFEST, JSON.stringify(manifest, null, 1));
  } catch (e) { failed.push(`${job.key} (${e.message.split("\n")[0]})`); }
}
for (const key of thumbKeys) {
  const e = manifest[key], job = jobs.get(key) ?? {};
  if (!e || e.type !== "video" || (e.clip && fs.existsSync(path.join(ROOT, "public", e.clip)))) continue;
  try { e.clip = clip(job, e); console.log(`${key} thumbnail clip -> ${e.clip} (${kb(path.join(ROOT, "public", e.clip))} KB)`); }
  catch (err) { failed.push(`${key} clip (${err.message.split("\n")[0]})`); }
}
fs.writeFileSync(MANIFEST, JSON.stringify(manifest, null, 1));
console.log(`\nconverted ${done}, already done ${skipped}, failed ${failed.length}`);
failed.forEach((f) => console.log("  FAILED " + f));

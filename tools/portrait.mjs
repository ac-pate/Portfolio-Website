// Builds the home page portrait and the hover sprite.
//   node tools/portrait.mjs
// Output: public/img/portrait.webp (resting photo, 480x600) and
//         public/img/portrait-frames.webp (all hover frames side by side, 480x600 each).
// The page shows the sprite one frame at a time with a CSS steps() animation,
// so the whole effect is one small image and no JavaScript timers.
// To change the photos, edit FRAMES. The count must match --frames in src/pages/index.astro.
import sharp from "sharp";
import path from "node:path";

const V1 = "D:/Desktop/Projects/Portfolio/portfolio_site/public";
const OUT = path.resolve(import.meta.dirname, "../public/img");
const W = 480, H = 600;
const REST = "/images/hero/031058170035.jpg";
const FRAMES = [
  "/images/uploads/DSCF3024.JPG", "/images/uploads/DSCF3078.JPG", "/images/uploads/20240801_162018.jpg",
  "/images/uploads/20240217_145723.jpg", "/images/uploads/DSCF2999.JPG",
  "/images/uploads/20250216_060005.jpg", "/images/uploads/IMG_7778.JPG", "/images/uploads/20241220_151604.jpg",
  "/images/uploads/20241220_165236.jpg",
];
const frame = (p) => sharp(V1 + p, { failOn: "none" }).rotate().resize(W, H, { fit: "cover", position: "attention" });

await frame(REST).webp({ quality: 82 }).toFile(path.join(OUT, "portrait.webp"));
const tiles = await Promise.all(FRAMES.map(async (p, i) => ({ input: await frame(p).png().toBuffer(), left: i * W, top: 0 })));
await sharp({ create: { width: W * FRAMES.length, height: H, channels: 3, background: "#141413" } })
  .composite(tiles).webp({ quality: 50 }).toFile(path.join(OUT, "portrait-frames.webp"));
await frame(REST).resize(1200, 630, { fit: "cover", position: "attention" }).jpeg({ quality: 80 }).toFile(path.join(OUT, "og.jpg"));
console.log(`portrait + ${FRAMES.length} hover frames written to public/img`);

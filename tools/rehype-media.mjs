// Markdown plugin. Rewrites media inside markdown bodies using src/data/media.json:
//   ![alt](/images/uploads/x.jpg)  ->  <img> pointing at the small WebP, with width, height, lazy loading
//   ![alt](/images/uploads/x.gif)  ->  a muted looping <video> with a poster (plays only while on screen)
//   ![alt](/x/clip.mp4)            ->  a <video controls> with a poster
// Two figures in a row are placed side by side.
// It also wraps tables in a scrolling div so wide tables do not break phones.
// Wired up in astro.config.mjs under markdown.rehypePlugins.
import fs from "node:fs";
import path from "node:path";

const MANIFEST = path.resolve(import.meta.dirname, "../src/data/media.json");

export default function rehypeMedia() {
  return (tree) => {
    const media = JSON.parse(fs.readFileSync(MANIFEST, "utf8"));
    const visit = (node, parent, index) => {
      if (node.type === "element" && node.tagName === "img") {
        const m = media[decodeURI(node.properties.src ?? "")] ?? media[node.properties.src];
        const alt = node.properties.alt ?? "";
        if (m?.type === "image") {
          node.properties = { src: m.src, alt, width: m.width, height: m.height, loading: "lazy", decoding: "async", className: m.height > m.width ? ["port"] : undefined };
        } else if (m?.type === "video") {
          node.tagName = "video";
          node.properties = {
            poster: m.poster, width: m.width, height: m.height, preload: "none", playsinline: true, ariaLabel: alt || undefined,
            className: m.height > m.width ? ["port"] : undefined,
            ...(m.loop ? { muted: true, loop: true, dataLoop: "" } : { controls: true }),
          };
          node.children = [{ type: "element", tagName: "source", properties: { src: m.src, type: "video/mp4" }, children: [] }];
        }
      }
      // A paragraph that starts with "Figure 3." is a caption: mark it so CSS can set it small and grey.
      if (node.type === "element" && node.tagName === "p" && /^Figure \d+\./.test(node.children?.[0]?.value ?? "")) {
        node.properties = { ...node.properties, className: ["cap"] };
      }
      if (node.type === "element" && node.tagName === "table" && parent && parent.properties?.className?.[0] !== "table-scroll") {
        parent.children[index] = { type: "element", tagName: "div", properties: { className: ["table-scroll"] }, children: [node] };
        return;
      }
      (node.children ?? []).forEach((c, i) => visit(c, node, i));
    };
    visit(tree, null, 0);
    // Two figures in a row (image, caption, image, caption) are set side by side so neither fills the page.
    const kids = tree.children.filter((n) => !(n.type === "text" && !n.value.trim()));
    const isFig = (n) => n?.tagName === "p" && n.children?.some((c) => c.tagName === "img" || c.tagName === "video");
    const isCap = (n) => n?.tagName === "p" && n.properties?.className?.[0] === "cap";
    const out = [];
    for (let i = 0; i < kids.length; i++) {
      if (isFig(kids[i]) && isCap(kids[i + 1]) && isFig(kids[i + 2]) && isCap(kids[i + 3])) {
        const cell = (a, b) => ({ type: "element", tagName: "div", properties: {}, children: [a, b] });
        out.push({ type: "element", tagName: "div", properties: { className: ["fig-pair"] }, children: [cell(kids[i], kids[i + 1]), cell(kids[i + 2], kids[i + 3])] });
        i += 3;
      } else out.push(kids[i]);
    }
    tree.children = out;
  };
}

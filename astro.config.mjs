// Astro config. The site is fully static: every page is plain HTML at build time.
import { defineConfig } from "astro/config";
import rehypeMedia from "./tools/rehype-media.mjs";

export default defineConfig({
  site: "https://achalpatel.xyz",
  build: { inlineStylesheets: "never" },
  devToolbar: { enabled: false },
  markdown: { rehypePlugins: [rehypeMedia], syntaxHighlight: false },
});

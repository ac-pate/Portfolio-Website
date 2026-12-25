# Portfolio v2 style brief

Spec for builders. One decision per item. If something is not covered here, pick the plainer option.
Sources were read on 2026-12-25. Stack assumed: Astro (static output), one global CSS file, under 10 KB of JS.

Contents: 1 What the references do, 2 Tokens, 3 Accent rule, 4 Fonts and type scale, 5 Layout, 6 Components, 7 Motion, 8 Media, 9 Copy, 10 Pages, 11 Performance budget, 12 AI-slop checklist.

## 1. What each reference does that makes it feel hand-made

### 1.1 SuperMimic project page (primary)
Read from `assets/css/site.css` (40 KB, one file, no framework).

- Eight colour variables in total: `--page #ffffff`, `--band #f5f5f7`, `--fill #e8e8ed`, `--hair #d2d2d7`, `--ink #1d1d1f`, `--ink2 #6e6e73`, `--blue #0071e3`, plus `--blue-50 #80b8f1` and `--grey4 #aeaeb2` for charts only. Text is never pure black.
- Where the blue actually appears: inline text links, the focus ring, one solid nav button, the chart line that means "ours" (3 px against 2 px grey baselines), timeline event marks, the "Expand all" text button. Everything else (pills, play buttons, arrows, pager dots, segmented controls, cards) is grey `--fill` with `--ink` text. That ratio is the look.
- Fonts: Inter Tight 600 for every heading and big number, Inter 400/500/600 for text, JetBrains Mono 500 at 11 px only for chart ticks and counters. Only three weights exist on the page.
- Scale: hero heading 40 / 64 / 80 px (phone / 735 / 1069), line height 1.1 to 1.05, letter spacing -0.012 to -0.015em. Section heading 32 / 48 / 56, line height 1.07. Body 17 px / 1.47 / -0.011em. Lede 17 to 21 px / 1.381 / +0.004em in `--ink2`. Footnotes 12 px / 1.5. The heading to body ratio is about 4 to 1.
- The key trick: `.lede b, .copy b { color: var(--ink); font-weight: 400 }`. The paragraph is grey, the sentence that matters is near-black at the same weight. No bold, no colour.
- Widths 1260 / 1050 / 830. Gutter 24 px, 40 px from 735. Section padding 100 / 140 / 160 px. Breakpoints 735 and 1069.
- Sections separate by background (`--page` against `--band`) and by 160 px of space. `border-top: 1px solid var(--hair)` exists only inside tables and the FAQ list.
- Radii: 28 px cards, 18 px inner media, 999 px controls. Shadows only on the floating nav and the slider knob, at 4 to 12% black.
- Media background equals the page background, so videos have no visible box.
- One easing everywhere: `cubic-bezier(.28,.11,.32,1)`. Reveal is opacity plus 28 px rise over 0.9 s, once. All of it is switched off under `prefers-reduced-motion`.
- `text-wrap: balance` on headings and ledes, `pretty` on paragraphs, `tabular-nums` on numbers, 44 px touch targets.
- Copy: headings are two short sentences with full stops ("Three hours. One GPU."). One number per claim with its condition. Caveats go to 12 px footnotes.

What we take: the token discipline, the grey-with-ink-key-sentence trick, the size contrast, separation by space and background, quiet grey controls, accent only where it carries meaning.
What we leave: the 80 px marketing hero, scroll-driven diagram, carousel, floating blurred nav, scroll reveal. Those belong to a product page, not a personal site, and Achal asked for no heavy animation.

### 1.2 COMP 598 site (`comp598-site/index.html` and `Assignment_2/docs/style.css`)
- System font stack, 17 px / 1.6, ink `#16181d`, muted `#5b6068`, line `#e4e5e8`, soft `#f6f6f4`. No web font at all, so it paints instantly.
- Index page is a 680 px column with 80 px top padding: a 13 px uppercase kicker with 0.08em tracking ("COMP 598 · McGill University · Fall 2026"), a 36 px name with -0.02em tracking, then two plain entries. 33 lines of HTML.
- Assignment page: 900 px column, centred title block, h1 `clamp(30px, 5vw, 44px)` / 1.15 / 700, subtitle 20 px muted, h2 28 px, captions 14.5 px muted.
- Buttons are ink, not accent: `.btn { background: var(--ink); color: #fff }` and a ghost variant with a `--line` border. Hover is a 1 px lift.
- Colour appears only inside figures (blue rays, green frontier, orange agent) and the table columns that name those same things.
- Each sentence states a number with its comparison: "15.2 deployments on average against 41.0 for random".

What we take: plain entries, ink buttons, colour living inside figures only, kicker line above a title, numbers with their baseline.
What we leave: bordered cards with hover lift, the pill tab row, count-up stat tiles, the dashed "coming soon" card.

### 1.3 Dream Arena site (`docs/css/site.css`)
- Dark page `#1B1B1B`, deep `#121212`, warm text: head `#F8F6EF`, body `#E7E6E1`, secondary `#CCC5B5`, caption `#A9A294`, muted `#8C867C`. Warm greys on a neutral dark is what stops it looking like a default dark theme.
- Fonts: Inter for headings (h1 800 at `clamp(2.9rem, 8.5vw, 4.75rem)`, line height 1, -0.04em), Poppins body 1rem / 1.75, JetBrains Mono for numbers.
- Width 1080 px, nav 52 px, section top padding `clamp(3rem, 7vw, 4.5rem)`.
- Left-aligned title block: h1, a 500-weight subtitle, a byline, then plain buttons (`1px solid #57534B`, radius 8 px, fill `rgba(255,255,255,.035)`, no accent).
- Links are text colour with a muted underline that turns amber on hover: `text-decoration-color: var(--muted)` then `var(--dream)`.
- Colours carry one meaning each and are used as words in the prose (`.c-dream`, `.c-real`), matching the figures.
- Video: `preload="none"`, a poster, plays only in view, small label chips on the video corners (0.68rem 600 on `rgba(18,18,18,.78)`, radius 3 px), a mono speed mark "2x", click to enlarge.
- Captions 0.84rem, colour `--cap`. Tables use hairlines top and bottom only, `tabular-nums`.
- Prose is first person and explains the thing in plain words before any term.

What we take: the warm dark palette, left-aligned title block, plain bordered or filled buttons, video chips, poster and in-view playback, long honest captions, plain tables.
What we leave: h2 with `border-bottom`, the nav underline on the active item, justified text, heading text-shadow, the noise intro animation, Poppins.

### 1.4 CRAWLR IEEE video (`ieee_v28`, `sr_compose_ieee_v28.py`)
Frames checked at 0:08, 0:20, 0:44, 2:30, 3:10.

- Two type families only: URW Gothic Demi (a geometric sans) for headings at 62 px on a 1920 frame with +0.6 to +1.0 px tracking, Lato Regular / Medium / Bold for everything else. The takeaway line is the oblique of the heading font.
- A title is a heading line and one plain sentence under it, bottom left, straight on the footage. No box, no rule, no bar beside it. A soft shadow under the text is the only separation.
- Source tags ("Real rover", "Simulation", "4x") are small dark rounded rectangles, top left, white text. They state provenance, they do not decorate.
- One accent, teal `rgb(40,214,200)`, used only to point: the ring around the anchored wheel, its label, the arrow, the winning bar and the winning table column. The losing bars are grey. Orange and red appear once each, with one meaning each (slip, limit exceeded).
- Light pages are near-white `rgb(250,250,248)` with white cards, a thin border and a soft shadow. The winning card is tinted with the accent at 24%.
- Numbers are written on the bars ("101 cm", "59 cm"), and results are written as counts ("9 of 9", "0 of 3").
- Captions are at most 42 characters by 2 lines, with digits for numbers.

What we take: heading plus one sentence, no furniture; provenance tags on media; accent only to point at the thing; counts written as "9 of 9".
What we leave: card shadows and the underlined key phrases (they suit a film frame, not a web page).

### 1.5 Stated taste (STYLE_NOTES.md and the figure style note)
- Figures: one sans font, one colour per meaning for the whole document, no legend box, numbers on the plot, baselines dotted, winner highlighted, rounded corners inside rounded cards, equal breathing room on all sides.
- Writing: simple words, short sentences, numbers first, impersonal body text, few citations.
- Builder notes he already accepted: relative paths, `width` and `height` on every image, `poster` on every video, H.264 under about 10 MB, wide tables scroll sideways on phones.

### 1.6 Academic personal sites (Jon Barron, Cheng Chi, Tony Zhao, and the Barron template many others reuse)
- Home is one page with: name, a two to four sentence bio, one photo, one row of text links (Email, CV, Scholar, GitHub), then the work list. No hero image, no tagline, no call to action.
- A dated "Updates" list of one-line entries, newest first.
- Each work entry: thumbnail on the left, linked title, people with own name marked, venue and year, a row of text links (Website, Paper, Video, Code), one plain sentence.
- CV is a PDF link in the first row of links.
- Nothing animates. The only colour is the link colour.

We follow this structure and give it the SuperMimic type and spacing.

## 2. Design tokens

Dark is the default. `<html data-theme="dark">` unless the visitor stored "light". Warm neutral greys in both themes, one accent hue (amber) with a quiet variant.

```css
:root, [data-theme="dark"] {
  color-scheme: dark;
  --page:   #141413;   /* page background */
  --band:   #1C1C1B;   /* alternate section, media placeholder */
  --fill:   #272725;   /* buttons, tags on media, code background */
  --hair:   #3A3936;   /* table rules only, button hover */
  --ink:    #EDEBE6;   /* headings, key sentences */
  --ink2:   #A3A09A;   /* body secondary, captions, nav at rest */
  --ink3:   #85827B;   /* dates, meta, footer */
  --accent: #F0A043;
  --accent-quiet: #8A6234;  /* second series in a chart, visited marks */
  --inverse-bg: #EDEBE6;  --inverse-ink: #141413;  /* the one primary button */
}
[data-theme="light"] {
  color-scheme: light;
  --page:   #FFFFFF;
  --band:   #F5F5F3;
  --fill:   #EAEAE7;
  --hair:   #D6D5D1;
  --ink:    #1D1D1F;
  --ink2:   #68686C;
  --ink3:   #76767A;
  --accent: #B85C00;
  --accent-quiet: #E6C29A;
  --inverse-bg: #1D1D1F;  --inverse-ink: #FFFFFF;
}
:root {
  --display: "Inter Tight", "Inter", "Helvetica Neue", Arial, sans-serif;
  --text: "Inter", "Helvetica Neue", Arial, sans-serif;
  --mono: "JetBrains Mono", ui-monospace, Consolas, monospace;
  --gut: 24px;  --sec: 72px;
  --wide: 1120px;  --mid: 920px;  --copy: 680px;
  --r-media: 14px;  --r-ctl: 10px;  --r-chip: 4px;
  --ease: cubic-bezier(.28,.11,.32,1);
}
@media (min-width: 735px)  { :root { --gut: 40px; --sec: 96px } }
@media (min-width: 1069px) { :root { --sec: 120px } }
```

Contrast (checked): ink on page 15:1 dark and 16:1 light, ink2 7:1 and 5.4:1, ink3 4.8:1 and 4.5:1, accent 8.8:1 and 4.6:1.
No other colour values may appear in site CSS. Project figures and videos keep their own baked colours.
No shadows anywhere. No gradients anywhere. No `backdrop-filter`.

## 3. Accent rule

The accent means "this is a link inside a sentence" or "this is the thing to look at in a visual". Nothing else.

Allowed:
1. Inline text links inside prose paragraphs and captions (`p a`, `figcaption a`, `li a` in prose).
2. The `:focus-visible` outline (2 px, offset 3 px).
3. Inside figures, charts and diagrams: the series or mark that means "mine" or "the result". `--accent-quiet` for a second run.
4. The played part of a video progress bar and the frame that is active in a filmstrip.
5. One word in a sentence when it names a coloured thing in the figure beside it (Dream Arena's `.c-dream` idea). At most one per section.

Never:
- Buttons, nav items, the theme toggle, the site name.
- Headings, numbers, dates, labels, tags, bullets, list markers.
- Borders, backgrounds, tints, `::selection`, scrollbars.
- Hover states of rows, tiles or thumbnails.
- Icons.
- Titles in lists. A project title is a link but it is `--ink`.

Test: take a screenshot of any full viewport. Outside figures and videos, accent pixels must be only inline links. If a viewport has more than four accent links, rewrite the paragraph.

## 4. Fonts and type scale

Two families plus mono, self-hosted as woff2 in `/fonts`, latin subset, `font-display: swap`, the two text files preloaded. No request to Google Fonts.

- Inter Tight 600: all headings, the name, big numbers.
- Inter 400 and 500: everything else. 600 only for the role line in the timeline and `<b>` inside captions.
- JetBrains Mono 400: dates, years, durations, code, BibTeX. Never for labels or headings.

`body { font: 400 17px/1.5 var(--text); letter-spacing: -0.011em; -webkit-font-smoothing: antialiased; font-feature-settings: "cv11","ss01"; }`

| Role | Class | Phone | 735+ | 1069+ | Weight | Line height | Tracking |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Name on home, page title | `.t-page` | 40 | 52 | 64 | 600 display | 1.06 | -0.015em |
| Project title | `.t-title` | 34 | 44 | 52 | 600 display | 1.08 | -0.012em |
| Section heading (h2) | `.t-sec` | 26 | 32 | 36 | 600 display | 1.14 | -0.01em |
| Sub heading (h3), list title | `.t-sub` | 19 | 21 | 21 | 600 display | 1.24 | -0.01em |
| Lede | `.t-lede` | 18 | 21 | 21 | 400 text | 1.4 | 0 |
| Body | `p` | 17 | 17 | 17 | 400 text | 1.5 | -0.011em |
| Long-form prose body | `.prose p` | 17 | 18 | 18 | 400 text | 1.6 | -0.011em |
| Small, captions, link rows | `.t-small` | 14 | 15 | 15 | 400 text | 1.45 | -0.006em |
| Meta, dates | `.t-meta` | 13 | 13 | 13 | 400 mono | 1.4 | 0 |
| Footnote, footer | `.t-note` | 12 | 12 | 12 | 400 text | 1.5 | 0 |
| Big number | `.t-num` | 40 | 52 | 56 | 600 display | 1 | -0.02em |

Rules:
- Hierarchy comes from size and grey level. No uppercase, no letter-spaced labels, no italics except paper titles in citations.
- Colour by role: headings `--ink`, lede and body `--ink2` with the key sentence in `<b>` (`font-weight: 400; color: var(--ink)`), long-form prose `--ink` at full strength for readability, captions `--ink2`, meta `--ink3`.
- `text-wrap: balance` on headings and ledes, `text-wrap: pretty` on paragraphs, `font-variant-numeric: tabular-nums` on meta and numbers.
- Text is left-aligned everywhere. Nothing is centred except a caption under a centred figure. Never justified.
- Line length: 60 to 75 characters. The 680 px column gives about 70 at 18 px.

## 5. Layout

- Breakpoints: 735 px and 1069 px. Nothing else.
- Widths: `--wide` 1120 (hero media, video grid), `--mid` 920 (lists, timeline, figures that break out), `--copy` 680 (prose). All columns share the same left edge: the page is left-aligned inside a 1120 px wrap, and prose is a 680 px column starting at that left edge, not centred in the viewport.
- Gutter 24 px on phones, 40 px from 735.
- Section spacing: 72 / 96 / 120 px between sections. Heading to first content 28 px. Between list rows 48 px (40 on phones). Paragraph gap 1em. Figure margin 48 px above and below.
- Sections separate by whitespace first. A `--band` background may be used at most once per page for a section that is a different kind of thing (for example "Updates" on home, or the footnotes block). No `<hr>`, no border between sections.
- Lines exist only as 1 px `--hair` row rules inside real data tables.
- Radii: media 14 px, controls 10 px, chips on media 4 px. No other radius values. No circles except the pause button on a video.
- Wrap helper: `.wrap { width: min(var(--wide), 100% - 2 * var(--gut)); margin-inline: auto }`.

## 6. Components

### 6.1 Nav
Static at the top of the page. Not sticky, not floating, no blur, no border, no background of its own. Site name left, text links right, theme toggle last.

```html
<header class="nav wrap">
  <a class="nav-name" href="/">Achal Patel</a>
  <nav aria-label="Main">
    <a href="/projects/" aria-current="page">Projects</a>
    <a href="/experience/">Experience</a>
    <a href="/activities/">Activities</a>
    <a href="/hands-on/">Hands on</a>
    <a href="/about/">About</a>
    <a href="/cv/">CV</a>
  </nav>
  <button class="theme" type="button" aria-label="Switch to light theme">Light</button>
</header>
```
```css
.nav { display: flex; align-items: baseline; gap: 8px 28px; flex-wrap: wrap; padding-block: 28px; }
.nav-name { font: 600 19px/1 var(--display); letter-spacing: -.01em; color: var(--ink); margin-right: auto; }
.nav nav { display: flex; flex-wrap: wrap; gap: 6px 24px; }
.nav nav a, .theme { font: 400 15px/1 var(--text); color: var(--ink2); min-height: 44px; display: inline-flex; align-items: center; }
.nav nav a:hover, .nav nav a[aria-current="page"], .theme:hover { color: var(--ink); }
.nav a { text-decoration: none; }
.theme { background: none; border: 0; padding: 0; cursor: pointer; }
```
The current page is marked by `--ink` against `--ink2` only. No underline, no pill, no dot. On phones the links wrap to a second row under the name. No hamburger menu.

### 6.2 Theme toggle
A text button that names the theme it switches to ("Light" while dark, "Dark" while light). No sun or moon icon. No transition on switch.

```html
<script>/* inline in <head>, before CSS */
(function(){var t;try{t=localStorage.getItem("theme")}catch(e){}
document.documentElement.dataset.theme=(t==="light")?"light":"dark"})();</script>
```
Default is dark for everyone, including visitors whose OS is set to light. A stored choice wins. Set `<meta name="theme-color">` to `#141413` or `#FFFFFF` on switch.

### 6.3 Home
Left-aligned. Two columns from 735 px: text 1fr, photo 240 px on the right, top-aligned. On phones the photo goes first at 160 px wide.

```html
<section class="home wrap">
  <div class="home-text">
    <h1 class="t-page">Achal Patel</h1>
    <p class="t-lede">Robotics engineer. <b>I build robots that learn from their own data</b>, from a bimanual manipulator to a wheel-legged rover.</p>
    <p>Two or three sentences: where he studied, what he is doing now, what he is applying for.</p>
    <p class="links"><a href="mailto:...">Email</a><a href="/cv/">CV</a><a href="...">GitHub</a><a href="...">LinkedIn</a><a href="...">Scholar</a></p>
  </div>
  <figure class="portrait" data-frames="5">
    <img src="/img/portrait.avif" width="480" height="600" alt="Achal Patel" fetchpriority="high">
  </figure>
</section>
```
```css
.home { display: grid; gap: 32px; padding-block: 24px var(--sec); }
@media (min-width: 735px) { .home { grid-template-columns: minmax(0, 1fr) 240px; gap: 64px; align-items: start; } }
.home .t-lede { margin: 20px 0 0; max-width: 34em; color: var(--ink2); }
.home p { max-width: 38em; color: var(--ink2); }
.links { display: flex; flex-wrap: wrap; gap: 4px 22px; margin-top: 24px; }
.links a { color: var(--ink); text-decoration: none; font-size: 15px; min-height: 44px; display: inline-flex; align-items: center; }
.links a:hover { color: var(--ink2); }
```
The link row is plain words. No icons, no separators, no accent.
Below the hero, in this order: "Selected work" (four project rows, see 6.5, then a text link "All projects"), "Updates" (five dated one-line entries, mono date on the left, on a `--band` section). Nothing else on home.

### 6.4 Profile photo flicker
Portrait 4:5, `border-radius: 14px`, no ring, no border. One sprite image holds the extra frames side by side (5 frames, 480 x 600 each, WebP, under 120 KB total). Hard cuts, no fades.

```css
.portrait { position: relative; margin: 0; aspect-ratio: 4/5; border-radius: var(--r-media); overflow: hidden; background: var(--band); }
.portrait img { display: block; width: 100%; height: 100%; object-fit: cover; }
.portrait::after { content: ""; position: absolute; inset: 0; background: var(--sprite) 0 0 / 500% 100%; opacity: 0; }
.portrait.go::after { opacity: 1; animation: flick .9s steps(5, jump-none) 1 forwards; }
@keyframes flick { from { background-position: 0 0 } to { background-position: 100% 0 } }
@media (prefers-reduced-motion: reduce) { .portrait.go::after { animation: none; opacity: 0; } }
```
```js
const p = document.querySelector(".portrait");
let ready = false;
const start = () => {
  if (!ready) { const i = new Image(); i.onload = () => { p.style.setProperty("--sprite", `url(${i.src})`); ready = true; run(); }; i.src = "/img/portrait-frames.webp"; }
  else run();
};
const run = () => { p.classList.remove("go"); void p.offsetWidth; p.classList.add("go"); };
p.addEventListener("pointerenter", start);
p.addEventListener("animationend", () => p.classList.remove("go"));
```
The sprite is fetched on first hover or tap, never on page load. One pass of 0.9 s then back to the main photo. No scale, no tilt, no glow, no cursor effect.

### 6.5 Project list row
One pattern for home and the projects page. Thumbnail left, text right. No card, no border, no background, no hover lift.

```html
<article class="row">
  <a class="row-media" href="/projects/dream-arena/" tabindex="-1" aria-hidden="true">
    <img src="..." width="560" height="350" alt="" loading="lazy" decoding="async">
  </a>
  <div>
    <p class="t-meta">2026 · COMP 765, McGill</p>
    <h3 class="t-sub"><a href="/projects/dream-arena/">Dream Arena</a></h3>
    <p>A video world model trained from scratch on ten hours of robot data. <b>A frozen policy completes its task inside the dream.</b></p>
    <p class="row-links"><a href="...">Report</a><a href="...">Site</a><a href="...">Code</a></p>
  </div>
</article>
```
```css
.row { display: grid; gap: 16px; margin-top: 48px; }
@media (min-width: 735px) { .row { grid-template-columns: 280px minmax(0, 1fr); gap: 36px; align-items: start; } }
.row-media img { display: block; width: 100%; height: auto; aspect-ratio: 16/10; object-fit: cover; border-radius: var(--r-media); background: var(--band); }
.row .t-meta { margin: 0 0 6px; color: var(--ink3); }
.row h3 { margin: 0; } .row h3 a { color: var(--ink); text-decoration: none; }
.row h3 a:hover { color: var(--ink2); }
.row p { margin: 8px 0 0; color: var(--ink2); max-width: 36em; }
.row p b { font-weight: 400; color: var(--ink); }
.row-links { display: flex; gap: 20px; font-size: 15px; }
.row-links a { color: var(--ink); text-decoration: none; } .row-links a:hover { color: var(--ink2); }
```
Hover on a row changes the title colour only. The thumbnail does not zoom, dim or play.
Projects page: one list, newest first, grouped under plain h2 headings ("Research", "Course projects", "Earlier work"). No filter buttons, no tag chips, no search.
Technology is written as a sentence fragment in the meta line or the detail page ("ROS 2, Isaac Sim, PyTorch"), never as pills.

### 6.6 Project detail page
Order: title block, hero media, lede paragraph, then sections of prose with figures. The page reads like a short paper.

```html
<article class="project">
  <header class="wrap p-head">
    <p class="t-meta">COMP 765 · McGill University · Fall 2026</p>
    <h1 class="t-title">Dream Arena</h1>
    <p class="t-lede">Evaluating robot policies inside a small video world model trained from scratch.</p>
    <dl class="facts">
      <div><dt>Role</dt><dd>Sole author</dd></div>
      <div><dt>When</dt><dd>Sep to Dec 2026</dd></div>
      <div><dt>With</dt><dd>Mimic bimanual robot, X-VLA</dd></div>
      <div><dt>Built with</dt><dd>PyTorch, LeRobot</dd></div>
    </dl>
    <p class="btns"><a class="btn primary" href="...">Report (PDF)</a><a class="btn" href="...">Code</a><a class="btn" href="...">Project site</a></p>
  </header>
  <figure class="wrap media">...</figure>
  <div class="wrap"><div class="prose">...</div></div>
</article>
```
```css
.p-head { padding-block: 32px 48px; }
.p-head .t-meta { color: var(--ink3); margin: 0 0 14px; }
.p-head .t-lede { color: var(--ink2); margin: 16px 0 0; max-width: 30em; }
.facts { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 20px 32px; margin: 36px 0 0; max-width: var(--mid); }
@media (min-width: 735px) { .facts { grid-template-columns: repeat(4, minmax(0, 1fr)); } }
.facts dt { font-size: 13px; color: var(--ink3); } .facts dd { margin: 4px 0 0; font-size: 15px; color: var(--ink); }
.prose { max-width: var(--copy); }
.prose h2 { font: 600 26px/1.14 var(--display); letter-spacing: -.01em; margin: 72px 0 16px; }
.prose h3 { font: 600 19px/1.24 var(--display); margin: 40px 0 10px; }
.prose p { color: var(--ink); line-height: 1.6; margin: 0 0 1em; }
.prose a { color: var(--accent); text-decoration: none; } .prose a:hover { text-decoration: underline; text-underline-offset: 3px; }
.prose ul { padding-left: 1.1em; } .prose li { margin: .35em 0; } .prose li::marker { color: var(--ink3); }
figure.media { margin-block: 48px; }
figure.media img, figure.media video { display: block; width: 100%; height: auto; border-radius: var(--r-media); background: var(--band); }
figure.media.mid { max-width: var(--mid); } figure.media.copy { max-width: var(--copy); }
figcaption { margin-top: 12px; font-size: 14px; line-height: 1.5; color: var(--ink2); max-width: var(--copy); }
figcaption b { font-weight: 600; color: var(--ink); }
.pair { display: grid; gap: 20px; } @media (min-width: 735px) { .pair { grid-template-columns: 1fr 1fr; } }
```
- The facts block has no borders and no boxes. Four items at most.
- Headings inside prose have no rule under them, no number badge, no icon, no anchor "#" mark.
- Captions start with "Figure 1." in `<b>`, then what it is, then what to notice. Not italic.
- Figures drawn on a dark card (his report style) sit directly on the page. In light theme they keep their own dark card, corners 14 px. Do not invert figures.
- Results may use one "numbers line": up to three numbers, each `.t-num` in `--ink` with a 15 px `--ink2` label under it, in a plain grid with a 48 px column gap. No boxes, no tiles, no count-up.
- Data tables: `border-collapse: collapse`, 1 px `--hair` rule above each body row, header 13 px `--ink3` weight 400, numbers right-aligned with `tabular-nums`, the winning value `--ink` weight 600 and the rest `--ink2`. Wide tables scroll sideways inside their own wrapper.
- Code and BibTeX: `--band` background, radius 14 px, padding 20 px 24 px, mono 13 px / 1.65, horizontal scroll.
- End of page: a plain text link to the next project and to "All projects". No "related projects" card grid.

### 6.7 Media label chips
For provenance on videos and images ("Real robot", "Simulation", "2x"), as in the CRAWLR film and Dream Arena.

```css
.chip { position: absolute; left: 10px; top: 10px; font: 500 12px/1 var(--text); padding: 5px 7px; border-radius: var(--r-chip); background: rgba(20,20,19,.78); color: #EDEBE6; pointer-events: none; }
.chip.speed { left: auto; right: 10px; font-family: var(--mono); font-weight: 400; }
```
Chips exist only on top of media. Never in text, lists or headers. Same colours in both themes.

### 6.8 Experience and education timeline
A two-column list. No vertical line, no dots, no logos, no cards.

```html
<section class="wrap">
  <h2 class="t-sec">Experience</h2>
  <ol class="tl">
    <li>
      <p class="t-meta">May 2025 to Aug 2025</p>
      <div>
        <h3>Robotics intern</h3>
        <p class="tl-org">Concordia University Aerospace Robotics Lab · Montreal</p>
        <p>One to three sentences. <b>The result with its number goes in ink.</b></p>
        <p class="row-links"><a href="/projects/crawlr/">CRAWLR project</a></p>
      </div>
    </li>
  </ol>
</section>
```
```css
.tl { list-style: none; margin: 28px 0 0; padding: 0; max-width: var(--mid); }
.tl li { display: grid; gap: 6px; margin-top: 40px; }
@media (min-width: 735px) { .tl li { grid-template-columns: 200px minmax(0, 1fr); gap: 36px; } }
.tl .t-meta { margin: 3px 0 0; color: var(--ink3); }
.tl h3 { font: 600 19px/1.24 var(--display); letter-spacing: -.01em; margin: 0; }
.tl-org { margin: 4px 0 0; color: var(--ink2); }
.tl p { margin: 8px 0 0; color: var(--ink2); max-width: 36em; } .tl p b { font-weight: 400; color: var(--ink); }
```
The Activities page (extracurricular and volunteering) uses the same `.tl` pattern, with one optional photo row (`.pair`) per entry.

### 6.9 CV page
An HTML CV built from the same `.tl` pattern, with one primary button at the top.

```html
<header class="wrap p-head">
  <h1 class="t-page">CV</h1>
  <p class="btns"><a class="btn primary" href="/Achal_Patel_CV.pdf" download>Download PDF</a></p>
</header>
```
Sections in order: Education, Experience, Projects (titles linking to detail pages), Publications, Skills (three plain sentences, not bars or pills), Awards. No embedded PDF viewer, no skill meters, no percentages.
A print stylesheet forces the light tokens and hides the nav and footer.

### 6.10 Video page ("Hands on")
A page of clips of Achal with robots. Title, one sentence, then a grid.

```html
<section class="wrap">
  <h1 class="t-page">Hands on</h1>
  <p class="t-lede">Robots I have built, driven or taught. <b>All footage is real unless tagged.</b></p>
  <div class="vgrid">
    <figure class="clip">
      <div class="clip-media">
        <video preload="none" playsinline controls poster="..." width="1280" height="720"><source src="..." type="video/mp4"></video>
        <span class="chip">Real robot</span>
      </div>
      <figcaption><b>Teleoperating the Kinova mobile manipulator.</b> Capstone, Concordia. <span class="t-meta">2026 · 0:42</span></figcaption>
    </figure>
  </div>
</section>
```
```css
.vgrid { display: grid; gap: 48px 28px; margin-top: 56px; }
@media (min-width: 735px) { .vgrid { grid-template-columns: 1fr 1fr; } }
.vgrid .clip:first-child { grid-column: 1 / -1; }
.clip { margin: 0; } .clip-media { position: relative; border-radius: var(--r-media); overflow: hidden; background: var(--band); }
.clip video { display: block; width: 100%; height: auto; aspect-ratio: 16/9; object-fit: cover; }
```
The first clip is full width, the rest two per row, one per row on phones. Native controls. Nothing plays until pressed, except the first clip which may loop muted while at least half on screen. No lightbox, no carousel, no masonry.

Name options for this page, in order of preference:
1. **Hands on** (recommended: short, says what it is, does not brag).
2. **In motion**.
3. **Lab reel**.

### 6.11 About page
Prose column (680 px), first person, one or two photos as `figure.media.copy`. Sections: who he is, what he wants to work on, the startup and capstone story in brief with links, contact. No "values" grid, no skills icons, no quote block.

### 6.12 Buttons
One shape. Grey by default, at most one inverse button per page. Never accent.

```css
.btns { display: flex; flex-wrap: wrap; gap: 10px; margin: 32px 0 0; }
.btn { display: inline-flex; align-items: center; height: 44px; padding: 0 18px; border-radius: var(--r-ctl); background: var(--fill); color: var(--ink); font: 500 15px/1 var(--text); text-decoration: none; border: 0; }
.btn:hover { background: var(--hair); }
.btn.primary { background: var(--inverse-bg); color: var(--inverse-ink); }
.btn.primary:hover { opacity: .88; }
```
No arrows, no icons inside buttons, no outline variant, no full-round pill.

### 6.13 Links
- In prose and captions: `--accent`, no underline at rest, underline on hover with `text-underline-offset: 3px`.
- Everywhere else (nav, titles, link rows, footer): `--ink` or `--ink2`, no underline, colour shift on hover.
- External links get no icon. PDF links say "(PDF)" in the text.
- `:focus-visible { outline: 2px solid var(--accent); outline-offset: 3px; border-radius: 4px; }`

### 6.14 Footer
One line, `--ink3`, 12 px, 72 px above and 40 px below. No border, no background, no columns.

```html
<footer class="wrap foot"><p>Achal Patel · Montreal · <a href="mailto:...">email</a> · <a href="ARCHIVE_URL">2025 version of this site</a></p><p>Updated December 2026</p></footer>
```
```css
.foot { display: flex; flex-wrap: wrap; justify-content: space-between; gap: 8px 24px; padding-block: 72px 40px; font-size: 12px; color: var(--ink3); }
.foot p { margin: 0; } .foot a { color: var(--ink2); text-decoration: none; } .foot a:hover { color: var(--ink); }
```
The link to the archived old site lives here (ARCHIVE_URL is a placeholder until the archive location is decided). No "Built with", no "Made with love", no back-to-top button, no social icon row.

## 7. Motion

Allowed, and nothing else:
1. Colour or background change on hover and focus: `transition: color .15s, background-color .15s`.
2. The portrait flicker (6.4): one 0.9 s pass of hard cuts.
3. Video playback itself, and a 0.25 s opacity dip at the loop seam of a clip that does not loop cleanly.
4. Native `<details>` open and close, with no added animation.

Not allowed: scroll reveal or fade-in on scroll, parallax, sticky scroll scenes, smooth scrolling, page or view transitions, count-up numbers, typewriter text, cursor followers, magnetic buttons, tilt, marquee, loading screens, skeleton shimmer, hover zoom on images, animated gradients, particles, canvas backgrounds, sound.

`@media (prefers-reduced-motion: reduce)`: no flicker, no autoplay (posters only), transitions set to none.
No GSAP, no Lenis, no Three.js, no animation library of any kind.

## 8. Media

Images
- AVIF with a WebP fallback through `<picture>`, or Astro's image component. Explicit `width` and `height` on every image.
- `loading="lazy" decoding="async"` on everything except the home portrait and a project's hero image, which get `fetchpriority="high"`.
- Thumbnails 560 px wide (served at 280), hero media 2240 px wide at most with `srcset` at 800, 1280, 2240.
- Size limits: thumbnail 40 KB, content image 200 KB, hero 300 KB.
- Rounded 14 px, placeholder colour `--band`. No border, no shadow, no caption overlay.

Video
- H.264 MP4, `+faststart`, no audio track on loops. Loops: 720p, under 4 MB, under 15 s. Long clips: 1080p, under 25 MB, native controls.
- Every video has a `poster` (JPEG or WebP under 80 KB) and `preload="none"`.
- Loops carry `muted loop playsinline` and no `autoplay` attribute. One shared script plays a loop while at least half of it is on screen and pauses it otherwise:

```js
const still = matchMedia("(prefers-reduced-motion: reduce)").matches;
const io = new IntersectionObserver(es => es.forEach(e => {
  const v = e.target;
  if (e.intersectionRatio >= .5 && !still && !v.dataset.paused) v.play().catch(() => {}); else v.pause();
}), { threshold: [0, .5] });
document.querySelectorAll("video[data-loop]").forEach(v => io.observe(v));
```
- At most one looping video visible in any viewport. Home has no video at all.
- A loop longer than 5 s gets a round 44 px pause button in the bottom right (`--fill` at 86% opacity, ink glyph).
- No YouTube or Vimeo iframes on first paint. A long external video is a poster image with a play button that links out, or swaps in the iframe on click.
- No background video behind text anywhere. The old home background video becomes the first clip on the Hands on page.

## 9. Copy rules

1. No em dashes anywhere, in copy, captions, alt text, titles or meta tags. Use a full stop, a comma or "to".
2. Do not type an en dash either. Write ranges with "to" ("15 to 20 s", "2024 to 2026").
3. Headings are short and plain, sentence case, three to six words. A full stop is allowed after a claim ("Trained in imagination."). No colon-subtitle headings, no questions, no title case, no emoji.
4. Section names are nouns: "Selected work", "Updates", "Experience", "Education". Never "My Journey", "What I Do", "Let's Connect", "Get in Touch".
5. Numbers first, each with its condition and its baseline: "15.2 deployments against 41.0 for random", "9 of 9 runs on a 10 degree slope".
6. Digits for all numbers in results. Units with a space ("101 cm", "3 h").
7. First person singular in bios and project writeups ("I trained", "we" only when there was a team, and then name the team once).
8. Explain a term the first time or do not use it.
9. Banned words: passionate, innovative, cutting-edge, leverage, seamless, robust, delve, journey, showcase, crafted, elevate, unlock, empower, "at the intersection of", "I thrive", "driven by curiosity".
10. No taglines or mottos. The home lede says what he does and what he has built.
11. Separator in meta lines is a middle dot with spaces (" · "), as in his own sites. At most three items per meta line.
12. Dates: "Sep 2024 to Apr 2026" in timelines, year only in project lists.
13. Link text names the target: "Report (PDF)", "Code", "Project site". Never "Learn more", "Click here", "View project", "Read more" with an arrow.
14. Caveats are stated, in a caption or a 12 px note. Simulated results are tagged "Simulation".
15. Alt text describes the content in one sentence. Decorative thumbnails use `alt=""`.
16. No exclamation marks. No rhetorical questions. No sentence that starts with "Welcome".

## 10. Pages

| Path | Nav label | Contents |
| --- | --- | --- |
| `/` | Achal Patel | Name, lede, bio, link row, portrait. Selected work (4 rows). Updates (5 lines). |
| `/projects/` | Projects | All project rows, newest first, under plain group headings. |
| `/projects/<slug>/` | none | Detail page per 6.6. |
| `/experience/` | Experience | Experience, then Education, per 6.8. |
| `/activities/` | Activities | Extracurricular and volunteering, per 6.8. |
| `/hands-on/` | Hands on | Video grid per 6.10. |
| `/about/` | About | Prose per 6.11. |
| `/cv/` | CV | HTML CV and PDF download per 6.9. |

Head on every page: one inline theme script, one CSS file, two font preloads, a text favicon (SVG, initials in `--ink` on `--page`, no accent dot), Open Graph title, description and one static image. No analytics script on first build.

## 11. Performance budget

- No client framework. Astro components render to HTML. Total JS under 10 KB uncompressed: theme toggle, portrait flicker, video observer.
- One CSS file under 25 KB uncompressed. No utility-class framework, no CSS-in-JS, no icon font.
- Fonts: three woff2 files (Inter variable latin, Inter Tight 600, JetBrains Mono 400), under 150 KB in total, self-hosted. Mono is not preloaded.
- Home page under 400 KB transferred on first load, with the portrait as the only image above the fold.
- No third-party requests on first paint.
- Lighthouse on a throttled mobile profile: Performance 95 or more, CLS 0, LCP under 1.5 s.
- Works with JavaScript off: all content visible, theme stays dark, videos show posters with native controls where present.

## 12. AI-slop checklist

Each item is checkable in the built site. Any hit is a fail.

1. An em dash anywhere in rendered text, alt text, titles or meta tags.
2. Gradient text (`background-clip: text`) or any `linear-gradient` or `radial-gradient` in site CSS.
3. Glow, neon or coloured `box-shadow`, or any `text-shadow`.
4. Any `box-shadow` at all on cards, buttons, images or nav.
5. `backdrop-filter` or a translucent "glass" panel.
6. A section divider: `<hr>`, or `border-top` / `border-bottom` between sections or under headings.
7. A decorative underline or coloured bar under or beside a heading (including `::after` bars).
8. A vertical accent bar on the left of a card, quote or list item (`border-left` in a colour).
9. Nav shown as tabs or pills, or the active nav item marked with an underline, dot or background.
10. Accent colour on any button, nav item, heading, icon, border, tag or background.
11. More than four accent-coloured elements in one viewport, outside figures and videos.
12. A second accent hue anywhere in site chrome (purple, blue, teal, pink, green).
13. Pill badges for technologies, categories or statuses outside of media chips.
14. A grid of cards each with an icon, a title and two lines of text ("features" layout).
15. Emoji anywhere, including the footer and page titles.
16. Icons in front of headings, list items, link rows or buttons. Social icon rows.
17. Skill bars, percentage rings, star ratings or a "tech stack" logo wall.
18. A timeline drawn as a vertical line with dots or alternating left and right cards.
19. Centred hero with a tagline and two call-to-action buttons.
20. Uppercase, letter-spaced eyebrow labels above headings.
21. Section headings such as "About Me", "My Journey", "What I Do", "Featured Projects", "Let's Connect", "Get in Touch".
22. Any banned word from 9.9.
23. Scroll-triggered fade, slide or scale on any element.
24. Parallax, sticky scroll scenes, smooth-scroll hijacking or a custom cursor.
25. Count-up numbers, typewriter or scramble text effects.
26. Hover lift, scale or tilt on cards, rows or images (`transform` on `:hover`).
27. Image zoom inside a rounded frame on hover.
28. A loading screen, intro animation or skeleton shimmer.
29. A background video, particle field, grid pattern, noise texture, blob or canvas behind content.
30. A sticky or floating header, a "back to top" button, or a scroll progress bar.
31. A hamburger menu on phones.
32. A sun or moon icon for the theme toggle, or an animated theme transition.
33. Circular avatar with a ring or border around it.
34. More than three font weights, any uppercase transform, or justified text.
35. Radii other than 14, 10 and 4 px (pause button circle excepted), or full-round pill buttons.
36. Link text "Learn more", "Read more", "View project" or any arrow glyph in a link or button.
37. A "Built with" or "Designed by" footer line, or a multi-column footer.
38. A testimonial, quote block, "fun facts" strip or stats banner on the home page.
39. A filter bar, tag cloud or search box on the projects page.
40. A video that autoplays outside the viewport, lacks a poster, or has `preload` other than `none`.
41. An image without `width` and `height`, or any measurable layout shift on load.
42. A request to a third-party host on first paint (fonts, analytics, embeds).
43. An animation library or client framework runtime in the bundle.
44. A colour value in site CSS that is not one of the tokens in section 2.
45. Light theme that is an afterthought: unreadable greys, dark-only images with harsh edges, or a flash of the wrong theme on load.
46. Content that is hidden until JavaScript runs.
47. Colon-subtitle headings ("Dream Arena: A New Way to...") written by the builder, title case headings, or headings that end in a question mark.
48. Three items forced into every list, or every project summarised with the same sentence shape.

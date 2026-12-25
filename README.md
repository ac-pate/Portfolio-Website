# portfolio-v2

Personal site of Achal Patel. A static site built with Astro: every page is plain HTML, one CSS file, and about 1 KB of inline script (theme toggle, portrait hover, video play-in-view). The 2025 site is kept in the `Portfolio-Website` repository under the tag `v1-archive`.

## Run it

Needs Node 22 or newer and, for the media step only, `ffmpeg` on PATH.

```
npm install
npm run dev        # http://localhost:4321, reloads on save
npm run build      # writes the finished site to dist/
npm run preview    # serves dist/ to check the real build
```

## Where things are

| Path | What it is |
| --- | --- |
| `src/content/projects/*.md` | One file per project. Frontmatter on top, writeup below |
| `src/content/jobs`, `education`, `extracurricular`, `volunteer` | Experience and activities, same idea |
| `src/content.config.ts` | The list of frontmatter fields each kind of entry may have |
| `src/data/updates.json` | The dated lines on the home page |
| `src/data/hands-on.json` | The clips on the Hands on page, in order |
| `src/site.ts` | Name, email, links, nav items, date helpers |
| `src/pages/` | One file per page. `index.astro` (home), `about.astro` and `cv.astro` hold their own text |
| `src/layouts/Base.astro` | Head tags, nav and footer shared by every page |
| `src/components/` | `ProjectRow` (list row), `Entry` (detail page), `Figure`, `LoopVideos` |
| `src/styles/global.css` | All styling. Colours and sizes are the variables at the top |
| `tools/media.mjs` | Converts original photos and videos into small web files |
| `tools/portrait.mjs` | Builds the home portrait and its hover frames |
| `notes/` | Style brief, inventory of the old site, review and verification reports |

## Common edits

**Add a project.** Copy an existing file in `src/content/projects/`, change the frontmatter and text. `order` sets its place in the list (1 to 9 appear with a thumbnail under "Research and graduate coursework", the first 4 also on the home page). `hero` is the big image or clip on its page, `thumb` the list thumbnail; both are media keys, or `none`.

**Add an image or video.** Originals stay outside the repo. Add a line to `tools/media-extra.json`:

```
{ "key": "/myproject/demo.mp4", "src": "D:/path/to/original.mp4", "mute": true, "start": 12, "duration": 30 }
```

then run `node tools/media.mjs`. It writes the small file to `public/media/` and records it in `src/data/media.json`. Use the key in markdown as `![what it shows](/myproject/demo.mp4)` or in frontmatter. A paragraph that starts with `Figure 1.` directly under it becomes the caption. Options: `mute`, `start`, `duration`, `maxHeight` (default 720), `crf` (default 27, lower is sharper and larger), `poster` (seconds into the clip for the still frame).

**Change colours.** Edit the two token blocks at the top of `src/styles/global.css` (dark is the default theme). `--accent` is only used for links inside text.

**Change the hover photos.** Edit `FRAMES` in `tools/portrait.mjs`, run `node tools/portrait.mjs`, and set `FRAMES` in `src/pages/index.astro` to the same count.

**Footer link to the old site.** Set `archiveUrl` in `src/site.ts` once the old site has its own address.

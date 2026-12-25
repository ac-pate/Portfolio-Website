# Critique of the first build

Reviewed 2026-12-25 against notes/style-brief.md. Method: rendered every listed page with Edge headless at 1440 and 390 px, dark and light (screenshots in D:\ClaudeTemp\claude\s\959315674182\scratchpad\critique\), read the built text of each page, and grepped dist CSS and HTML for the mechanical rules. Hover and focus states were checked on the portrait only. Lighthouse was not run.

## Verdict

The build obeys the brief almost to the letter and it passes the mechanical slop test: no gradients, shadows, dividers, pills, icons, em dashes, third-party requests or scroll effects. The three new research pages (Dream Arena, CADENCE, FleetDeck) read like short papers and are the best thing on the site.

It is not finished, for four reasons:

1. Media is handled carelessly. Portrait videos sit in letterboxed 16:9 boxes, white plots glare as thumbnails on a dark page, a 1200 px tall phone video sits mid-article, and UI screenshots are used as hero images.
2. The older half of the site (9 project pages, the job page, the activity pages) is still the old site's content: bullet fragments, "What I learned" sections and several sentences that read as generated.
3. The page is lopsided at desktop width. Everything hugs the left 680 to 920 px while the nav spans 1120 px, so the right third of every detail page is empty from top to bottom.
4. For a graduate application the strongest facts are buried. The home page does not name a single lab, supervisor or result above the fold, and there is no publications entry even though the CRAWLR journal article exists.

It does not look AI-generated. It does look a little like a template with the content poured in. The fixes below are mostly about curation.

## The three deliberate departures

| Departure | Verdict |
| --- | --- |
| Portrait cycles 9 frames at 0.2 s for as long as it is hovered | Right. It matches what Achal asked for, costs nothing (one CSS `steps()` animation) and stops on leave. Two changes: the sprite is 239 KB, twice the brief's limit, so re-encode to under 120 KB (quality 60, or 7 frames). And touch devices get nothing, which is fine, but then do not fetch the sprite on `pointerenter` from a touch pointer (`if (e.pointerType !== "mouse") return`). |
| Detail pages end with a grid of leftover gallery images | Wrong as built. The images have `alt=""`, no captions, and on the new pages they repeat figures already shown (Dream Arena ends with a thumbnail of its own Figure 2, CADENCE with a crop of its Figure 1, FleetDeck with its Figure 2). A paper does not end with unlabelled leftovers. Keep the grid only where the images are photos not already on the page, give each a one-line caption or real alt text, put a plain `h2` "More photos" above it, and cap it at 6. Remove it from Dream Arena, CADENCE and FleetDeck. |
| CV page generated from content plus a PDF button | Right in principle. Wrong in proportion: "Selected projects" lists 10 projects with full descriptions and repeats the Projects page. Details in D-12. |

## Checklist, item by item

Evidence is from `dist/_astro/about.D6STdE_v.css` (11 KB, the only stylesheet) and `dist/**/*.html`.

| # | Item | Result | Evidence |
| --- | --- | --- | --- |
| 1 | Em dash in rendered text | Pass | 0 hits in dist. Note `src/content/homepage/index.md` and `src/content/about/index.md` still contain em dashes in unused legacy fields; delete those fields so they cannot leak. |
| 2 | Gradients | Pass | 0 hits |
| 3 | Glow, text-shadow | Pass | 0 hits |
| 4 | Any box-shadow | Pass | 0 hits |
| 5 | backdrop-filter | Pass | 0 hits |
| 6 | Section dividers | Pass | only `border-top` is on `td` |
| 7 | Underline or bar on headings | Pass | |
| 8 | Vertical accent bar | Pass | |
| 9 | Nav as tabs, active underline | Pass | active item is ink against grey |
| 10 | Accent on buttons, nav, headings | Pass | |
| 11 | More than 4 accent elements per viewport | **Fail** | Home "Updates" shows 5 accent links in one viewport. About shows 5 in its first viewport and 12 on the page. |
| 12 | Second accent hue in chrome | Pass | |
| 13 | Pill badges | Pass | tags became text. They still read as tags, see D-7. |
| 14 | Icon card grid | Pass | |
| 15 | Emoji | Pass | |
| 16 | Icons on headings, links, buttons | Pass | |
| 17 | Skill bars, logo wall | Pass | |
| 18 | Line-and-dot timeline | Pass | |
| 19 | Centred hero with CTAs | Pass | |
| 20 | Uppercase eyebrows | Pass | no `text-transform` |
| 21 | Filler section names | **Fail** | "What I learned" on 5 pages, "My role" on 3, "Outcome" on 3, "Technical details" on 1, all in older content. |
| 22 | Banned words | **Fail** (spirit) | No listed word appears, but: "deep understanding", "Most importantly", "fundamentally different", "completely different", and "from scratch" 25 times across the site. |
| 23 | Scroll reveal | Pass | |
| 24 | Parallax, custom cursor | Pass | |
| 25 | Count-up, typewriter | Pass | |
| 26 | Hover transform | Pass | no `transform` in CSS |
| 27 | Hover image zoom | Pass | |
| 28 | Loading screen | Pass | |
| 29 | Background video or texture | Pass | |
| 30 | Sticky header, back to top | Pass | |
| 31 | Hamburger | Pass | but the phone nav is 240 px tall, see D-3 |
| 32 | Sun or moon icon | Pass | |
| 33 | Circular avatar with ring | Pass | |
| 34 | More than 3 weights, uppercase, justified | Pass | 400, 500, 600 |
| 35 | Radii other than 14, 10, 4 | Pass | |
| 36 | "Learn more" or arrows | Pass | |
| 37 | "Built with" footer | Pass | |
| 38 | Testimonials, stats banner | Pass | |
| 39 | Filter bar, tag cloud | Pass | |
| 40 | Video autoplay, poster, preload | Pass | every `<video>` has a poster and `preload="none"`, none has `autoplay` |
| 41 | Images without width and height | Pass | 120 of 120 have both. Separate problem: 25 images have no `alt` attribute at all (hero figures) and 76 have `alt=""` (all gallery and thumbnail images). |
| 42 | Third-party requests on first paint | Pass | none observed on any page in 4 passes |
| 43 | Animation library or framework runtime | Pass | no external script files in dist |
| 44 | Colours outside the tokens | Pass | only tokens plus the chip background |
| 45 | Light theme an afterthought | **Partial fail** | Type and greys are good. White-background thumbnails and figures lose their edges on the white page (CADENCE, EKF, linear systems, RNA, hovercraft thumbnails). |
| 46 | Content hidden until JS | Pass | |
| 47 | Colon-subtitle or title-case headings | Pass | |
| 48 | Forced threes, repeated sentence shape | **Fail** | Three "Dec 2026" updates open "Finished", "Published the", "Published a". Activities rows repeat the placing in the sub-line and again as the first words of the sentence. Many old-page bullets are 3 or 4 noun fragments in the same shape. |

Also against the brief, not on the checklist:
- Home lists 7 updates, the brief says 5.
- Sprite 239 KB against a 120 KB limit. `dist` is 85 MB, with five hands-on clips at 5.7 to 6.4 MB against the 4 MB loop limit (acceptable for click-to-play clips, but re-encode if easy) and a 15 MB report PDF.
- CV skills labels are set in mono. The brief reserves mono for dates, numbers and code.
- No archive link in the footer yet (`archiveUrl` empty). Expected, listed so it is not forgotten.

## Fix list

Severity: **must** = visible defect or contradicts Achal's brief, **should** = clearly better, **nit** = polish.

### A. Design system

**D-1. must. All detail pages. Right third of the page is empty.**
Prose is 680 px, hero is 920 px, nav is 1120 px, all sharing a left edge. At 1440 the content reads as a strip down the left side. Fix with a two-column title block and wider media, not by centring text.
```css
@media (min-width: 1069px) {
  .p-head { display: grid; grid-template-columns: minmax(0, 1fr) 240px; column-gap: 64px; align-items: start; }
  .p-head > * { grid-column: 1; }
  .p-head .facts { grid-column: 2; grid-row: 1 / span 4; grid-template-columns: 1fr; gap: 18px; margin: 8px 0 0; }
}
```
In `Entry.astro` give landscape hero media `size="wide"` (no max-width, full 1120) and keep `mid` only for images narrower than 1600 px. In `.prose`, let figures break out: `.prose figure.media, .prose .table-scroll { width: min(var(--mid), 100vw - 2 * var(--gut)); max-width: none; }` so figures are 920 while text stays 680. This is how the brief described figures ("break out to 920 or 1120") and it was not built.

**D-2. must. Site-wide. Small headings are tracked too tight at 1x.**
At 19 px in Inter Tight 600 with `letter-spacing: -.01em`, "intern" renders as "intem" and "corner" as "comer" on a standard-density screen (see Experience, CV, project rows). Inter Tight is already condensed; the negative tracking was meant for 40 px and up.
```css
.t-sub, .tl h3, .prose h3, .nav-name { letter-spacing: 0; }
.t-sec, .prose h2 { letter-spacing: -.005em; }
```
Keep -.015em on `.t-page` and -.012em on `.t-title`.

**D-3. must. Phones. Nav takes 240 px before any content.**
Links wrap to two rows and "Light" drops to a third row alone.
```css
@media (max-width: 734px) {
  .nav { padding-block: 16px 8px; gap: 0 20px; }
  .nav-name { order: 1; } .theme { order: 2; } .nav nav { order: 3; width: 100%; gap: 0 20px; }
  .nav nav a, .theme { min-height: 40px; }
}
```
Result: name and toggle on row 1, links on rows 2 and 3, about 130 px in total.

**D-4. must. Lists and home. Figure thumbnails.**
A 1600 px architecture diagram or matplotlib plot scaled to 280 px is unreadable noise, and white ones glare on the dark page and vanish on the light page. Rule: a thumbnail is a photo or a video frame of the thing. Replace: Dream Arena (use a frame of the dream video), CADENCE (a frame of the 5-rule clip, dark background), EKF, linear systems, RNA folding, hovercraft (use the photo of the black hovercraft, not the CAD on white), 6-axis arm (use the blue render from its gallery), Black Copy Back with Vengeance (CAD screenshot with toolbar), smart lab (a chart on blue), Definitely Overkill (desktop screenshot). Where no photo exists, show no thumbnail and let the row be text only (see D-9). For images that must keep a white background, add in light theme only: `[data-theme="light"] .row-media img, [data-theme="light"] .prose img { outline: 1px solid var(--hair); outline-offset: -1px; }`. That is an edge on media, not a divider, and it is the one exception worth making.

**D-5. must. Hands on, and any portrait video. Letterboxing.**
9 of 15 clips are portrait and sit as a narrow strip inside a 16:9 box with dark bars either side. It looks like a bug. Give each clip its real shape and lay portrait clips out four across.
```css
.clip video { aspect-ratio: auto; object-fit: cover; height: auto; }
.vgrid { grid-template-columns: repeat(2, 1fr); }
@media (min-width: 735px) { .vgrid { grid-template-columns: repeat(4, 1fr); }
  .vgrid .clip.land { grid-column: span 2; } .vgrid .clip.port { grid-column: span 1; }
  .vgrid .clip:first-child { grid-column: 1 / -1; } }
```
Add class `land` or `port` from the width and height already in `media.json`, and order the JSON so portrait clips come in groups of 4 or 2. Same rule in prose: a portrait video or image inside `.prose` gets `max-width: 320px` (MIMIC Figure 4 is currently 680 px wide and about 1200 px tall, taller than the screen).

**D-6. must. Detail pages. Hero choice.**
Entry picks the first media item. That gives: a portrait phone video as the MIMIC hero (the flagship project opens with a 420 px strip beside 700 px of nothing), a white CAD screenshot with the Fusion toolbar for the arm, a two-window desktop screenshot for the CUARL job. Set heroes by hand: MIMIC = the landscape MOVO teleoperation clip or a landscape photo of the robot, with the task clip moved into "Result on the real robot"; arm = the blue render; CUARL = the photo of Achal driving CRAWLR (currently the leftover at the bottom); Robowars 2025 = fine.

**D-7. should. Detail pages. Facts block is leftover tag metadata.**
"Context: Research, Capstone", "Context: Academic", "Type: research" (lowercase enum on the CUARL page), and "Built with: Imitation Learning, VLA Models, Bimanual Manipulation, LeRobot, Teleoperation" are the old site's tags printed as text, Title Case and all. Replace with facts a reader wants: **When**, **Role** ("Co-lead, team of 6"), **With** (lab and supervisors), **Stack** (actual tools, sentence case: "LeRobot, PyTorch, ROS 2, ESP32"). Drop "Type". On the job page rename "Worked with" to "Stack" and add "Supervisor: Dr. Krzysztof Skonieczny".

**D-8. should. Accent budget on About and Updates.**
About: link only the first mention of each destination and only project and lab pages. Remove the links on Microchip Technology, IEEE Concordia, Quebec Engineering Competition, Canadian Engineering Competition and CV; keep CUARL, MIMIC, and the contact links. Updates: cut to 5 entries (D-10) so at most 4 links show.

**D-9. should. Projects page. 16 identical rows is monotonous and treats a sumo robot like the capstone.**
Keep full rows with thumbnails for "Research" and "Course projects" from 2026 (Dream Arena, MIMIC, FleetDeck, CADENCE). Render everything older as compact text rows using the `.tl` pattern (year in the left column, title, one sentence, no thumbnail, no link row unless there is a report). Rename groups: "Research and graduate coursework", "Undergraduate coursework", "Clubs and personal builds". The page drops from about 4500 px to about 2600 px and the hierarchy matches what matters.

**D-10. should. Home. Footer gap after the band.**
`.foot` has `margin-top: var(--sec)` plus 72 px padding, so 190 px of empty page follows the Updates band. Add `.band + .foot, main:has(> .band:last-child) + .foot { margin-top: 0; }`.

**D-11. should. Hands on captions run together.**
"Teleoperating the Kinova MOVO Both MOVO arms follow..." has no break between title and sentence. Put the title on its own line: `figcaption b { display: block; }` and move the mono year and duration to their own line in `--ink3`. On phones the mono meta currently wraps mid-item ("2026 ·" then "0:30"); `white-space: nowrap` on that span.

**D-12. should. CV page.**
- "Selected projects": 5 entries, title and year only, each one line, linking to the project page. Not 10 with paragraphs.
- Remove the awards sentence from the Education entry; the Awards section already has it. Put there instead: "Graduate courses taken at McGill in Fall 2026: COMP 765 (World Models for Robotic Decision Making and Control) and COMP 598." and the GPA if Achal wants it shown.
- Skills labels: `--text` 15 px `--ink3`, not mono.
- Add a Publications section when the paper can be listed (see C-1).
- The PDF button points at a GitHub release named `resume.pdf`. Host a copy as `/Achal_Patel_CV.pdf` so it works offline from the repo and has a proper filename.

**D-13. should. "Next" link order.**
MIMIC's next is "Linear systems control project", Dream Arena's is CADENCE, the arm's is "Smart lab IoT automation". Order by the Projects page order (D-9) so next from Dream Arena is MIMIC, then FleetDeck, then CADENCE. On the last page show only "All projects".

**D-14. nit. Home. Name appears twice 80 px apart** (19 px in the nav, 64 px as h1). On the home page only, hide the nav name visually (`.home-page .nav-name { visibility: hidden }`) or render it in `--ink3`.

**D-15. nit. Home hero proportions.** The photo is 240 px at the far right with a 250 px void between it and the text. Use `grid-template-columns: minmax(0, 1fr) 300px; gap: 80px` and let the bio run to `max-width: 40em`.

**D-16. nit. Alt text.** Add `alt` to the 25 hero figures (the caption text is fine as a source). Gallery images kept after the cleanup need real alt text.

**D-17. nit. Reduced motion** currently hides the flicker and transitions; also confirm no loop video autoplays (none do today).

### B. Per page

**P-1. must. Home. Not convincing in 5 seconds for an admissions reader.**
What a professor sees above the fold: a name, "Robotics engineer in Montreal", a paragraph in grey, four link words. No lab, no supervisor name, no result. The second paragraph buries the three strongest facts mid-sentence in secondary grey. Replace lede and bio:

> Lede: `Final-year computer engineering student at Concordia University, Montreal. <b>I work on robot learning: imitation learning policies, and world models for testing them.</b>`
>
> Bio: `For my capstone I co-led a team of 6 that built MIMIC, a two-armed mobile robot, and trained vision-language-action policies on our own demonstrations, supervised at McGill's Mobile Robotics Lab and Concordia's Aerospace Robotics Lab. In Fall 2026 I took two graduate robotics courses at McGill and trained a video world model on the capstone data. <b>I am applying to master's programs in robot learning for Fall 2027.</b>`

"it has since grown into a small startup" moves to the About page and the MIMIC page, where it is explained. "followed two courses" should be "took".

**P-2. must. Home. Selected work is the wrong four, in the wrong order.**
Currently Dream Arena, CADENCE, MIMIC, EKF. The EKF course project is not top-four material and FleetDeck (Dec 2026) is missing. Use: MIMIC, Dream Arena, FleetDeck, CADENCE. If the CRAWLR paper can be listed, it goes first under a "Publications" heading above Selected work.

**P-3. must. MIMIC page.** Hero (D-6), portrait Figure 4 (D-5), white-background CAD renders in Figures 1 and 6 on a dark page (give them the light-theme outline and, better, re-export on the page colour), facts (D-7), gallery of 4 uncaptioned photos (caption or cut). The "After the capstone" section is two sentences; the startup is the thing Achal asked to be mentioned, so give it one honest paragraph: what MISC Robotics is, who, what stage, what the product is, with a link if there is a site. Pull from the Obsidian startup notes.

**P-4. should. Dream Arena, CADENCE, FleetDeck.** These are good. Changes: figures to 920 px (D-1), since Figure 2 of Dream Arena and both FleetDeck screenshots are unreadable at 680; remove the trailing duplicate thumbnails; CADENCE Figures 3 and 4 are white cards on dark, which is fine with rounded corners but re-export on `#1B1B1B` if the scripts are at hand, to match his figure style note. In the FleetDeck results table the header cells are empty over the first column and the table is wider than the text; give the first column a header ("Measure").

**P-5. must. CUARL job page.** It is the only research-lab experience and it reads as a changelog: five sections of clipped bullets with no full stops. Rewrite as 4 short paragraphs (what CRAWLR is and who supervised, teleoperation, pose tracking with the 24 Hz and 0.1 to 0.8 mm numbers and the honest caveat, sinkage tool), merge "ROS 2 control stack" and "MoveIt 2 and simulation" into one paragraph, and state the link to the journal article and the video if Achal approves (C-1). Hero per D-6.

**P-6. should. Experience page.** Fine structurally. The TA entry is vague ("several engineering courses, including"): name the courses and terms, and say what he did (labs, marking, number of students). The Microchip entry ends in filler ("working alongside the engineering team"): cut those five words. Education: see D-12 for the same entry.

**P-7. should. Activities page.** Each competition row states the placing twice. Keep it in the sub-line and start the sentence with what was built. Examples in section C. "Leadership and teaching" is fine. Consider folding the two 3-hour workshops into one row.

**P-8. must. Older project and activity detail pages** (6-axis arm, hovercraft, both Black Copy pages, Definitely Overkill, IoT, drone, RFID, Robowars 2024 and 2025, MakeUofT, CEC, QEC). These are the old site's markdown with the animation removed. Pattern: an intro sentence, then h2 sections that each hold 3 or 4 noun-phrase bullets, then "My role" and "What I learned". They are the weakest pages and the most generated-sounding. For each: collapse to one page of prose under at most 3 headings ("What it was", "What I built", "Result"), 150 to 250 words, one or two photos with captions, no "What I learned" section. If a project cannot fill that, it does not need a detail page: keep the list row and remove the page.

**P-9. should. About.** Good voice, the best copy on the site. No photo at all on the page: add one (`figure.media.copy`, a photo of him with a robot). Trim links (D-8). Two sentences to fix in section C.

**P-10. nit. 404.** Fine. Second sentence can go.

**P-11. nit. Hands on.** Chips name the robot ("Kinova MOVO") rather than provenance. That is useful here, keep it. The lede promises "All footage is real unless tagged" and nothing is tagged, so shorten to "Robots I have built, driven or taught."

### C. Copy

**C-1. must (decision for Achal). The CRAWLR article is missing.**
He is second author on a journal article on the CRAWLR rover submitted in December 2026, and made its supplemental video. For a graduate portfolio that is the top line, and the site never mentions it. It is unpublished, the manuscript is confidential and the video may not be made public before the award decision, so do not add title, numbers or footage without his say-so. Ask him. If yes: a "Publications" section on home and CV with authors, title, "submitted to IEEE Access, 2026", nothing else.

**C-2. must. Sentences that read as machine-written. Replace or delete.**

| Page | Text | Change |
| --- | --- | --- |
| Robowars 2025 | "Both robots competed and performed well. Building them in parallel gave me a deep understanding of the tradeoffs between classical embedded control and AI-driven robotics. Most importantly, I learned my own limits in handling multiple complex projects at the same time." | State the actual results (placing, rounds won) or say there was none. "Running two builds at once was too much, and Definitely Overkill was not tuned in time" if that is what happened. |
| Robowars 2025 | "Two robots, two approaches." (lede and an h2) and "I wanted to try two fundamentally different approaches." | Lede: "I entered two sumo robots: one on a Teensy with a state machine, one on a Jetson running YOLO on a depth camera." Delete the h2 sentence. |
| Robowars 2025 | Table row "Philosophy: Do the basics right / Push the limits" | Delete the row. |
| Robowars 2025 | "The two robots came from different stages of my learning. One refined the traditional approach, and the other explored what is possible with modern AI hardware." | Delete. |
| Robowars 2025 | "Same concept, properly executed:" / "What the name suggests:" | Delete both, write one sentence each. |
| Hovercraft | "Execution quality matters as much as performance. We did not win, but I built something I was proud to put my name on, and it earned a spot on someone's shelf." | Delete the "What I learned" section. The shelf story above it already makes the point. |
| Hovercraft | "People called it the best-looking one there." and later "Several people at the competition called it the best-looking hovercraft there." | Said twice. Keep the coordinator-and-shelf fact once, drop both of these. |
| Hovercraft | "Microcontrollers, electronics, programming and mechanical design all come together in one team project" | "ENGR 290 is Concordia's second-year team design course. The project: an autonomous hovercraft that gets through a walled course." |
| 6-axis arm | "Designed for repeatability and precision", "6 degrees of freedom for full workspace coverage", "End-effector alignment system for precise manipulation", "Inference tuned to run in real time so control stays responsive" | Claims with no number behind them. Delete, or replace with what was measured. Say plainly how far the arm got (did it move under MoveIt on hardware, or in Gazebo only). |
| 6-axis arm | "I led a multidisciplinary team of 6 (MECH, ELEC and SOEN students) that developed a modular, 3D-printed, 6-DOF robotic arm with a custom cycloidal actuator." | "I led a team of 6 IEEE Concordia students building a 3D-printed 6-axis arm around a cycloidal actuator we designed." |
| Activities | "Over one year I created and oversaw 6+ technical projects, formed 4+ competition teams, mentored dozens of students and secured about $11,000 in funding." | Exact counts, no plus signs: "I started 6 club projects and 4 competition teams and raised about $11,000 for them." Same for "120+ participants". |
| About | "our team won the national title by setting aside the expected approach and committing to a different one." | Say what the approach was: "we won the national title with a crane instead of the lift everyone else built." |
| About | "I am comfortable from hardware and firmware up to model inference, and I can take a project from CAD to a working machine." | Fine but generic. Follow it with one proof: "MIMIC's base electronics, firmware and training pipeline were all mine." |
| Projects | "Things I have built, from course work to research. Each page has the writeup, the numbers and the files." | Delete the lede. The page title is enough. |

**C-3. should. "from scratch" appears 25 times.** Dream Arena's "trained from scratch" is a technical claim and stays (once in the lede, once in the body). Remove it from EKF ("written from scratch"), RNA ("built from scratch"), Robowars 2024 ("built from scratch with no prior experience"), Black Copy and the rest.

**C-4. should. Repeated shapes.**
- Updates: three consecutive "Dec 2026" lines starting "Finished / Published / Published". Cut to 5 entries and vary: "FleetDeck: final project for COMP 598 on checking language-model mission plans for 5 simulated vessels." / "Dream Arena report and project page are out." / drop the CADENCE line (it is in Selected work with the same numbers) / keep Sep, Apr, drop Mar or Oct.
- Activities: "1st place, national champions · Halifax, NS" then "National champions. Our crane..." Start with "Our crane-based dry dock lifted each boat in 2.6 s, against over 1 minute for the organizers' own run. No other team finished a cycle." Same for QEC ("2nd place at the provincial level, representing...") and Englympic ("1st place at Concordia's qualifier...").
- Project descriptions on rows: the same numbers sentence for CADENCE appears on home (twice, row and update), Projects and CV. Acceptable on Projects and CV; remove the update.

**C-5. should. Titles.** "2D RNA folding ML class competition", "Linear systems control project", "Autonomous drone project", "Intro to imitation learning with LeRobot" are old-site labels. Use what the thing is: "RNA secondary structure prediction", "State feedback control of a torsional plant", "Hovering drone", "First policies on an SO-101 arm". "Black Copy Back with Vengeance, Robowars 2025" is fine, it is the robot's name.

**C-6. nit.** "ROS2" and "ROS 2" both appear, as do "MoveIt2" and "MoveIt 2". Use "ROS 2" and "MoveIt 2" everywhere. "BEng" on home, "Bachelor of Engineering" elsewhere: fine. "Remote (Global Competition)" on IEEEXtreme: "Online".

**C-7. nit.** Row meta shows only the year. For 2026 course work add the course: "2026 · COMP 765, McGill". That one string does a lot of work for an admissions reader and the brief's sketch had it.

## The 5 changes that would raise the bar most

1. **Curate the media.** Hand-pick every hero and thumbnail (D-4, D-6), give portrait video its real shape (D-5), let figures run to 920 px (D-1). This alone moves the site from "template" to "made by someone who looked at it".
2. **Rebuild the home page top for an admissions reader** (P-1, P-2, C-1). Proposed composition, still within the rules: name and the new lede on the left, portrait at 300 px on the right. Under the bio, one unboxed "numbers line" from the brief (6.6) with three facts in Inter Tight: "5 of 15" full-task successes on the real robot, "10.5 h" of robot data in the world model, "15.2 vs 41.0" deployments. Each with a 15 px grey label and a link to its project. Then Publications (if approved), Selected work with four photo thumbnails, Updates. That brings the SuperMimic "giant number, small calm text" contrast onto the home page, which is the one reference strength that is currently absent.
3. **Cut the old content down** (P-8, D-9). Sixteen equal projects dilute four strong ones. Compact rows for everything before 2026, and delete detail pages that have nothing to say. Less site, better site.
4. **Fix the two-column title block and the tight small headings** (D-1, D-2, D-7). The first fills the empty right side with the facts that are already there; the second removes the one typographic defect a designer would spot at once.
5. **One provenance and caption pass in the CRAWLR-film manner.** Every video gets a corner chip that says what it is ("Real robot", "Generated", "Simulation", "2x"), as Dream Arena's own site does and this build only does on Hands on. Every figure caption gets a bold "Figure n." and one "what to notice" sentence. This is the cheapest way to make the reference videos' discipline show up, and it uses components the build already has.

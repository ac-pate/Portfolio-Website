# Verification of portfolio-v2

Verified 2026-12-25, 01:20 to 01:35 local time, by an independent pass. Nothing here is taken from another agent's notes unless it says so.

Important context: the site was being edited while I verified it. `dist` was rebuilt by another process at 01:30:43 (CSS, page templates, portrait and `site.ts` changed; `notes/critique.md` appeared). Section 2 orphan counts and the "thumbnails shown nowhere" finding are from the last build I ran myself (01:32:33, 39 pages, CSS `about.CPdj5N2o.css`). Lighthouse for `/` ran on the 01:21 build and the other three pages on the 01:30 build. Re-run `scan.mjs` after the next round of edits.

Scripts and raw outputs are in `D:\ClaudeTemp\claude\s\959315674182\scratchpad\verify\`: `scan.mjs` (dist scanner), `cmp.mjs` (old against new content, media keys), `sent.mjs` (sentence-level loss check), `built.mjs` (entry media on its page), `dims.mjs`, `scan.json`, `scan-final.txt`, `ext-status.txt`, `lh-*.json`, `build.log`, `build2.log`, contact sheets `img*.jpg`, `vsheet*.jpg`, `posters.jpg`, `fav.jpg`.

Not done: `npx astro check` (the `@astrojs/check` package is not installed and installing it would change `package.json`). No git commands were run, so start dates taken from git logs (CADENCE 2026-11-05, FleetDeck 2026-10-15) are unverified. LinkedIn cannot be checked by script (it answers 999 to bots).

## 1. Checks

| # | Check | Result | Evidence |
|---|---|---|---|
| 1a | Every old entry has a new file and a built page | Pass | 28 of 28 old `.mdx` entries (13 projects, 3 jobs, 8 extracurricular, 4 volunteer) have a `.md` and a page; `numic-robotics` became `mimic`. Education has no page of its own (folded into `/experience`). 39 pages built. |
| 1b | No lost facts, numbers, dates, links in ported entries | Pass with noted changes | `cmp.mjs`: no number, URL or media path lost in 26 untouched entries except deliberate edits listed in 3.4. `sent.mjs` flagged only style lines. |
| 1c | Old hard-coded pages carried over | Partial | Education body, skills, reference letters, photography, timeline, career diagram dropped. See F7, F12. |
| 1d | Old images still shown | Fail (current build) | 17 old card thumbnails are on no page since the 01:30 rebuild. See F4. |
| 2a | Media keys resolve | Pass | 151 references in frontmatter, bodies and `src/data/*.json`, 0 missing keys, 0 missing files; 123 manifest keys, all files present. |
| 2b | Every `/media` and `/img` reference in dist resolves | Pass | 0 broken `src`, `poster`, `href`, `srcset`, CSS `url()`. |
| 2c | Every img has width and height | Pass | 80 img tags, 0 without. 3 manifest heights are off by 1 px (F16). |
| 2d | Every video has poster and `preload="none"` | Pass | 24 video tags, 0 issues, none has `autoplay`. |
| 2e | Orphans in `public/media` | Partial | 113 files, 4.58 MB, not referenced by any built page (F4, F15). |
| 2f | Visual spot-check | Pass | 14 images, 6 videos, 4 posters and the portrait sprite viewed. All upright, no bad crops, no corruption. Portrait sprite is 4320x600 = 9 frames of 480x600. Notes in F13. |
| 3a | Internal links | Pass | 77 distinct internal hrefs, all resolve. One wrong canonical on the 404 page (F17). |
| 3b | External links | Fail | 21 links: 15 return 200, 5 GitHub repos return 404, LinkedIn unverifiable (F2). |
| 4a | Dream Arena facts | Pass | Every number found in `dream-arena-report\main.pdf`. One wording mismatch (F10). |
| 4b | CADENCE facts | Pass | Every number found in `Assignment_2\report\main.pdf`. |
| 4c | FleetDeck facts | Pass | Every number found in `Project\report\main.pdf`; Ollama in the README. Start date unverified. |
| 4d | MIMIC facts | Partial | Numbers match the final report and `RESULTS.md`. Figure 1 caption does not match the figure (F5). |
| 4e | CUARL facts | Pass | 13.2 Hz, about 24 Hz, 0.1 to 0.8 mm, 3 mm in 7 min, 20 recordings, 17 Aug to 4 Sep 2026, 16 actuators all found in sources. |
| 4f | Home and About claims | Partial | Graduation May 2027 and McGill courses supported. Site description claims an inching rover that no page supports (F6). |
| 5 | Sensitive content | Fail | Student ID in a public URL and inside that PDF; linked capstone report prints six student IDs; a course grade is shown (F1, F3, F9). Manuscript, funding, awards money, reference letter, phone numbers: none found. |
| 6a | No U+2014, U+2013, emoji, arrows in dist | Pass | 0 hits in text, attributes, titles, meta, CSS. Non-ASCII present: middle dot and curly quotes only. |
| 6b | Banned words (9.9) | Pass | 0 hits across 39 pages including alt, title and meta. |
| 6c | Third-party requests | Pass | 0 external `src`/`href` on link, script, img, iframe, font; Lighthouse network logs show only localhost. |
| 6d | JS and CSS size | Pass | No JS files. Inline JS per page 798 to 1,623 bytes. One CSS file, 12.6 KB. Three woff2 fonts, 92 KB. |
| 6e | Titles, descriptions, lang, h1, heading order | Partial | 39 unique titles, `lang="en"`, one h1 each, no skipped levels. `/404` reuses the home description (F17). |
| 6f | Alt text | Pass | Every img has an alt attribute. 4 empty alts, all decorative row thumbnails on home. |
| 6g | Works without JavaScript | Pass with note | `<html data-theme="dark">` is in the markup, nothing is hidden behind JS. Looping cover clips have no controls, so without JS they stay as posters. |
| 6h | Theme defaults to dark, light tokens exist | Pass | Inline script sets `light` only when `localStorage.theme === "light"`, else `dark`. `[data-theme=light]` block defines all 11 tokens. |
| 7 | Lighthouse (mobile, v12.8.2) | Partial | See 4. Performance 93 to 100, accessibility 91 to 96 (F8), best practices 100, SEO 100, CLS 0. LCP misses the brief's 1.5 s on three pages (F11). |
| 8a | Build | Pass | `npx astro build` twice: exit 0, 39 pages, 0 lines matching warn or error. |
| 8b | `astro check` | Not run | Not installed. |
| 8c | Node requirement | Partial | Astro 5.18.2 needs Node 18.20.8, ^20.3.0 or >=22. Machine has 22.13.1. `package.json` has no `engines` field, no `.nvmrc`, no README (F18). |
| 8d | `.gitignore` | Pass | Covers `node_modules/`, `dist/`, `.astro/`, `.vercel/`, `.env*`, `*.log`. |
| 8e | Repo size and large files | Pass | 169 MB without `node_modules`, of which `dist` 84 MB (ignored) and `public` 84 MB. No file over 50 MB. Largest tracked file: `public/media/reports-dream-arena.pdf`, 15.0 MB. |

## 2. Numbers

Dist total: 87.4 MB in 315 files. 24 mp4 = 52.3 MB, 242 webp = 17.2 MB, 3 pdf = 17.4 MB, 39 html = 0.27 MB.

15 largest files in dist:

| MB | File |
|---|---|
| 15.00 | `/media/reports-dream-arena.pdf` |
| 6.44 | `/media/hands-handover-loop.mp4` |
| 6.34 | `/media/hands-movo-controller.mp4` |
| 6.09 | `/media/hands-axe-teleop-movo.mp4` |
| 5.76 | `/media/hands-movo-gripper.mp4` |
| 5.74 | `/media/hands-voice-to-action.mp4` |
| 4.38 | `/media/fleetdeck-demo.mp4` |
| 3.20 | `/media/hands-movo-first-motion.mp4` |
| 2.61 | `/media/hands-mimic-working.mp4` |
| 2.13 | `/media/hands-xvla-lowlight.mp4` |
| 2.08 | `/media/dream-real-vs-dream.mp4` |
| 1.83 | `/media/pdf-473-report-achal-patel-40227663.pdf` |
| 1.71 | `/media/hands-hovercraft-track.mp4` |
| 1.66 | `/media/hands-movo-bimanual.mp4` |
| 0.83 | `/media/dream-no-context-noise.mp4` |

All 24 videos are H.264 yuv420p with the moov atom first. Only `hands-voice-to-action.mp4` has an audio track (the speech demo). `fleetdeck-demo.mp4` is 1920x1080 and yuvj420p.

External link status (`ext-status.txt`):

| Status | URL |
|---|---|
| 200 | https://github.com/ac-pate |
| 999 | https://www.linkedin.com/in/achal-patel-3ab6b7270 (bot block, check by hand) |
| 200 | https://ieeextreme.org/ |
| 200 | https://github.com/ac-pate/MakeUofT |
| 200 | https://github.com/ac-pate/LaTeX-Resume/releases/latest/download/resume.pdf (92,998 bytes, release asset dated 2026-02-17) |
| 200 | https://ac-pate.github.io/Dream-Arena/ |
| 200 | https://ac-pate.github.io/CADENCE-corner-selection/ |
| 200 | https://github.com/ac-pate/CADENCE-corner-selection |
| 200 | https://the-mimic-robotics.github.io/assets/mimic-capstone-final-report.pdf (46,549,923 bytes, same size as the local report) |
| 200 | https://the-mimic-robotics.github.io/ |
| 200 | https://github.com/The-Mimic-Robotics |
| 404 | https://github.com/ac-pate/EKF-Project |
| 404 | https://github.com/ieeeconcordia/The-ROS-Robotic-Arm-Project |
| 404 | https://github.com/ac-pate/Autonomous-Hovercraft |
| 200 | https://github.com/ac-pate/Black-Copy----Autonomous-SumoBot |
| 200 | https://github.com/ac-pate/RFIDscannerApp |
| 200 | https://github.com/ac-pate/Definitely-Overkill---Robowars-2025 |
| 404 | https://github.com/ac-pate/ELEC-4E1-Linear-Systems |
| 200 | https://github.com/ac-pate/Evolutionary-Algorithms-and-Machine-Learning |
| 404 | https://github.com/ac-pate/robowars2025 |
| 200 | https://ieeeconcordia.notion.site/The-IoT-Automation-Project-11140a16c70980c9b8e5e48b1c04cc15 (Notion answers 200 for any path, check by hand) |

Lighthouse, mobile profile with default throttling, served from `npx serve dist`:

| Page | Perf | A11y | Best practices | SEO | LCP | CLS | Transfer | Requests |
|---|---|---|---|---|---|---|---|---|
| `/` | 99 | 91 | 100 | 100 | 2.0 s | 0 | 182 KB | 11 |
| `/projects` | 100 | 95 | 100 | 100 | 1.5 s | 0 | 109 KB | 6 |
| `/projects/mimic` | 97 | 96 | 100 | 100 | 2.6 s | 0 | 413 KB | 17 |
| `/hands-on` | 93 | 95 | 100 | 100 | 3.3 s | 0 | 684 KB | 27 |

TBT is 0 ms on all four. No request left localhost.

## 3. Findings, ranked

### High

**F1. Student ID in a public URL and in the PDF behind it.**
`/media/pdf-473-report-achal-patel-40227663.pdf` is linked as "Report (PDF)" from `dist/index.html`, `dist/projects/index.html` and `dist/projects/ekf-sensor-fusion/index.html`. The number 40227663 is the Concordia student ID. The PDF's page 1 header also prints `A.Patel | 40227663 | BEng. Computer Engineering | Concordia University | achalypatel3403@gmail.com`. Source: `src/content/projects/ekf-sensor-fusion.md` `report:` and `tools/media.mjs` naming. The old site had the same exposure. Renaming the file fixes the URL only; the header inside the PDF needs a redacted export.

**F2. Five "Code" buttons lead to GitHub 404 pages.**
- `src/content/projects/ekf-sensor-fusion.md`: `https://github.com/ac-pate/EKF-Project` (also on the home page, it is a "Selected work" row)
- `src/content/projects/6-axis-robotic-arm.md`: `https://github.com/ieeeconcordia/The-ROS-Robotic-Arm-Project`
- `src/content/projects/autonomous-hovercraft.md`: `https://github.com/ac-pate/Autonomous-Hovercraft`
- `src/content/projects/linear-systems-controller.md`: `https://github.com/ac-pate/ELEC-4E1-Linear-Systems`
- `src/content/projects/sumo-robot.md`: `https://github.com/ac-pate/robowars2025`

The repositories are private, renamed or deleted. All five were carried over from the old site unchanged.

**F3. The MIMIC "Report (PDF)" button links to a PDF that prints six student ID numbers.**
`src/content/projects/mimic.md` line 28 points to `https://the-mimic-robotics.github.io/assets/mimic-capstone-final-report.pdf`. Its local twin (`D:\Desktop\Startup\Capstone\Website\assets\mimic-capstone-final-report.pdf`, identical byte count 46,549,923) lists on page 1 the names, programs and IDs of all six team members (40227663, 40243252, 40241734, 40213986, 40215878, 40245734). It is already public on the capstone site, so this site only adds a link, but five of the IDs belong to other people. It is also a 46.5 MB download behind an unlabeled button.

**F4. Seventeen images from the old site now appear on no page (regression from the 01:30 rebuild).**
`/projects` currently renders 0 images, and detail pages show only the cover. Every entry whose `image` differs from its `coverImage` lost that image. Keys with no reference anywhere in dist:
`copy-of-img_5391.JPG` (CEC), `20240218_145831.jpg` (MakeUofT 2024), `20250216_060005.jpg` (MakeUofT 2025), `2025-01-18_cqi_2025_-_banquet__evo-244.jpg` (QEC), `img_7778_jbumzr.jpg` (TA), `20241220_165225.jpg` (Microchip), `imrasage.png` (arm), `screenshot_20241011_143625_gallery.jpg` (hovercraft), `20240317-p1933148.jpg` (the Black Copy photo), `screenshot_2025-10-22_032938_zak7ne.png` (Definitely Overkill), `animation_pipeline_inspection.gif` (EKF), `20241001_221609.jpg` (drone), `image_iot.jpg`, `lab_ecp_equipment_girzoj.jpg` (linear systems), `hybridrna_architecture.png` (RNA), `20241023_215846.jpg` (VP Projects), `concordia.png`. Also unused new media: `/mimic/workspace.jpg`, `/mimic/movo.png`, `/dream/replay.png`, `/cadence/ray-frontier.gif`, `/cadence/random.gif`, `/fleetdeck/plan.png`.
In the 01:21 build all of these except `concordia.png` were on their entry page. If the removal is deliberate, the best of them (Black Copy photo, RNA architecture diagram, drone photo) should move into galleries or bodies.

### Medium

**F5. MIMIC Figure 1 caption and alt text do not match the figure.**
`src/content/projects/mimic.md` lines 40 to 42 say "leader arms (1), mecanum base (2), follower arms (3) and onboard PC (4)". The capstone's own caption (`Website notes\CONTENT.md` line 85) reads: (1) two leader-follower arm pairs, (2) omnidirectional base, (3) camera system with two wrist and two overhead cameras, (4) onboard compute. In the image, callout 3 points at the wrist cameras, and callout 1 points at one red and one blue arm.

**F6. The site description claims work no page supports, and touches a held-back topic.**
`src/site.ts` `description` (home meta description, Open Graph description, and the 404 page): "... and a rover that inches up slopes." The CUARL page describes teleoperation, pose tracking and a sinkage tool. Inching and slopes belong to the manuscript and the December simulation work, both in `held-back.md` items 1 and 3. He also did not build the rover.

**F7. Education content from the old site is not rendered.**
The body of `src/content/education/concordia-beng.md` (lines 25 to 45) is not output anywhere: "3rd place, autonomous hovercraft class competition", "IEEEXtreme 18.0", and three courses with codes (Autonomy for Mobile Robots ELEC 484, Linear Systems ELEC 481, Evolutionary Algorithms and Machine Learning COEN 432). `/experience` and `/cv` print only the frontmatter `honors` and, on `/experience`, `coursework`. The Concordia logo is unused. There is no `/education` route.

**F8. Accessibility: contrast and colour-only links.**
Lighthouse `color-contrast` fails on the home page: `.t-meta` dates in the Updates band are `#85827B` on `#1C1C1B`, ratio 4.44 against 4.5 required (13 px text). `link-in-text-block` fails on all four pages: inline links (the Updates links, the Dream Arena link in the MIMIC body, the footer email) are distinguished from surrounding text by colour only.

**F9. A course grade is on the site although `held-back.md` item 9 says grades are not.**
"graded 90/100" in the `description` of `src/content/projects/linear-systems-controller.md` and "Grade: 90/100" in its body, so it shows on `/projects` and the detail page. Carried over from the old site. The SOP summary lists the course grade for ELEC 481 as C+, so the figure is a project grade and invites the comparison.

**F10. Dream Arena AI-use sentence does not match the report.**
`src/content/projects/dream-arena.md` line 85: "The architecture, the data pipeline and the experimental design are mine." The report says the architecture, "the training and evaluation pipeline and the experimental design" are his, and that AI tools were used "to set up the experiments and the data collection and analysis". It also says AI tools helped word and edit the text, which the page omits.

**F11. Performance budget in the style brief is missed on LCP.**
Brief section 11 asks for LCP under 1.5 s and performance 95 or more. Measured LCP: `/` 2.0 s, `/projects/mimic` 2.6 s, `/hands-on` 3.3 s (performance 93). Causes reported by Lighthouse: the single stylesheet is render-blocking (130 to 480 ms), `/hands-on` loads all 15 video posters up front (684 KB, 27 requests), and `/projects/mimic` serves `mimic-task-views.webp` at 1400 px (113 KB). The home page is 182 KB, inside the 400 KB budget.

**F12. Dropped from the old hard-coded pages.** For a decision, not necessarily a defect.
- Resume page: both reference-letter buttons (intended, per `held-back.md`), the "View LaTeX Source" link, the embedded preview.
- The "Download PDF" on `/cv` is the GitHub release asset last built 2026-02-17. It predates the capstone result, the startup and all McGill work, and likely still shows the 2026 graduation date, while the HTML CV says May 2027.
- About: the Strengths and Weaknesses lists are reduced to two sentences (dropped: "Multi-disciplinary builder", "Thinks outside the expected solution", "Tendency to optimize past diminishing returns", the coffee line). Interests: "Investing" and "Travel" dropped, "Running, the gym" added (supported by the SOP summary).
- Skills: 7 categories of about 60 items became 6 lines of about 40. Gone: ros2_canopen, Xacro, SLAM, visual odometry, point clouds, EKF/UKF, behavior cloning, YOLO, Transformers, TensorFlow, Arduino, Raspberry Pi, Coral TPU, VESC, motor drivers, encoders, Ethernet, WiFi, Zigbee, Home Assistant, Node-RED, Firebase, Android Studio, Grafana, InfluxDB.
- Home: the career path diagram (`/images/about/career_path.png`), the "Technical Interests" chips, the quote, the hero video caption that called the handover autonomous and VLA-driven (the clip is now on Hands on with a neutral caption).
- Timeline section, `/photography` placeholder, `/education`, `/volunteer` routes. Old URLs `/extracurricular/*`, `/volunteer/*`, `/education/*`, `/resume`, `/projects/numic-robotics` have no redirects.
- `/cv` omits FleetDeck (it is `featured: false`).
- MIMIC: the old card clip of the mecanum base is now only on Hands on. The "continuation of my LeRobot summer" line is gone from the MIMIC page (the LeRobot page still says it).

### Low

**F13. People visible in media.** `hands-handover-loop.mp4` shows a seated person's face for the whole clip and a second person standing. `hands-crawlr-floor.mp4` has a person walking through. `hands-xvla-lowlight.mp4` shows bystanders' torsos. `mimic-hero.webp`, `mimic-team.webp` (six faces) and `dscf3078.webp` (four faces) show other people. The portrait sprite's frame 1 has eight people in it and frame 9 has a second person in front of a Microchip sign. Three of the nine sprite frames do not show him at all (a laptop with CAD, a breadboard, an empty cubicle). I did not identify anyone.

**F14. `animation-pipeline-inspection.mp4` is a 0.1 s single-frame video.** The source GIF has one frame. It should be a still image.

**F15. Orphans.** 113 files, 4.58 MB, in `public/media` are referenced by no page: 85 `-t.webp` thumbnails and 28 others (largest: `20250216-060005.webp` 338 KB, `20241001-221609.webp` 265 KB, `20240317-p1933148.webp` 253 KB, `20240218-145831.webp` 248 KB). Most are a consequence of F4. Before the 01:30 rebuild there were 61 orphans, 1.36 MB.

**F16. Three manifest heights are off by one.** `src/data/media.json` says 1600x1067 for the three `2025-01-18_cqi_2025_-_banquet__evo-*.jpg` entries; the files are 1600x1066.

**F17. 404 page.** `dist/404.html` has `<link rel="canonical" href="https://achalpatel.xyz/404/">`, which does not exist, and reuses the home page meta description.

**F18. Build hygiene gaps.** No `engines` field, `.nvmrc` or README states the Node requirement. `src/content/about/index.md` and `src/content/homepage/index.md` are not loaded by any collection or page (dead files). `notes/held-back.md` "Things to check" items 1 and 3 are stale: the 45 MB MIMIC PDF is no longer in `public/media`, and the published CADENCE report (`public/media/reports-cadence-corner-selection.pdf`, the 546,646-byte `docs/report.pdf` build) does not contain the auditing sentence; only `report/main.pdf` does.

**F19. Smaller fact notes.**
- `hands-on` and MIMIC say the demo was on 31 March 2026. The clip filename supports that date; the capstone site text mentions a "March 30 demo deadline".
- MIMIC Figure 4 caption says the policy "was never trained in this lighting". The capstone site says training used brightness jitter and "the model stays functional in low light". Not contradictory, but unsourced as worded.
- CUARL ArUco rate: the page says 13.2 Hz from `internship_work_survey.md`. The SOP summary says 20 to 25 Hz for the same approach. The page follows the measured file.
- FleetDeck: "Qwen3-Next 80B reached 100%" is supported by the report's "20 GB or 80 GB box reached 94% and 100%"; the report names the 80 GB result less directly than the page does.
- Hovercraft: the project page says 4th place, the unrendered education body says 3rd, the SOP summary's transcript notes say "3rd in the class competition".

## 4. Facts confirmed against sources

Opened and searched: `dream-arena-report\main.pdf`, `Assignment_2\report\main.pdf`, `Project\report\main.pdf`, `comp598-fleet\README.md`, `HANDOFF.md`, `NOTES_FOR_ACHAL.md`, `Capstone_Final_Report.pdf`, `Website notes\RESULTS.md`, `CONTENT.md`, `MEDIA.md`, `Website\index.html`, `SOP\sections\capstone.tex`, `crawlr-rl\docs\context\internship_work_survey.md`, `crawlr-sinkage\...\docs\MEASUREMENT_METHOD.md` and `PROJECT_HISTORY.md`, `reference-letter-cuarl.pdf`, `final_AGENT_Achal_summary_for_SOP.md`.

- Dream Arena: 1,276 episodes, 10.5 h, 569,577 steps, 1,242 + 34, 93 validation, 1,149 training, red and blue swap in overhead videos, extra frames, Cosmos tokenizer, 16 layers, 174M, flow matching, 8 Euler steps, 150,000 steps, one A100, 2 days, 75 times and 9 times, 0.026 against 0.75 at 20 s, 13/30, 8/13, 4/8, 4/30, real 11/15, 10/11, 5/10, 5/15, all 9 collapsed in 4 to 11 s, 3.57 to 4.73 (left wrist), 1.77 to 3.43, four minutes per 60 s dream, CPU burned out within a day. All found.
- CADENCE: 0.3 decay, 300 runs on 30 maps with 10 starts, 15.2 against 41.0, 63%, all 300, 29 of 30, 21.4 (52%) against 1.1 (7%), 8.8 against 21.3 for 90%, most_edge 24.4, gray_los_wide 17.5 and 73 of 300, expected_view 13.2 excluded, 0.23 s against 0.06 s, teleport, tuned on 10 of 30 maps, (n+1)!, min-max. All found.
- FleetDeck: 5 vessels, 17 rules, 0.33 s median, at most 10 calls, visibility graph, PettingZoo MPE2, DSPy, React, 400 by 300 m, held-out harbour, Montreal Old Port, Qwen3 8B on an RTX 3080, 240 episodes, 0 of 240 valid, naive failed all 40 with 5.5 no-go entries, 7 of 20 and 2 of 20 with none, 94.9% and 94.4%, 120 clean plans, gpt-oss 20B 94%, intent errors never checked, 1 of 10 against 6 of 10, human trial built and not run, 8.8 to 1.2 errors per plan. All found. The report names the company console; the page does not, and "IMPAC" does not appear in dist.
- MIMIC: ENGR 490, six members, three supervisors, 15-D action, 4 cameras, RTX 5070 Ti, $5,397.67, $2,735.40, about $2,500, 720 episodes, 80 per square, 15 Hz, parameter counts, batch 40, 9, 4, ACT failed and SmolVLA struggled in the new room, 15 trials on 3 squares, 11/15, 10/11, 5/10, 5/15, placing failures were the wrong square, three computers, one-command start, homing, MoveIt Servo, $123.00, policies on MOVO not achieved, role items, co-founded MISC Robotics with two teammates. All found.
- Home and About: expected graduation 31 May 2027 (SOP summary line 88), COMP 598 and COMP 765 at McGill in Fall 2026 (lines 693, 694, 720), target intake Fall 2027 (line 94). TA May 2024 to June 2026 (line 744). Microchip dates as edited.

## 5. Personal identifiers found in dist

- Email `achalypatel3403@gmail.com` on every page (expected).
- Student ID 40227663 in a URL on three pages and inside the EKF report PDF (F1).
- Named people in page text: Dr. Krzysztof Skonieczny, Dr. David Meger, Dr. Chris Yee Wong (MIMIC, CUARL), and teammates in competition tables (Mathias Desrochers, Alex Fontaine, Ben Benjamin), carried from the old site.
- No phone numbers, no `tel:` links, no GPA, no funding or prize amounts for the startup. The only dollar figures are the capstone hardware costs and "about $11,000 in funding" for IEEE Concordia (from the old site).
- No mention of the manuscript, journal, Gamma-zero, Isaac or MuJoCo work, awards, CTO title, reference letter, or auditing in any HTML.
- PDFs served: Dream Arena report (no ID, no company name), CADENCE report (no auditing sentence, no ID), EKF report (ID and email in header).

## 6. Decisions for Achal

1. EKF report: redact the student ID from the PDF and rename the file, or drop the Report button.
2. MIMIC report button: keep linking the public 46.5 MB PDF with six student IDs on page 1, link a redacted copy, or link the project site only.
3. Five dead GitHub links: make the repos public, give the new URLs, or remove the buttons.
4. Thumbnails: was removing the old card images from every page intended? If yes, pick which of the 17 go back in as gallery images.
5. Site description: replace "a rover that inches up slopes" with something the CUARL page supports.
6. Linear systems: keep "graded 90/100" or remove it, given the rule that grades stay off the site.
7. Education: show the course list with codes and the two extra honours, or leave them out. Settle hovercraft 3rd against 4th either way.
8. Résumé PDF: the linked release is from February 2026. Publish a current one or hide the button until then.
9. Portrait hover frames: three of nine frames are not pictures of you and two include other people. Choose the frames.
10. People in clips: confirm you are fine with the faces in `hands-handover-loop`, the MIMIC hero and team photos, and the IEEE group photo.
11. Old URLs: decide whether `/resume`, `/extracurricular/*`, `/volunteer/*`, `/education/*` and `/projects/numic-robotics` should redirect when the domain moves.
12. Skills and About: confirm the shorter skills list and the dropped strengths and weaknesses.
13. FleetDeck is not on `/cv` and has no report or code link. Confirm.

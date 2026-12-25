# Copy edit log

Edited 2026-12-25. Scope: the 28 entries under `src/content/{projects,jobs,education,extracurricular,volunteer}` except `projects/numic-robotics.md`, which was left untouched for the capstone rewrite.

Style changes applied to every file and not listed again below: em and en dashes removed, emoji and arrow glyphs removed (ASCII `->` kept inside the two fenced diagrams), banned words and hype removed, rhetorical questions and exclamation marks removed, headings set to sentence case, the repeated "Overview" heading dropped, bold-label bullets flattened, titles set to sentence case without dash or colon subtitles, `description` rewritten to 1 or 2 sentences under 220 characters, `tags` cut to 6 at most. Image paths and all frontmatter keys are unchanged.

Reference used for facts: `final_AGENT_Achal_summary_for_SOP.md` (called "SOP summary" below).

Checks run: no U+2014, U+2013, emoji or other non-ASCII character in the 28 edited files. `npx astro build` completes, 36 pages.

## Factual changes per file

### projects

- `6-axis-robotic-arm.md`: body moved from present to past tense ("I led", was "Leading"), because status is completed. Description typos fixed ("A, 3D-printed", "build on", "Moveit2" to "MoveIt2"). Added one clause explaining what a cycloidal actuator is.
- `autonomous-hovercraft.md`: none. Tag "GitHub" dropped (7 to 6). Result left as 4th place.
- `black-copy-robowars-2024.md`: none. Tag "Robotics" dropped.
- `ble-rfid-scanner-and-competition-management-app.md`: typos fixed ("competetions", "database storage .", "android"). Tags "NFC" and "Hardware Design" dropped.
- `definitely-overkill-robowars-2025.md`: typo fixed ("how its so Overkill"). "3kg" written "3 kg". Tags cut from 12 to 6 (kept Jetson Orin Nano, Intel RealSense, YOLO, Point Cloud, Brushless Motors, Foxglove).
- `ekf-sensor-fusion.md`: none. Course code left as ELEC 484 and filter left as "Extended Kalman Filter" (see unresolved).
- `forest-fire-drone.md`: `github` emptied (it was the bare profile URL `https://github.com/ac-pate`).
- `iot-automation.md`: `github` emptied (it held a Notion URL). The Notion link is kept as a text link in the first section of the body. Removed the footer line "Status: Active Development" (frontmatter says completed, ended 2025-01-31). "Role: Project Manager & Lead Developer" moved into the first paragraph. Added `projectType: [IEEE Concordia]` (field was missing; the entry is an IEEE Concordia project). "CORAL TPU" and "Node-Red" normalised to "Coral TPU" and "Node-RED". Tag "Machine Learning" dropped.
- `lerobot-intro-to-imitation-learning.md`: none. Tags "Computer Vision" and "Machine Learning" dropped.
- `linear-systems-controller.md`: none. Grade 90/100 kept and also stated in the description.
- `rna-folding-ml.md`: title typo fixed ("Competetion"). "I'm an undergraduate" changed to "I was an undergraduate". Tags "Machine Learning" and "Python" dropped. "2D" in the title and "3D" in the body both left (see unresolved).
- `sumo-robot.md`: battery labels normalised ("3s - 12v Lipos" to "3S 12 V LiPos", "6s - 24v LiPo" to "6S 24 V LiPo"). Inline image kept at the same path and given alt text that says what it really is: a CAD model of Definitely Overkill, not this robot. Tags "CAD" and "Advanced 3D Printing" dropped. Title no longer has the colon ("Black Copy Back with Vengeance, Robowars 2025").
- `numic-robotics.md`: not touched. It still has em dashes, emoji bullets, `status: in-progress`, an empty `endDate` and 8 tags.

### jobs

- `cuarl-robotics-intern.md`: description moved to past tense (role ended Dec 2025). Typos fixed ("on fist a", "Transferd", "swithing", "an onboard", "message send", "Moveit2"). "20–30 Hz" written "20 to 30 Hz".
- `concordia-ta.md`: `endDate` set to `2026-06-30` (was empty, which rendered "Present"). SOP summary section 7.1 gives May 2024 to June 2026 and says the role has not resumed. The day of the month is a placeholder; only the month is known.
- `microchip-validation-intern.md`: `startDate` 2024-09-02 to `2024-09-03` and `endDate` 2024-12-19 to `2024-12-20`, per the signed offer letter cited in SOP summary section 5.1.

### education

- `concordia-beng.md`: "IEEExtreme" spelling corrected to "IEEEXtreme". `honors` strings reworded without the spaced hyphen ("1st place, CEC 2025 (national champions)"). `endDate` left at 2026-05-01, "3rd place" hovercraft and "ELEC 484" left (see unresolved).

### extracurricular

- `canadian-engineering-competition-cec.md`: "autonomous" removed from the description. The body and the SOP summary both say the crane was phone-controlled through RemoteXY. Teammate name "Mathias Deroshes" corrected to "Mathias Desrochers" (SOP summary sections 4 and 14). Typo "beign" fixed. "zero-latency C++ code" reworded to "C++ code written for minimal latency". The em dash in the reliability table cell is now "Not stated". Closing aphorism removed. `award` now "1st place, national champions".
- `englympic.md`: "Mathias Deroshes" corrected to "Mathias Desrochers".
- `ieeextreme.md`: none. Edition, dates and term left as they were.
- `makeuoft-2024.md`: none.
- `makeuoft-2025.md`: none. "YOLO v12 World" left. Tags "OpenCV" and "Hackathon" dropped.
- `quebec-engineering-competition-qec.md`: "Mathias Deroshes" corrected to "Mathias Desrochers". Inline image alt text rewritten after viewing the photo (forklift robot lifting a wooden trailer). Description now also says the robot was a forklift built in 8 hours (both facts are in the body).
- `robowars-2024.md`: none. "Solo" left.
- `robowars-2025.md`: sentence fragment at the end repaired. Tag "Robotics" dropped.

### volunteer

- `ieee-vp-projects.md`: "One of them is the current VP Projects" changed to "One of them became the next VP Projects" (the role ended May 2025; SOP summary section 10 uses "the next VP Projects"). The "By The Numbers" table became one sentence with the same four facts.
- `intro-to-3d-modeling-and-3d-printing-and-fusion.md`: `endDate` 2024-10-17 to `2024-10-16` (single 3-hour session; SOP summary section 7.2 dates it 16 Oct 2024). The broken pipe-row "Workshop Details" block became a sentence with the same facts.
- `intro-to-microcontrollers-workshop.md`: `endDate` 2025-01-31 to `2025-01-30` (SOP summary dates it 30 Jan 2025). Broken "Workshop Details" block became a sentence with the same facts.
- `wieee-intro-to-robotics.md`: none. The table with an empty header row now has "Item" and "Detail" headers.

## Unresolved, needs Achal

1. Degree end date. `education/concordia-beng.md` says `endDate: 2026-05-01` and the task brief treats the degree as finished in 2026. The SOP summary says the opposite: expected graduation 31 May 2027, 136.5 of 144 credits done, last term Winter 2027. Left at 2026-05-01. Confirm which date the site should show.
2. `numic-robotics.md` was not edited. It still fails the dash and emoji checks and still says in-progress. Whoever rewrites the capstone entry needs to clear that. Its `github` points at an org repository list, not a repo.
3. Hovercraft placing: 4th in the project entry, 3rd in the education body. SOP summary shows both. Both left.
4. Kalman filter course code: the entry and the education body say ELEC 484. The report filename and the SOP summary say ELEC 473, and the SOP summary asks for the site to be fixed. Left at 484 as instructed.
5. Kalman filter type: title and body say "Extended Kalman Filter". The SOP summary says the report is a linear Kalman filter with no Jacobian linearization and recommends "Kalman filter". Left.
6. Report PDF filename `473_report_achal_patel_40227663.pdf` contains the student ID. Path kept because the media pipeline keys off it.
7. RNA folding: title says 2D, body says "fold in 3D space" twice. SOP summary describes it as secondary structure and 2D contact maps. Left.
8. RNA folding: "a class of PhD and Master's students". The SOP summary flags this as unconfirmed (the transcript shows an undergraduate section of 35) and suggests "highest F1 on the class Kaggle leaderboard". Left, including in the description.
9. COEN 432 course name: entries say "Evolutionary Algorithms and Machine Learning"; the SOP summary says "Applied Machine Learning and Evolutionary Algorithms". Left.
10. IEEEXtreme: titled 18.0 but dated October 2023, term Fall 2023. Edition 18.0 ran on 26 Oct 2024. Either the edition or the year is wrong. Left.
11. CEC: "Concordia's first CEC win in decades" appears twice and is flagged as unverified in the SOP summary. Left.
12. CEC benchmark: the description says the organizers' time was over 1 minute, the body says 60 seconds. The SOP summary notes the 60 s figure covered three weights and should be checked against the brief. Left.
13. QEC dates: frontmatter says 23 to 26 Jan 2025; the photo filenames are dated 18 Jan 2025. Left.
14. Englympic date: frontmatter says 2024-11-15; a resume says October and the thumbnail file is `20241026_171937.jpg`. Left.
15. Robowars 2024: "solo" in three entries and the tag "Solo Build". An ECA grant roster names Achal as captain with four teammates. Left.
16. Robowars 2024 date is 2024-03-17 while the Black Copy project ends 2024-03-23. Left.
17. Robowars 2025 has `term: Summer 2025` while both robots' project entries are in `term: Winter 2025` with the same end date. Left.
18. 6-axis arm: the entry says Achal led the team as project lead. IEEE Concordia's public roster credits Nicholas Saldanha as project lead, and the newest resume says 7-DOF. Left as "led" and 6-DOF.
19. Smart lab: "team of 6" (an older resume says 4). Frontmatter ends 2025-01-31; the SOP summary says Sep to Dec 2024. Left.
20. Drone: frontmatter starts 2024-05-01; the SOP summary says Jul to Nov 2024. Left.
21. MakeUofT 2025: "YOLO v12 World" is probably a loose name for YOLO-World. Left.
22. Microchip title: "Validation engineering and semiconductor design intern" on the site, "Validation Engineering Intern" in USER_INFO, and the offer letter title is "Design and Verification Engineering Co-op". Left.
23. TA end date: month taken from the SOP summary (June 2026); the day is a placeholder. The TA entry does not list COMP 228 or the grading work from 2025 to 2026 that the SOP summary records. Not added.
24. Teammate names "Alex Fontaine" and "Ben Benjamin" match the SOP summary but were never checked against another source.
25. `sumo-robot.md` inline image is a CAD render of Definitely Overkill. The alt text now says so. It probably belongs in the Definitely Overkill entry, or should be swapped for a Back with Vengeance image. This entry also has no `coverImage`.
26. `linear-systems-controller.md` `github` is `.../ELEC-4E1-Linear-Systems` while the course is ELEC 481. Not checked live.
27. `lerobot-intro-to-imitation-learning.md` and `forest-fire-drone.md` and `iot-automation.md` now have no code link. Supply real repository URLs if they exist.
28. Three slugs no longer match their titles (`forest-fire-drone`, `sumo-robot`, `numic-robotics`). Not renamed, since URLs and the media pipeline depend on them.
29. `jobs/*.technologies` was not trimmed (the 6-item limit was given for `tags`). CUARL lists 8.

## Second pass (after the design critique)

Scope: every entry in projects, jobs, extracurricular and volunteer, plus `src/data/updates.json`. Older pages were rewritten from bullet fragments into first-person prose under at most 3 headings. The four 2026 project files only got the items the critique lists. A copy of the content as it stood before this pass is not kept in the repo.

### Removed, and why

- "from scratch" everywhere except Dream Arena (C-3): Robowars 2024, EKF, RNA.
- Robowars 2025 and Definitely Overkill: the "Philosophy" table row, "Both robots performed well" and the other filler lines (C-2). The page now says no placing is recorded, which is what the SOP summary says.
- Hovercraft: the "What I learned" section and both "best-looking" sentences (C-2). The fact that a coordinator kept the craft for his office shelf stays.
- 6-axis arm: unmeasured claims ("high torque density", "inference tuned to run in real time so control stays responsive") (C-2). The parts list and architecture stay.
- VP Projects: "dozens" of students (no source gives a number). Description now uses the counts the body lists: 6 projects, 4 competition teams, about $11,000.
- Formula WIEEE: "120+" written as "over 120". The SOP summary gives only "120+".
- CEC: "150+ seconds" written as "Over 150 seconds". Description replaced with the measured comparison (C-4), placing left to `award` (P-7).
- Microchip: "working alongside the engineering team" (P-6).
- RNA: the "3D space" wording. The page now describes the output as base pairing shown as a contact map, which is what the figures show. The 2D or 3D question is still open in the list above.
- Sumo robot (Back with Vengeance): the inline image was a CAD render of Definitely Overkill. Replaced with this robot's own drivetrain CAD.
- "Status", "Overview", "My role", "What I learned", "Outcome" headings on all older pages. Their facts were folded into the prose.
- Gallery images dropped: VP Projects `20250131_231039.jpg` (limit of 6). Drone gallery cut to 6 (`20240922_065554.jpg` is now the thumbnail). MIMIC `galleryImages` emptied: the team photo and the workspace photo are now captioned figures in the body, and `20250827_191149.jpg` (a desk with ZED camera frames on the monitor) moved to the CUARL gallery where it belongs.
- `image` or `coverImage` cleared where the same file is now a figure in the body, because the template prints both fields in the leftover gallery.
- Updates: cut from 7 to 5. Dropped the CADENCE line (same numbers are in Selected work) and the Oct 2025 pose tracking line (it is on the CUARL page).

### Added from the SOP summary (section 7.1)

- Teaching assistant page: terms, section sizes and marking load for SOEN 228 / COMP 228, COEN 313 and MIAE 215.

### Titles changed (C-5)

- "RNA secondary structure prediction", "State feedback control of a torsional plant", "Hovering drone", "First policies on an SO-101 arm".

### Media choices

- `hero`, `heroAlt`, `thumb`, `role`, `with`, `stack`, and `course` and `order` where they apply, are set on every entry. `thumb: none` where only plots, diagrams or screenshots exist (RNA, EKF, Definitely Overkill, sumo robot, IEEEXtreme). `hero: none` where no good landscape photo or clip exists.
- MIMIC hero is `/mimic/hero.jpg` (both robots at the demo). The task clip is now Figure 5 in "Result on the real robot". `/hands/handover-loop.mp4` was not used because its caption dates it to 2025 with two bare SO-101 arms.

### New items needing Achal

1. Robowars 2025: no result is recorded anywhere. The page says so. Give the placings if there were any.
2. Formula WIEEE: exact attendance, if known.
3. "First policies on an SO-101 arm": the old entry never named the arm. The title follows the critique. Confirm the arm was an SO-101 (or SO-100).
4. 6-axis arm: how far the build got (did the full arm move under MoveIt 2?). The page states only what was built.
5. EKF project: `course` uses the course name because the code (ELEC 484 or 473) is still unresolved. The body keeps "ELEC 484".
6. Teaching assistant: check the per-term numbers against your contracts.
7. FleetDeck has no photo, so its thumbnail is a frame of the screen recording.
8. Linear systems: `role` is empty because the old text says "we" without naming a team.
9. LeRobot figures: captions are generic ("the arm and the camera setup", "an autonomous run") because the old entry does not say what the clip shows.

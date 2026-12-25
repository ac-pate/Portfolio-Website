# Portfolio v1 inventory

Source (read-only): `D:\Desktop\Projects\Portfolio\portfolio_site`
Git: `origin https://github.com/ac-pate/Portfolio-Website.git`, branch `main`, working tree clean, last commit `3207be1` (2026-02-16, "Updates: next-mdx-remote"). A second local branch `test-old-commit` exists.
Deployed at achalpatel.xyz (Vercel, `vercel.json` region `sfo1`; CMS config says `base_url: https://www.achalpatel.xyz`).
Stack: Next.js 16 app router, React 18, Tailwind 3, framer-motion, GSAP + ScrollTrigger, three.js, next-themes, gray-matter, react-markdown + remark-gfm, lucide-react icons.
Machine-readable asset list: `v1-assets.json` (same folder). Generated 2026-12-25.

Contents

1. Site map
2. Content model
3. Content entries
4. Hard-coded copy (verbatim)
5. Profile picture hover effect, hero video, PDFs
6. Timeline logic
7. Assets
8. Performance and animation liabilities (do not port)
9. Stale or inconsistent content (list only, nothing fixed)
10. Leftover and non-build files

---

## 1. Site map

All pages are wrapped by `app/layout.tsx`: `ThemeProvider` (forced dark) > `SoundProvider` > `Preloader` + `Navbar` + `<main>` + `Footer`, then a full-screen `GrainOverlay` (opacity 0.12, z-index 99999) as the last element in `<body>`.

| Route | Files | What it renders |
|---|---|---|
| `/` | `app/page.tsx` | Home, sections in order below |
| `/about` | `app/about/page.tsx`, `AboutPage.tsx` | "About Me." heading; left column: "The Deep Dive" (4 HTML paragraphs from `content/about/index.mdx`), "Strengths & Weaknesses" (two cards), "Education" preview (one card per education entry, "View all" link to `/education`); right sidebar: "Connect" (Email, GitHub, LinkedIn, "Montreal, QC"), "Technical Skills" (7 categories of chips), "Interests" (5 items with icons) |
| `/education` | `app/education/page.tsx`, `EducationList.tsx` | "Education." list: one card per entry (degree, institution, date range, location, GPA if set, field, first 3 honors + "+N more") |
| `/education/[slug]` | `app/education/[slug]/page.tsx`, `EducationDetail.tsx` | Cover image (or `image` fallback), degree, institution, dates, location, GPA, field, "Honors & Awards" chips, "Relevant Coursework" chips, markdown body, gallery if any |
| `/experience` | `app/experience/page.tsx`, `ExperienceList.tsx` | "Experience." jobs grouped by term (newest first), each group heading shows term + "N Position(s)" |
| `/experience/[slug]` | `ExperienceDetail.tsx` | Cover image, 64 px thumbnail, title, company, date range, location, type chip, description, technologies chips, markdown body, "Gallery" |
| `/extracurricular` | `app/extracurricular/page.tsx`, `ExtracurricularList.tsx` | "Extracurricular." Merges the `extracurricular` and `volunteer` collections (volunteer items are converted: type `volunteer`, tags = `[organization]`, link base `/volunteer`), grouped by term newest first, heading shows "N Activity/Activities" |
| `/extracurricular/[slug]` | `ExtracurricularDetail.tsx` | Cover, thumbnail, title, description (rendered twice, see section 9), dates, location, type chip, award line (prefixed with a trophy emoji), tags, optional "View More" external link, body, gallery |
| `/volunteer` | `app/volunteer/page.tsx`, `VolunteerList.tsx` | "Volunteer Work." volunteer entries grouped by term; headings add the term's month range, e.g. "Fall 2024 (Sept 2024 — Dec 2024)". Not in the nav; reachable only by URL (detail pages are reached from `/extracurricular`) |
| `/volunteer/[slug]` | `VolunteerDetail.tsx` | Cover, title, organization, dates, description, body, gallery; "Back to Volunteer Work" |
| `/projects` | `app/projects/page.tsx`, `ProjectsListPage.tsx` | "Projects." grouped by term newest first, heading shows "N Project(s)", 2-column `ProjectCard` grid |
| `/projects/[slug]` | `ProjectDetail.tsx` | Cover (or `image`), 64 px thumbnail, title, description, date range, project types joined with " • ", status dot + label, tags, buttons ("View Source" = `github`, "View Report" = `report`, "Live Demo" = `demo`), markdown body (supports headings, lists, links, inline/block code, blockquote, GFM tables), "Gallery" |
| `/resume` | `app/resume/page.tsx`, `ResumePage.tsx` | "Resume." heading, download button, two LOR buttons, embedded PDF preview via Google Docs viewer iframe, fallback links, LaTeX note (copy in section 4) |
| `/photography` | `app/photography/page.tsx` | Placeholder only: "Photography", "Gallery coming soon." |
| not-found | `app/not-found.tsx` | "404" (middle digit in accent), "Page not found", two buttons |
| `/api/auth` | `app/api/auth/route.ts` | Redirects to GitHub OAuth (`GITHUB_CLIENT_ID`, scope `repo,user`) for the CMS |
| `/api/callback` | `app/api/callback/route.ts` | Exchanges the OAuth code, posts the token back to the CMS window (Decap message format) |
| `/admin` | `public/admin/index.html`, `public/admin/config.yml` | Sveltia CMS loaded from unpkg (`@sveltia/cms@latest`), GitHub backend `ac-pate/Portfolio-Website` branch `main`, auth endpoint `api/auth`. Collections: projects, jobs, education, volunteer, extracurricular. Uploads go to `public/images/uploads` |
| `/favicon.png`, `app/icon.png` | | Same image, 500x500 PNG, 280 KB |

Home page (`app/page.tsx`) section order:

1. `Preloader` (also mounted in the layout, so it is mounted twice on `/`).
2. `Hero` (`components/sections/Hero.tsx`): 350vh pinned section, background video, label, name, tagline, two buttons, video caption.
3. `AboutPreview` (`components/sections/AboutPreview.tsx`): "About Me." heading, career path diagram image (desktop only), profile photo with hover cycle, quote, "Technical Interests & Expertise" chips, "Read My Full Story" button, GitHub / LinkedIn / Email icon links.
4. `ProjectsPreview`: "Featured Projects." + subtitle, up to 6 featured projects in a 2-column grid, "View all projects".
5. `ExtracurricularPreview`: commented out in `app/page.tsx` (not rendered).
6. `ExperiencePreview`: "Experience." + subtitle, first 3 featured jobs, "View all experience".
7. `TimelineSection`: "My Journey." 3D timeline on desktop, static 3-column timeline on screens <= 768 px or with reduced motion; toggle buttons "List View" / "3D View".

Navigation (from `lib/config.ts`): logo "Achal." (links to `/`), then Resume, Projects, Experience, Extracurricular, About, Photography, then a sound toggle. `/education` and `/volunteer` are not in the nav. The theme toggle component exists but is not mounted; the theme is forced to dark.

Per-page metadata (title template is `%s | Achal Patel`, default `Achal Patel | Portfolio`):

| Route | title | description |
|---|---|---|
| layout | `Achal Patel \| Portfolio` | `siteConfig.description` |
| /about | About | Learn more about Achal Patel - Computer Engineering student at Concordia University. |
| /education | Education | Academic background and coursework in computer engineering. |
| /experience | Experience | Professional experience in robotics, embedded systems, and engineering. |
| /extracurricular | Extracurricular | Competitions, workshops, events, and other activities beyond academics. |
| /volunteer | Volunteer Work | Leadership roles, community service, and volunteer activities. |
| /projects | Projects | A collection of my engineering and software projects. |
| /resume | Resume | Professional resume and qualifications. |
| /photography | Photography | A gallery of my photography work. |
| detail pages | projects/extracurricular: `title`; jobs: `{title} at {company}`; education: `{degree} - {institution}`; volunteer: `{title} - {organization}` | frontmatter `description` (education: `field`) |

Layout keywords: Computer Engineering, Robotics, Embedded Systems, Software Development, Portfolio, Concordia University, ROS2, Autonomous Systems. OpenGraph type website, locale en_US; Twitter card summary_large_image; no OG image set.

---

## 2. Content model

All content lives in `content/<collection>/*.mdx`. Files are read with `fs` + `gray-matter` in `lib/mdx.ts`; slug = filename without `.mdx`. Bodies are plain Markdown rendered at runtime with `react-markdown` + `remark-gfm` (not compiled as MDX). `mdx-components.tsx` is an empty passthrough, so there are no custom MDX components, no JSX, and no raw HTML in any body. The only HTML in content is the `<span class="...">` markup inside `content/about/index.mdx` `deepDive` strings, injected with `dangerouslySetInnerHTML`.

Unquoted YAML dates (`2024-07-25`) are parsed by gray-matter into JS `Date` objects, then formatted with `toLocaleDateString('en-US', { month: 'short', year: 'numeric' })` in the browser's local timezone (see section 9, date shift bug).

### 2.1 projects (`ProjectFrontmatter`)

| Field | Type | Meaning / use |
|---|---|---|
| title | string | Card and page title |
| term | string, "Fall 2025" style | Grouping and sorting key everywhere. Not derived from dates |
| description | string, optional | Card blurb (line-clamped) and page lead |
| startDate, endDate | date, optional | Display only ("Jan 2024 — May 2024"; empty endDate shows "Present"). `getProjects()` falls back to legacy `date` when `startDate` is missing |
| date | date | Legacy field still present in 9 files; unused unless startDate is absent |
| tags | string[] | Chips; cards show first 3 or 4, timeline subtitle = first 3 joined with " • " |
| image | path | Square thumbnail on cards, timeline, and the 64 px icon on the detail page |
| coverImage | path | Wide header on the detail page (falls back to `image`) |
| galleryImages | path[] | "Gallery" strip at the bottom of the detail page |
| github | url | "View Source" button and a GitHub icon on cards |
| demo | url | "Live Demo" button (empty in every entry) |
| report | path | "View Report" button with `download` attribute (only `ekf-sensor-fusion` sets it) |
| featured | boolean | Home "Featured Projects" |
| status | `completed` / `in-progress` / `archived` | Dot + label on detail page; cards show a badge only for "In Progress" or "Archived" |
| projectType | array of `Personal` / `Competition` / `IEEE Concordia` / `Academic` / `Job` | Shown joined with " • "; the value `Research` is used by one entry but is not in the type |

Sorting: `getProjects()` sorts by term, year descending, then a season rank where Fall=1, Winter=2, Summer=3 descending (so within one year: Summer, Winter, Fall, which is not calendar order). The `/projects` page regroups with `groupByAcademicTerm` (`lib/utils.ts`), which orders groups year descending then Fall, Summer, Winter (calendar order, newest first). Home featured list: `featured === true`, in-progress first, then `startDate` descending, first 6.

### 2.2 jobs (`JobFrontmatter`)

title, company, term, location, startDate, endDate (empty = "Present"), description, technologies (string[]), type (`full-time` / `part-time` / `internship` / `contract`), image, coverImage, galleryImages, featured. Home shows the first 3 featured jobs in `getJobs()` order (same year-desc, Fall=1/Winter=2/Summer=3 ranking). `/experience` groups by term.

### 2.3 education (`EducationFrontmatter`)

institution, degree, field, term, startDate, endDate, location, gpa (string, empty), honors (string[]), coursework (string[]), image, coverImage, galleryImages, featured.

### 2.4 volunteer (`VolunteerFrontmatter`)

title, organization, term, startDate, endDate, description, image, coverImage, galleryImages, featured. Not part of the home timeline. Appears on `/extracurricular` (merged) and `/volunteer`.

### 2.5 extracurricular (`ExtracurricularFrontmatter`)

title, term, description, startDate, endDate, type (`competition` / `workshop` / `photography` / `event` / `volunteer` / `leadership` / `other`; every entry is `competition`), location, tags, image, coverImage, galleryImages, link (external URL, "View More" button), award (string, shown with a trophy emoji), featured (only used by the disabled home preview).

### 2.6 homepage (`content/homepage/index.mdx`, frontmatter only, `HomepageContent`)

`hero.tagline`, `hero.videoCaption`, `aboutPreview.quote`, `aboutPreview.technicalInterests[]`, `projectsPreview.subtitle`, `extracurricularPreview.subtitle`, `experiencePreview.subtitle`, `timeline.subtitle`. Each falls back to a default in `lib/mdx.ts` if missing.

### 2.7 about (`content/about/index.mdx`, frontmatter only, `AboutPageContent`)

`deepDive[]` (HTML strings), `technicalSkills[]` of `{category, skills[]}`, `strengths[]`, `weaknesses[]`, `interests[]` of `{icon, label}` (icon is a lucide name; the page's icon map only knows Cpu, Cog, Code, Wrench, GraduationCap, Mail, Github, Linkedin, MapPin, so the five configured icons all fall back to Cpu).

### 2.8 How term works

`term` is a free string "Season YYYY". Seasons: Winter = Jan to Apr, Summer = May to Aug, Fall = Sept to Dec. Three different sort helpers exist (`lib/mdx.ts`, `lib/timeline.ts`, `lib/utils.ts`) with different season rankings; the calendar-correct one is Winter < Summer < Fall within a year. A term that does not match the pattern (MIMIC uses "Fall 2025 - Winter 2025") is parsed as season "Fall", year 2025, but forms its own separate group heading.

---

## 3. Content entries

All image paths below are under `public`, i.e. `/images/uploads/x.jpg` is `public/images/uploads/x.jpg`. Sizes and dimensions are in `v1-assets.json`.

### 3.1 projects (13)

| Slug | Title | Term | Start to end | Status | Featured | Type | GitHub / links |
|---|---|---|---|---|---|---|---|
| numic-robotics | MIMIC — Capstone Project | Fall 2025 - Winter 2025 | 2025-09-01 to (empty) | in-progress | yes | Academic, Research | https://github.com/orgs/The-Mimic-Robotics/repositories |
| linear-systems-controller | Modern Control Theory — Linear Systems Project | Fall 2025 | 2025-09-22 to 2025-12-15 | completed | no | Academic | https://github.com/ac-pate/ELEC-4E1-Linear-Systems ; `report: ''` |
| ekf-sensor-fusion | Extended Kalman Filter — IMU/GNSS Fusion | Fall 2025 | 2025-10-01 to 2025-12-01 (legacy `date: 2024-09-01`) | completed | yes | Academic | https://github.com/ac-pate/EKF-Project ; report `/pdf/473_report_achal_patel_40227663.pdf` |
| rna-folding-ml | 2D RNA Folding ML Class Competetion | Fall 2025 | 2025-10-01 to 2025-12-01 | completed | yes | Academic | https://github.com/ac-pate/Evolutionary-Algorithms-and-Machine-Learning |
| lerobot-intro-to-imitation-learning | LeRobot — Intro to Imitation Learning | Summer 2025 | 2025-05-18 to 2025-07-26 | completed | yes | Personal | none |
| definitely-overkill-robowars-2025 | Definitely Overkill — Robowars 2025 | Winter 2025 | 2025-01-01 to 2025-05-17 | completed | yes | Personal, Competition | https://github.com/ac-pate/Definitely-Overkill---Robowars-2025 |
| sumo-robot | Black Copy: Back with Vengeance — Robowars '25 | Winter 2025 | 2024-11-01 to 2025-05-17 | completed | yes | Personal, Competition | https://github.com/ac-pate/robowars2025 |
| ble-rfid-scanner-and-competition-management-app | BLE RFID Scanner & Comp. Management App | Winter 2025 | 2025-01-01 to 2025-04-23 | completed | no | Academic | https://github.com/ac-pate/RFIDscannerApp |
| iot-automation | The Smart Lab IoT Automation Project | Fall 2024 | 2024-09-15 to 2025-01-31 | completed | yes | (none) | `github` field holds a Notion URL: https://ieeeconcordia.notion.site/The-IoT-Automation-Project-11140a16c70980c9b8e5e48b1c04cc15 |
| 6-axis-robotic-arm | 6-Axis Robotic Arm | Summer 2024 | 2024-07-25 to 2025-04-01 | completed | no | IEEE Concordia | https://github.com/ieeeconcordia/The-ROS-Robotic-Arm-Project |
| forest-fire-drone | The Autonomous Drone Project | Summer 2024 | 2024-05-01 to 2024-11-30 | completed | yes | Personal, IEEE Concordia | https://github.com/ac-pate (profile only) |
| autonomous-hovercraft | Autonomous Hovercraft — ENGR 290 | Winter 2024 | 2024-01-22 to 2024-05-01 | completed | no | Academic | https://github.com/ac-pate/Autonomous-Hovercraft |
| black-copy-robowars-2024 | Black Copy — Robowars 2024 | Winter 2024 | 2024-01-23 to 2024-03-23 | completed | no | Personal, Competition | https://github.com/ac-pate/Black-Copy----Autonomous-SumoBot |

`demo` is `''` in every project.

Tags and media per project:

| Slug | Tags | image (thumbnail) | coverImage | galleryImages | Body media / notable body elements |
|---|---|---|---|---|---|
| numic-robotics | Robotics, Imitation Learning, VLA Models, ROS2, Bimanual Manipulation, LeRobot, Teleoperation, Mobile Robotics | `/images/uploads/20250827_224916-1.gif` | `/images/uploads/20250827_191149.jpg` | none | 2 tables; a "Current Status" checklist using emoji bullets (check mark, cycle arrows, hourglass) |
| linear-systems-controller | MATLAB, Simulink, Control Systems, State-Space, Observer Design, PID | `/images/uploads/lab_ecp_equipment_girzoj.jpg` | `/images/uploads/q8_3_pid_noise_comparison_pscxfq.png` | none | "Grade: 90/100" |
| ekf-sensor-fusion | Kalman Filter, Sensor Fusion, MATLAB, IMU, GNSS, State Estimation | `/images/uploads/animation_pipeline_inspection.gif` | `/images/uploads/animation_ins_vs_kalman_a2qvr9.gif` | none | Shortest body (69 words); PDF report button |
| rna-folding-ml | Machine Learning, Python, PyTorch, Transformers, U-Net, ResNet, Bioinformatics, Kaggle | `/images/uploads/hybridrna_architecture.png` | `/images/uploads/deepresunetse_architecture.png` | `training_metrics_deepresunetse.png`, `contact_map_comparison.png`, `batch_size_sweep_-fp16-_analysis.png`, `threshold_sweep_analysis.png`, `pos_weight_sweep_analysis.png`, `model_comparison.png` (all `/images/uploads/`) | 1 table |
| lerobot-intro-to-imitation-learning | LeRobot, Hugging Face, Imitation Learning, Computer Vision, VLA, ACT, Machine Learning, PyTorch | `/images/uploads/single-arm-auto-demo-1.gif` | `/images/uploads/20250604_000350.jpg` | none | text only |
| definitely-overkill-robowars-2025 | Robotics, Jetson Orin Nano, Intel RealSense, OpenCV, YOLO, Point Cloud, Brushless Motors, Embedded Systems, CAD, 3D Printing, ROS, Foxglove | `/images/uploads/screenshot_2025-10-22_032938_zak7ne.png` | `/images/uploads/20250517_010628.jpg` | none | 1 table |
| sumo-robot | Embedded C++, Brushless Motors, VESC, Teensy 4.0, CAD, Advanced 3D Printing, State Machine, Time of Flight | `/images/uploads/screenshot-2025-02-20-090218.png` | (none) | none | Inline body image `![](/images/uploads/screenshot-2025-10-22-032938.png)` (no alt text; byte-identical to Definitely Overkill's thumbnail); 1 table |
| ble-rfid-scanner-and-competition-management-app | Android Studio, BLE, RFID, NFC, Firebase, ESP32, Embedded C++, Hardware Design | `/images/uploads/20250402_234759.jpg` | `''` | none | fenced `plain` ASCII architecture diagram; 1 table |
| iot-automation | IoT, MQTT, Home Assistant, Node-Red, Zigbee, Machine Learning, Coral TPU | `/images/uploads/image_iot.jpg` | `/images/uploads/20241116_234951.jpg` | `/images/uploads/20241123_205531.jpg`, `/images/uploads/20241102_140321.jpg` | horizontal rule + "Technologies / Role / Status" footer lines |
| 6-axis-robotic-arm | ROS2, Python, Inverse Kinematics, Computer Vision, Jetson Nano, 3D Printing | `/images/uploads/imrasage.png` | `/images/uploads/new.png` | none | text only |
| forest-fire-drone | Drone, ArduPilot, Optical Flow, PID Control, Autonomous Systems | `/images/uploads/20241001_221609.jpg` | `/images/uploads/img_9980.jpg` | `20240801_161751.jpg`, `20240801_162018.jpg`, `20240824_094925.jpg`, `20240922_065409.jpg`, `20240922_065554.jpg`, `20250208_160918.jpg` (all `/images/uploads/`) | 1 table |
| autonomous-hovercraft | C, IMU, Ultrasonic Sensors, 3D Printing, CAD, Arduino, GitHub | `/images/uploads/screenshot_20241011_143625_gallery.jpg` | `/images/uploads/screenshot-2024-04-14-175432.png` | `/images/uploads/screenshot-2024-04-14-012848.png`, `/images/uploads/20240325_191222.jpg` | text only |
| black-copy-robowars-2024 | Robotics, Embedded Systems, CAD, 3D Printing, C++, Motor Control, PWM | `/images/uploads/20240317-p1933148.jpg` | `/images/uploads/whatsapp-image-2024-11-26-at-09-49-20_2d907705.jpg` | none | text only |

### 3.2 jobs (3)

| Slug | Title | Company | Location | Term | Start to end | Type | Featured | Technologies |
|---|---|---|---|---|---|---|---|---|
| cuarl-robotics-intern | Robotics Research Intern | Concordia University Aerospace Robotics Lab (CUARL) | Montreal, QC | Summer 2025 | 2025-05-01 to 2025-12-01 | internship | yes | ROS2, Python, C++, CAN Bus, Gazebo, ZED SDK, ArUco, Xacro |
| microchip-validation-intern | Validation Engineering & Semiconductor Design Intern | Microchip Technology Inc. | Montreal, QC | Fall 2024 | 2024-09-02 to 2024-12-19 | internship | yes | SystemVerilog, Pytest, Linux, Git, CI/CD, Jenkins |
| concordia-ta | Undergraduate Teaching Assistant | Concordia University | Montreal, QC | Summer 2024 | 2024-05-01 to (empty, shows "Present") | part-time | yes | C++, VHDL, Digital Logic, FPGA, Microcontrollers |

Descriptions (verbatim):

- cuarl: "Working on CRAWLR (Concordia Robotic Articulated Wheel-Legged Rover), an experimental space-rover platform for push–pull locomotion research in unstructured planetary terrain."
- microchip: "Collaborated with engineers in validating hardware for 800G Ethernet PHYs with 112G PAM4 SerDes used for high-speed data centers."
- concordia-ta: "Teaching Assistant for multiple engineering courses including System Hardware, Digital Design using HDL, and Intro to C++ Programming."

Media:

| Slug | image | coverImage | galleryImages |
|---|---|---|---|
| cuarl-robotics-intern | `/images/uploads/20250806_180732-1.gif` | `/images/uploads/screenshot_2025-06-12_173712_vbkktl.png` | none |
| microchip-validation-intern | `/images/uploads/20241220_165225.jpg` | `/images/uploads/20241004_100549.jpg` | `/images/uploads/20241213_074714.jpg`, `/images/uploads/20241220_151604.jpg` |
| concordia-ta | `/images/uploads/img_7778_jbumzr.jpg` | `/images/uploads/IMG_7789.JPG` | none |

Bodies are headings and bullet lists only (no images, tables, or embeds).

### 3.3 education (1)

| Slug | Degree | Institution | Field | Term | Start to end | Location | GPA | image |
|---|---|---|---|---|---|---|---|---|
| concordia-beng | Bachelor of Engineering | Concordia University | Computer Engineering (Co-op) | Fall 2022 | 2022-09-01 to 2026-05-01 | Montreal, QC | `''` | `/images/uploads/concordia.png` (225x225 logo) |

- honors: "1st Place - CEC 2025 (National Champions)", "2nd Place - QEC 2025", "1st Place - Englympic 2024", "4th Place - Robowars 2024"
- coursework: C++ OOP, Data Structures & Algorithms, Computer Architecture, Continuous & Discrete Time Signals, Control Systems, Digital Electronics, Probability & Statistics
- Body: "Competitions & Awards" list (adds "3rd Place - Autonomous Hovercraft Class Competition" and "IEEExtreme 18.0 - Global 24-Hour Programming Competition") and "Relevant Courses" list (adds Autonomy for Mobile Robots (ELEC 484), Linear Systems (ELEC 481), Evolutionary Algorithms and Machine Learning (COEN 432)).

### 3.4 volunteer (4)

| Slug | Title | Organization | Term | Start to end | Featured | image | coverImage | galleryImages |
|---|---|---|---|---|---|---|---|---|
| wieee-intro-to-robotics | Formula WIEEE — Intro To Robotics | IEEE Concordia x Women in Engineering (WIE) | Fall 2025 | 2025-10-11 to 2025-10-11 | yes | `/images/uploads/img_5381.JPG` | `''` | `[]` |
| intro-to-microcontrollers-workshop | Intro to Microcontrollers Using ESP32 | IEEE Concordia | Winter 2025 | 2025-01-30 to 2025-01-31 | no | `/images/uploads/img_7005.JPG` | `''` | `[]` |
| intro-to-3d-modeling-and-3d-printing-and-fusion | Intro to 3D Modeling and Printing Using Fusion 360 | IEEE Concordia | Fall 2024 | 2024-10-16 to 2024-10-17 | no | `/images/uploads/20241008_211248.jpg` | `''` | `[]` |
| ieee-vp-projects | Vice President of Projects | IEEE Concordia Student Branch | Summer 2024 | 2024-05-01 to 2025-05-01 | yes | `/images/uploads/20241023_215846.jpg` | `/images/uploads/DSCF3078.JPG` | `20241102_140321.jpg`, `20250121_211857.jpg`, `20250201_122258.jpg`, `20250131_231039.jpg`, `DSCF3024.JPG`, `img_6946.JPG` (all `/images/uploads/`) |

Descriptions (verbatim):

- wieee: "Designed and delivered a comprehensive robotics crash course for 120+ participants in a beginner-friendly robot racing competition."
- microcontrollers: "A hands-on workshop taking students from zero to WiFi-controlled LEDs — covering fundamentals of embedded programming, GPIO, sensors, and wireless communication."
- 3d modeling: "A hands-on workshop teaching CAD fundamentals, 3D printing workflow, and print-in-place design — culminating in participants designing their own functional wire holder."
- vp projects: "Led 6+ technical projects, mentored dozens of students, and secured ~$11,000 in funding — building the next generation of IEEE Concordia's engineering community."

Bodies: `ieee-vp-projects` and `wieee-intro-to-robotics` each have one table; the two workshop entries have a malformed details block that is meant to be a table (section 9, item 44). No images in bodies.

### 3.5 extracurricular (8)

All have `type: competition`.

| Slug | Title | Term | Start to end | Location | Award | Featured | link |
|---|---|---|---|---|---|---|---|
| robowars-2025 | Robowars '25 | Summer 2025 | 2025-05-17 | Concordia University, Montreal | `''` | yes | `''` |
| canadian-engineering-competition-cec | Canadian Engineering Comp. (CEC) '25 | Winter 2025 | 2025-03-15 to 2025-03-17 | Halifax, NS | 1st Place — National Champions | yes | `''` |
| makeuoft-2025 | MakeUofT '25 | Winter 2025 | 2025-02-15 to 2025-02-16 | University of Toronto, Toronto, ON | `''` | no | https://github.com/ac-pate/MakeUofT |
| quebec-engineering-competition-qec | Quebec Engineering Competition (QEC) '25 | Winter 2025 | 2025-01-23 to 2025-01-26 | Montreal, QC | 2nd Place | yes | `''` |
| englympic | Englympic '24 | Fall 2024 | 2024-11-15 | Concordia University, Montreal, QC | 1st Place | yes | `''` |
| robowars-2024 | Robowars '24 | Winter 2024 | 2024-03-17 | Concordia University, Montreal | 4th Place | no | `''` |
| makeuoft-2024 | MakeUofT '24 | Winter 2024 | 2024-02-17 to 2024-02-18 | University of Toronto, Toronto, ON | `''` | no | `''` |
| ieeextreme | IEEEXtreme 18.0 | Fall 2023 | 2023-10-19 to 2023-10-20 | Remote (Global Competition) | `''` | no | https://ieeextreme.org/ |

Tags and media:

| Slug | Tags | image | coverImage | galleryImages | Body media |
|---|---|---|---|---|---|
| robowars-2025 | Robotics, Sumo, Autonomous, BLDC, Computer Vision, Embedded Systems, CAD | `/images/uploads/20250517_105750.jpg` | `''` | `[]` | 1 table |
| canadian-engineering-competition-cec | Winner, National Champion, Robotics, Hackathon | `/images/uploads/copy-of-img_5391.JPG` | `/images/uploads/copy-of-war_3735.jpg` | `/images/uploads/copy-of-war_4786.JPG`, `/images/uploads/img_20250318_001622_482.webp` | 2 tables, horizontal rule, italic closing line |
| makeuoft-2025 | OpenCV, Intel RealSense, Jetson Nano, Arduino Nano, YOLO, Whisper, Accessibility, Hackathon | `/images/uploads/20250216_060005.jpg` | `/images/uploads/20250216_125707.jpg` | `[]` | 1 table; fenced ASCII architecture diagram with arrows |
| quebec-engineering-competition-qec | Competition, Runner-up, Robotics, Hackathon, ESP8266 | `/images/uploads/2025-01-18_cqi_2025_-_banquet__evo-244.jpg` | `/images/uploads/2025-01-18_cqi_2025_-_banquet__evo-31.jpg` | `/images/uploads/20250118_182754.jpg`, `/images/uploads/2025-01-18_cqi_2025_-_banquet__evo-243.jpg`, `/images/uploads/fb_img_1739377286918.jpg` | Inline body image `![Our robot built in 8 hours](/images/uploads/fb_img_1739377378023.jpg)`; 1 table |
| englympic | Winner, Robotics, Hackathon, ESP8266, Remote Control | `/images/uploads/20241026_171937.jpg` | `''` | `[]` | 1 table |
| robowars-2024 | Robotics, Sumo, Autonomous, Embedded Systems, Solo Build | `/images/uploads/website-2-0-2.png` | `''` | `[]` | text only |
| makeuoft-2024 | CAD, Fusion 360, Computer Vision, Arduino, Accessibility, Hackathon | `/images/uploads/20240218_145831.jpg` | `/images/uploads/20240217_145723.jpg` | `/images/uploads/20240218_113753.jpg` | 1 table |
| ieeextreme | Programming, Python, C++, Algorithms, 24-Hour | `''` | `''` | `[]` | text only |

### 3.6 Embedded media summary

- Custom MDX components: none. Raw HTML in bodies: none.
- YouTube embeds in content: none. The only YouTube use is the hero background (`YOUTUBE_ID = 'aq0iCOYylgI'` in `components/sections/Hero.tsx`).
- Inline body images: 2 (`sumo-robot`, `quebec-engineering-competition-qec`).
- Galleries: 9 entries have `galleryImages` (rna-folding-ml 6, forest-fire-drone 6, ieee-vp-projects 6, qec 3, iot-automation 2, autonomous-hovercraft 2, microchip 2, cec 2, makeuoft-2024 1). Rendered by `HorizontalGallery` (GSAP pinned horizontal scroll).
- PDFs linked from content: 1 (`ekf-sensor-fusion` report). `public/pdf/ml_report_rev2.pdf` exists but nothing links to it.
- CAD: `public/cads/drone_frame_chassy.obj` + `.mtl` exist but nothing references them (three.js is used only for the timeline starfield, not for a model viewer).
- GIFs used as thumbnails/covers: 5 (section 7).
- Videos in content: none. All 18 files in `public/videos/uploads` and the two video files in `public/images/uploads` are unreferenced.

---

## 4. Hard-coded copy (verbatim)

### 4.1 `lib/config.ts`

```
name: 'Achal Patel'
title: 'Computer Engineering Student | Robotics & Embedded Systems'
description: 'Portfolio of Achal Patel - Computer Engineering student at Concordia University, passionate about robotics, embedded systems, and autonomous systems.'
tagline: 'Building intelligent machines, one system at a time.'
email: 'achalypatel3403@gmail.com'
social.github: 'https://github.com/ac-pate'
social.linkedin: 'https://www.linkedin.com/in/achal-patel-3ab6b7270'
navItems: Resume (/resume), Projects (/projects), Experience (/experience), Extracurricular (/extracurricular), About (/about), Photography (/photography)
```

`siteConfig.tagline` and `siteConfig.title` are not rendered anywhere. No Twitter/X, Scholar, or other profiles are configured.

### 4.2 Hero (`components/sections/Hero.tsx` + `content/homepage/index.mdx`)

- Top label (hard-coded, uppercase, accent with glow): "Undergraduate Portfolio"
- Name (hard-coded, two lines, Poppins black italic): "ACHAL" (solid white) / "PATEL" (outline only)
- Tagline (homepage MDX): "Robotics, Embedded Systems, Code That Moves"
- Buttons: "View Projects" (to `/projects`), "Resume" (to `/resume`)
- Video caption (homepage MDX): "Autonomous Bimanual Handover Using VLA model on LeRobot Framework — Mimic Robotics Capstone Project"

### 4.3 About preview on home (`components/sections/AboutPreview.tsx` + homepage MDX)

- Heading: "About Me."
- Image alt for the diagram: "Engineering Career Path Diagram" (`/images/about/career_path.png`, hidden below `md`)
- Profile image alt: "Achal Patel"; the photo links to `/about`
- Quote (homepage MDX): "I'm obsessed with autonomous robotics where embedded control systems meet modern AI. From writing hardware drivers & sensor fusion to training VLA models, I'm passionate about building robots for the real world."
- Label: "Technical Interests & Expertise"
- Chips (homepage MDX): Imitation Learning, VLA Models, Bimanual Manipulation, ROS2, Modern Control Systems, Sensor Fusion, Embedded Systems, Machine Learning, Full-Stack Robotics
- Button: "Read My Full Story" (to `/about`); icon links GitHub, LinkedIn, Email (mailto)
- Commented-out role line (not rendered): "4th Year Computer Engineering @ Concordia | Teaching Assistant @ Concordia | Robotics Researcher @ CUARL | Team Lead @ Mimic Robotics"
- Unused `InfographicSummary` component in the same file (not rendered): quote "I build intelligent machines that interact with the physical world." plus the old strengths/weaknesses in 4.9.

### 4.4 Other home section copy

- Featured Projects subtitle (MDX): "Selected work in robotics, embedded systems, and software." Empty state: "Projects coming soon." Link: "View all projects"
- Experience subtitle (MDX): "Professional experience in robotics, embedded systems, and engineering." Empty state: "Experience details coming soon." Link: "View all experience"
- Extracurricular preview (disabled): heading "Featured Extracurricular", subtitle (MDX) "Competitions, awards, and notable achievements.", link "View all extracurricular activities", empty state "Extracurricular activities coming soon."
- Timeline: 3D variant heading "My Journey." (subtitle from MDX is empty); static variant heading "Journey." with subtitle "My path through education, work, and projects."; column labels "Projects", "Experience", "Activities"; buttons "List View" / "3D View"; per-term counter "N item(s)"; empty column shows a dash.
- `SectionHeading` appends an accent-coloured "." to every title.

### 4.5 About page (`app/about/AboutPage.tsx` + `content/about/index.mdx`)

Headings: "About Me.", "The Deep Dive", "Strengths & Weaknesses", "Strengths", "Weaknesses", "Education" ("View all"), "Connect" (Email, GitHub, LinkedIn, "Montreal, QC"), "Technical Skills", "Interests". Empty state: "Education details coming soon."

The Deep Dive, verbatim with markup removed (accent = burgundy bold spans, emph = white medium spans):

1. "I came to Concordia with an interest in Chip Design. Computer Engineering was a deliberate choice aimed at semiconductor and low level systems work. Robotics was not the plan. I signed up for a competition just to participate, which meant I had to build a robot. That robot did not perform well. [emph]What mattered was that I immediately wanted to build a better one.[/emph]"
2. "I interned at [accent]Microchip Technology[/accent], validating 800G Ethernet PHYs and receiving training on NASA’s [emph]HPSC[/emph] spaceflight computing architecture. The work was solid and technically rigorous. At the same time, I was leading and building projects through [accent]IEEE Concordia[/accent], spanning robotics, embedded electronics, FPGA design, and IoT automation. That breadth became intentional, not accidental."
3. "After qualifying in the [emph]Quebec Engineering Competition[/emph], the direction became clear. I did not want to be the person manufacturing the chip. I wanted to be the one using it to build intelligent machines. At [accent]Canadian Engineering Competition[/accent] (Nationals), our team won by such a margin that it surprised even the organizers by rejecting the expected approach and committing to a out of box solution."
4. "Since then, I have focused fully on robotics. I completed a research internship at [accent]CUARL[/accent] working on an articulated wheel-legged rover, developing ROS2 Teleopeation, Moveit2 pipelines and perception based position estimation system. I am currently co leading [accent]MIMIC Capstone[/accent] Project in partnership with McGill’s MRL, building Mobile Bimanual robotic systems that learn from human demonstration using [emph]Imitation Learning and VLA Models[/emph]."

Technical skills:

| Category | Skills |
|---|---|
| Languages | Python, C/C++, Bash, MATLAB, VHDL, SystemVerilog |
| Robotics Stack | ROS2, ros2_control, ros2_canopen, MoveIt2, Gazebo, URDF/Xacro, ArduPilot, LeRobot, Nav2 |
| Perception & State Estimation | SLAM, Kalman Filtering, Sensor Fusion, Visual Odometry, Stereo Vision, Point Clouds, ArUco Markers, OpenCV, ZED SDK, Intel RealSense, EKF/UKF |
| AI & Learning | PyTorch, Hugging Face, Imitation Learning, Behavior Cloning, Reinforcement Learning, Vision Language Action Models, YOLO, Transformers, TensorFlow |
| Embedded & Hardware | ESP32, STM32, Teensy, Jetson Nano / Orin, FPGA, Motor Drivers, Encoders, Arduino, Raspberry Pi, Coral TPU, VESC |
| Protocols & Comms | CAN Bus, SPI, I2C, UART, Ethernet, MQTT, BLE, WiFi, Zigbee |
| Tools & Infrastructure | Linux, Git, Docker, Fusion 360, 3D Printing, KiCad, Home Assistant, Node RED, Firebase, Android Studio, Grafana, InfluxDB |

Strengths:

- "Comfortable across the full stack — Hardware, Firmware to ML inference."
- "Can take a project from CAD to competition podium, solo if needed."
- "Multi-disciplinary builder: robotics, ML, electronics, FPGA, IoT, whatever needs doing."
- "Thinks outside the expected solution when it matters."

Weaknesses:

- "Will over-scope a project if not stopped early."
- "Tendency to optimize past diminishing returns."
- "Sometimes prioritizes build quality over shipping speed."
- "Runs on coffee. This is a hard dependency."

Interests (icon name, label): Rocket / Space Systems; Camera / Photography; Film / Cinema; Mountain / Hiking & Travel; TrendingUp / Investing.

### 4.6 List page intros

- Projects: "Projects." / "A collection of my work in AI/ML, robotics, electronics, and software engineering." Empty: "Projects coming soon."
- Experience: "Experience." / "Professional experience in robotics research, semiconductor validation, and engineering education." Empty: "Experience details coming soon."
- Extracurricular: "Extracurricular." / "Competitions, Events, Workshops, Leadership roles, and Volunteer Activities beyond academics and jobs." Empty: "Extracurricular activities coming soon."
- Volunteer: "Volunteer Work." / "Leadership roles, community service, and volunteer activities." Empty: "Volunteer work coming soon."
- Education: "Education." / "Academic background in computer engineering with focus on robotics and embedded systems." Empty: "Education details coming soon."
- Page H1s on list pages are uppercase via CSS.

Detail page labels: "Back to Projects", "Back to Experience", "Back to Education", "Back to Extracurricular", "Back to Volunteer Work", "View Source", "View Report", "Live Demo", "View More", "Honors & Awards", "Relevant Coursework", "Gallery", "GPA: {gpa}", status labels "completed" / "in progress" / "archived" (capitalised by CSS), card badges "In Progress" / "Archived", aria labels "View on GitHub" / "View Demo".

### 4.7 Resume page (`app/resume/ResumePage.tsx`)

- Heading: "Resume."
- Intro: "My professional experience, education, and skills. Additionally, Letter of Reccomendations from my previous employers."
- Button "Download PDF": `https://github.com/ac-pate/LaTeX-Resume/releases/latest/download/resume.pdf` with `download="Achal_Patel_Resume.pdf"`
- Small label (mobile only): "Reference Letters"
- Button 1: desktop "LOR — Research Supervisor (Concordia CUARL)", mobile "Research Supervisor LOR", href `/pdf/reference-letter-cuarl.pdf` (exists, 242 KB)
- Button 2: desktop "LOR — Capstone Supervisor (McGill MRL)", mobile "TA Coordinator LOR", href `/docs/reference-letter-ta.pdf` (file and folder do not exist)
- Preview panel title: "Resume Preview"; link "Open Full View" (same GitHub PDF URL); iframe `https://docs.google.com/viewer?url=<encoded GitHub PDF URL>&embedded=true`
- Fallback card: "Can't see the preview? Access the resume directly:" with links "View on GitHub" (PDF URL) and "View LaTeX Source" (`https://github.com/ac-pate/LaTeX-Resume/blob/main/resume_2025.tex`)
- Footer note: "This resume is maintained as a LaTeX document and automatically compiled on each push via GitHub Actions."

There is no resume or CV PDF inside this repository. The resume is pulled from the latest GitHub release of `ac-pate/LaTeX-Resume`.

### 4.8 Footer, 404, photography, preloader

- Footer: "© {current year} Achal Patel", icon links GitHub / LinkedIn / Email, "Built with Next.js"
- 404: "404", "Page not found", "The page you're looking for doesn't exist or has been moved.", buttons "Back to Home", "Go Back"
- Photography: "Photography", "Gallery coming soon.", "This section will feature a curated collection of my photography work."
- Preloader mobile gate (shown under 1024 px): "Desktop Recommended", "This interactive portfolio is highly optimized for desktop experiences including 3D transitions and spatial audio.", "Continue Anyway"
- Sound toggle: aria "Toggle sounds", prompt "Enable audio"

### 4.9 Defaults and dead copy (in code, not shown on the live site)

`lib/mdx.ts` default about content (used only if the MDX file is missing):

- deepDive: "As a 4th year Computer Engineering student at Concordia, I live at the intersection of bits and bolts." / "Through IEEE Concordia and later CUARL, I've dedicated thousands of hours to mastering autonomous systems." / "Today, my focus is MIMIC: a dual-arm humanoid robot that doesn't just follow code, but learns through imitation."
- strengths: "Addicted to precision machining and control theory." / "Fluent in low-latency communication (CAN, SPI, C++)." / "High torque problem-solving capacity under pressure."
- weaknesses: "Cannot stop optimizing until O(1) is achieved." / "Propensity to disassemble and 'improve' working devices." / "CPU stalls when coffee levels fall below 20%."
- default quote: "I'm obsessed with autonomous robotics where embedded control systems meet modern AI. From writing hardware drivers & sensor fusion to training VLA models, I'm passionate about building robotic solutions that actually perceive and act in the real world."

`components/sections/About.tsx` (not imported anywhere): heading "About Me", subtitle "Engineer at heart, builder by nature.", three paragraphs beginning "I'm a computer engineering student with a passion for building systems that bridge the gap between software and hardware...", and four skill cards (Software Development, Embedded Systems, Robotics, Problem Solving). `components/sections/Projects.tsx` (not imported): "Featured Work" / "A selection of projects that showcase my skills and interests."

### 4.10 `Docs/USER_INFO.md` (background facts, "Last Updated: January 2026")

Not rendered on the site but it is the richest fact sheet in the repo. Key facts not stated elsewhere on the site:

- Status line: "4th Year Computer Engineering Student (Co-op)", Concordia University, Montreal; "International student from India"; "Graduation: May 2026".
- CUARL: supervisor Dr. Krzysztof Skonieczny; "Summer 2025 – December 2025 (Full-time summer, Part-time fall)"; motor control over CAN (EPOS4); Xacro conditional plugin loading for sim/hardware switching; "Enabled closed-loop control for motion algorithms (previously only open-loop)".
- Microchip position is written as "Validation Engineering Intern".
- TA duration: "Summer 2024 – Present".
- MIMIC: "Fall 2025 – Present", supervisors Dr. Krzysztof Skonieczny (Concordia) and Dr. Meyer (McGill), team of 7 (2 leads).
- Competition table (CEC 2025 1st, QEC 2025 2nd, Englympic 2024 1st, MakeUofT 2024/2025 participated, Robowars 2024 4th solo, Robowars 2025 two robots, IEEEXtreme 18.0 2023, Autonomous Hovercraft 2024 "4th Place (3rd in hearts)").
- Workshop attendance: about 35, about 35, 120+.
- Skill tiers (Expert / Advanced / Proficient), personal interests (rockets and SpaceX, space, movies, photography, gardening, hiking, travel, investing, cybersecurity), career direction ("Space robotics would be the dream", preference for startups or research labs), and a list of self-descriptions ("I genuinely liked chip manufacturing. I just liked robotics more.", "I want to be the one USING that HPSC chip, not the one MAKING it.", "Prefers black color for all builds").
- No mention of a startup anywhere in this repo (the capstone entry will need that from the Obsidian knowledge base).

---

## 5. Profile picture hover effect, hero video, PDFs

### 5.1 Profile picture hover cycle

Location: `components/sections/AboutPreview.tsx` (home page "About Me" section). It is not in Hero, GlitchEffects, or the About page.

How it works:

1. A constant array `FLICKER_IMAGES` holds 12 paths; a feature flag `ENABLE_IMAGE_FLICKER = true`.
2. React state `currentImageIndex` (starts at 0) and `isHovering`.
3. `onMouseEnter` on the photo link sets `isHovering = true` and calls `playFlickerSound()`; `onMouseLeave` sets it false and calls `stopFlickerSound()`.
4. While hovering, a `setInterval` of 220 ms does `index = (index + 1) % 12`. The comment says the interval is synced to the burst rate of `camera-flicker.mp3`.
5. A single `next/image` `<Image fill priority className="object-cover scale-110">` has its `src` swapped to `FLICKER_IMAGES[index]`. There is no preloading and no crossfade; each new frame is a hard cut and is fetched on demand through the Next image optimizer from multi-megabyte originals (several frames are 11 to 13 MB JPEGs), so the first pass stutters.
6. On mouse leave the interval stops and the image stays on whatever frame it reached (it does not reset to the original). Touch devices never trigger it.
7. Around it: the photo is clipped by an animated "blob" border-radius keyframe (`animate-blob`), with two extra animated rings and a mouse-tracking `GlowWrapper` (spread 160, innerBleed 300). Container sizes 180 px (mobile) up to 420 px (2xl).

Exact cycle order:

| # | Path | Exists | Size | Pixels | Note |
|---|---|---|---|---|---|
| 0 | `/images/hero/031058170035.jpg` | yes | 1.28 MB | 2075x2075 | The resting profile photo (square) |
| 1 | `/images/uploads/DSCF3024.JPG` | yes | 13.29 MB | 6000x4000 | |
| 2 | `/images/uploads/IMG_7786.JPG` | NO | | | Missing from disk and never in git history; this frame 404s |
| 3 | `/images/uploads/DSCF3078.JPG` | yes | 12.38 MB | 6000x4000 | |
| 4 | `/images/uploads/20240801_162018.jpg` | yes | 3.95 MB | 4000x2252, EXIF rotate 90 | |
| 5 | `/images/uploads/img_20241024_121548_698.jpg` | yes | 0.53 MB | 512x512 | |
| 6 | `/images/uploads/20240217_145723.jpg` | yes | 3.22 MB | 4000x3000, EXIF rotate 90 | |
| 7 | `/images/uploads/DSCF2999.JPG` | yes | 11.05 MB | 6000x4000, EXIF rotate 270 | |
| 8 | `/images/uploads/20250216_060005.jpg` | yes | 6.76 MB | 4000x2252, EXIF rotate 90 | |
| 9 | `/images/uploads/IMG_7778.JPG` | yes | 7.89 MB | 6000x4000 | |
| 10 | `/images/uploads/20241220_151604.jpg` | yes | 2.73 MB | 4000x2252, EXIF rotate 90 | |
| 11 | `/images/uploads/20241220_165236.jpg` | yes | 2.52 MB | 4000x2252, EXIF rotate 90 | |

Eleven usable frames, about 65 MB of source images. Rebuild suggestion: pre-crop each frame to a 480 px square WebP (about 30 to 60 KB each, under 0.6 MB total), preload them on first hover (or stack them as absolutely positioned `<img>` elements and toggle one class), and step through with one timer or a CSS `steps()` animation. No sound, no blob animation. Decide which photo replaces frame 2 (`IMG_7782.JPG` and `IMG_7789.JPG` from the same shoot exist; `temp_about_old.tsx` references both).

### 5.2 Home background video

- Live behaviour: `USE_YOUTUBE = true`, so the hero loads the YouTube IFrame API and plays video id `aq0iCOYylgI` muted, looped, oversized to cover the viewport, forcing hd1080/hd720. Scroll progress drives opacity and audio.
- Local file (fallback branch, same clip per the code): `public/videos/bg_1080p.mp4`, 21.2 MB, 1906x1080, 30.2 s, about 59.6 fps, H.264, 5.6 Mbps, has audio.
- Older alternate, unreferenced: `public/videos/hero_bg_1_1080p.mp4`, 10.7 MB, 1920x1080, 33.2 s, 59.6 fps, H.264, no audio.
- `.env.local` defines `NEXT_PUBLIC_VIDEO_URL` (commented as a Cloudflare R2 video URL), but no code reads it.
- Caption shown over it: "Autonomous Bimanual Handover Using VLA model on LeRobot Framework — Mimic Robotics Capstone Project".

### 5.3 PDFs

| File | Size | Linked from | How |
|---|---|---|---|
| `public/pdf/reference-letter-cuarl.pdf` | 242 KB | `app/resume/ResumePage.tsx` | LOR button 1, opens in a new tab |
| `public/pdf/473_report_achal_patel_40227663.pdf` | 1.83 MB | `content/projects/ekf-sensor-fusion.mdx` `report:` | "View Report" button with `download` |
| `public/pdf/ml_report_rev2.pdf` | 1.84 MB | nothing | Orphan (looks like the RNA folding course report) |
| `/docs/reference-letter-ta.pdf` | missing | `app/resume/ResumePage.tsx` | LOR button 2, 404 |
| Resume PDF | not in repo | `ResumePage.tsx` | `https://github.com/ac-pate/LaTeX-Resume/releases/latest/download/resume.pdf` |

---

## 6. Timeline

### 6.1 How it is built

`getTimeline()` in `lib/mdx.ts` concatenates four collections (volunteer is excluded) into `TimelineItem` objects:

| Collection | type | title | subtitle | tags | link | image |
|---|---|---|---|---|---|---|
| projects | `project` | `title` | first 3 tags joined with " • " | tags | `/projects/{slug}` | `image` |
| jobs | `job` | `title` | `company` | technologies | `/experience/{slug}` | `image` |
| education | `education` | `degree` | `institution` | coursework | `/education/{slug}` | `image` |
| extracurricular | `extracurricular` | `title` | `description` | tags | frontmatter `link` (external URL or empty) | `image` |

Each also carries `term`, `date` (= startDate) and `endDate`. Because extracurricular items use the frontmatter `link` rather than `/extracurricular/{slug}`, six of the eight timeline cards for competitions link to `#` and two link off-site (see section 9).

`lib/timeline.ts`:

- `sortTimelineItems(items, ascending=false)`: by term year descending, then season with Winter=2, Summer=7, Fall=11 descending (Fall, Summer, Winter), then within a term: entries with no endDate first, then endDate descending.
- `groupItemsByTerm(items)`: one group per distinct `term` string, each item only once (dedupe key = slug, else link, else title+term), groups returned oldest first and reversed by the components.
- `filterItemsByType`, `formatDateRange` ("Sep 2022 - Dec 2022", or "... - Present").
- The date-based helpers (`getAcademicTerm`, `isDateInTerm`, and so on) are no longer used.

Display:

- `TimelineStatic`: term headings newest first; under each, three columns: Projects | Experience (jobs then education) | Activities (extracurricular). Each card: thumbnail, date range, title, subtitle, first 2 tags. Left border colour by type (project blue, job emerald, education violet, extracurricular amber).
- `Timeline3D`: same data and ordering, three lanes (project x=-2.5, job/education x=0, extracurricular x=2.5), cards placed along Z and the camera flies through them on scroll, with a 6000-point starfield.

### 6.2 The resulting list (as rendered, newest first)

Fall 2025
- project: Modern Control Theory — Linear Systems Project (Sep 2025 to Dec 2025) `/projects/linear-systems-controller`
- project: Extended Kalman Filter — IMU/GNSS Fusion (Oct 2025 to Dec 2025) `/projects/ekf-sensor-fusion`
- project: 2D RNA Folding ML Class Competetion (Oct 2025 to Dec 2025) `/projects/rna-folding-ml`

Fall 2025 - Winter 2025 (its own group because of the non-standard term string)
- project: MIMIC — Capstone Project (Sep 2025 to Present) `/projects/numic-robotics`

Summer 2025
- job: Robotics Research Intern, CUARL (May 2025 to Dec 2025) `/experience/cuarl-robotics-intern`
- project: LeRobot — Intro to Imitation Learning (May 2025 to Jul 2025) `/projects/lerobot-intro-to-imitation-learning`
- extracurricular: Robowars '25 (May 2025) no link

Winter 2025
- project: Definitely Overkill — Robowars 2025 (Jan 2025 to May 2025) `/projects/definitely-overkill-robowars-2025`
- project: Black Copy: Back with Vengeance — Robowars '25 (Nov 2024 to May 2025) `/projects/sumo-robot`
- project: BLE RFID Scanner & Comp. Management App (Jan 2025 to Apr 2025) `/projects/ble-rfid-scanner-and-competition-management-app`
- extracurricular: Canadian Engineering Comp. (CEC) '25 (Mar 2025) no link
- extracurricular: MakeUofT '25 (Feb 2025) links to https://github.com/ac-pate/MakeUofT
- extracurricular: Quebec Engineering Competition (QEC) '25 (Jan 2025) no link

Fall 2024
- project: The Smart Lab IoT Automation Project (Sep 2024 to Jan 2025) `/projects/iot-automation`
- job: Validation Engineering & Semiconductor Design Intern, Microchip Technology Inc. (Sep 2024 to Dec 2024) `/experience/microchip-validation-intern`
- extracurricular: Englympic '24 (Nov 2024) no link

Summer 2024
- job: Undergraduate Teaching Assistant, Concordia University (May 2024 to Present) `/experience/concordia-ta`
- project: 6-Axis Robotic Arm (Jul 2024 to Apr 2025) `/projects/6-axis-robotic-arm`
- project: The Autonomous Drone Project (May 2024 to Nov 2024) `/projects/forest-fire-drone`

Winter 2024
- project: Autonomous Hovercraft — ENGR 290 (Jan 2024 to May 2024) `/projects/autonomous-hovercraft`
- project: Black Copy — Robowars 2024 (Jan 2024 to Mar 2024) `/projects/black-copy-robowars-2024`
- extracurricular: Robowars '24 (Mar 2024) no link
- extracurricular: MakeUofT '24 (Feb 2024) no link

Fall 2023
- extracurricular: IEEEXtreme 18.0 (Oct 2023) links to https://ieeextreme.org/

Fall 2022
- education: Bachelor of Engineering, Concordia University (Sep 2022 to May 2026) `/education/concordia-beng`

Not on the timeline: the four volunteer entries (VP Projects Summer 2024, 3D modeling workshop Fall 2024, microcontrollers workshop Winter 2025, Formula WIEEE Fall 2025).

To reproduce as a plain list: take projects + jobs + education + extracurricular (and consider adding volunteer), group by `term`, order groups by (year desc, Fall > Summer > Winter), order within a group by ongoing first then endDate desc, and link extracurricular items to their own detail pages.

### 6.3 Other orderings in use

- Home "Featured Projects" (8 featured, top 6 shown): numic-robotics (in progress), then ekf-sensor-fusion and rna-folding-ml (same start date), lerobot-intro-to-imitation-learning, definitely-overkill-robowars-2025, sumo-robot. Featured but cut by the limit: iot-automation, forest-fire-drone.
- Home "Experience": cuarl-robotics-intern, concordia-ta, microchip-validation-intern (TA sorts above Microchip because of the Fall=1 / Summer=3 ranking in `lib/mdx.ts`).

---

## 7. Assets

Full per-file data is in `v1-assets.json`: `path`, `url`, `bytes`, `type`, `ext`, `width`/`height`, `exifOrientation` (+ `displayWidth`/`displayHeight` when rotated), video/GIF `durationSec`, `bitrateKbps`, `fps`, `codec`, `hasAudio`, `rotation`, `sha1`, `identicalTo`, `referencedBy` (file, match kind, frontmatter roles), `nonBuildRefs`, `recommended`. Top-level keys also include `summary`, `brokenReferences`, `identicalFileGroups`, `profileHoverCycle`, `heroVideo`.

### 7.1 Totals

| | Files | Size |
|---|---|---|
| Everything under `public/` | 229 | 1,175 MB (1.09 GiB) |
| Referenced by live source | 94 | 327 MB |
| Unreferenced | 135 | 848 MB |

| Type | Files | Size | Referenced files | Referenced size |
|---|---|---|---|---|
| image (jpg, png, webp, heic) | 176 | 572 MB | 82 | 270 MB |
| video (mp4, mov) | 22 | 540 MB | 1 | 21 MB |
| gif | 12 | 48 MB | 5 | 26 MB |
| audio (mp3) | 4 | 8.3 MB | 4 | 8.3 MB |
| pdf | 3 | 3.9 MB | 2 | 2.1 MB |
| cad (obj, mtl) | 2 | 3.2 MB | 0 | 0 |
| other (admin html/yml, .gitkeep) | 10 | under 0.1 MB | 0 | 0 |

By folder: `public/images/uploads` 183 files, 476 MB (82 referenced, 233 MB); `public/videos/uploads` 18 files, 500 MB (none referenced); `public` root PNGs 4 files, 150 MB.

Of the 94 referenced files, the ones that are real content (and need porting) are 77 upload images (57 JPEG, 19 PNG, 1 WebP) + 5 GIFs + 2 non-upload images (hero photo, career path diagram) + 2 PDFs + favicon + optionally the hero video. The rest of the referenced set is effect plumbing (2 noise PNGs, 4 sounds).

### 7.2 Largest offenders

| File | Size | Referenced | What it is |
|---|---|---|---|
| `public/videos/uploads/20251017_184059.mp4` | 66.1 MB | no | raw phone clip, 1080p, 30.8 s, 17 Mbps |
| `public/videos/uploads/20250925_192936.mp4` | 66.0 MB | no | raw phone clip, 30.8 s |
| `public/030.png` | 54.9 MB | no | 10296x11268 texture |
| `public/videos/uploads/20241112_193246.mp4` | 46.5 MB | no | raw phone clip |
| `public/videos/uploads/20250316_151914.mp4` | 43.4 MB | no | raw phone clip, 2400x1080 |
| `public/noise_light.png` | 41.4 MB | yes (GrainOverlay, light mode only, which is unreachable because the theme is forced dark) | 10296x11268 grain texture |
| `public/videos/uploads/20240829_153629.mp4` | 41.0 MB | no | raw phone clip |
| `public/005.png` | 33.8 MB | no | 7680x4320 texture |
| `public/videos/uploads/20240416_034507.mp41728672007457.mp4` | 27.9 MB | no | raw phone clip, portrait |
| `public/videos/uploads/20250315_135158.mp4` | 25.0 MB | no | raw phone clip |
| `public/videos/bg_1080p.mp4` | 21.2 MB | yes (fallback branch only) | hero background |
| `public/noise.png` | 20.0 MB | yes (GrainOverlay on every page, plus GlitchEffects and TimelineCard which are dead code) | 7680x4320 grain texture, downloaded by every visitor |
| `public/images/uploads/animation_pipeline_inspection_copy.gif` | 14.4 MB | no | 1400x1000 GIF |
| `public/images/uploads/DSCF3024.JPG` | 13.3 MB | yes | profile cycle frame + VP Projects gallery |
| `public/images/uploads/DSCF3078.JPG` | 12.4 MB | yes | profile cycle frame + VP Projects cover |
| `public/images/uploads/20240317-p1933148.jpg` | 12.3 MB | yes | Black Copy thumbnail |
| `public/images/uploads/DSCF2999.JPG` | 11.1 MB | yes | profile cycle frame |
| `public/images/uploads/animation_ins_vs_kalman_a2qvr9.gif` | 8.9 MB | yes | EKF cover, 3600x1050 GIF, 21.8 s |
| `public/sounds/bg-music.mp3` | 7.9 MB | yes | background music, 3 min 18 s, preloaded on every page |

The four root PNGs (`005.png`, `030.png`, `noise.png`, `noise_light.png`) total 150 MB. Only `noise.png` is fetched in practice.

### 7.3 GIFs

| File | Size | Pixels | Length | Used by |
|---|---|---|---|---|
| `animation_ins_vs_kalman_a2qvr9.gif` | 8.91 MB | 3600x1050 | 21.75 s | ekf-sensor-fusion coverImage |
| `20250827_224916-1.gif` | 6.65 MB | 368x654 | 5.4 s | numic-robotics image (home featured card, timeline) |
| `single-arm-auto-demo-1.gif` | 5.83 MB | 260x462 | 17.8 s | lerobot image |
| `20250806_180732-1.gif` | 4.12 MB | 654x368 | 5.3 s | cuarl-robotics-intern image |
| `animation_pipeline_inspection.gif` | 0.14 MB | 710x947 | single frame | ekf-sensor-fusion image |
| `animation_pipeline_inspection_copy.gif` | 14.37 MB | 1400x1000 | 35.75 s | unreferenced (the animated version of the EKF thumbnail) |
| `20250806_181029-1.gif` | 2.78 MB | 654x368 | 2.7 s | unreferenced (CRAWLR) |
| `pos_tracking_aruco_30hz_with_video_0822_0549_rgb.gif` | 2.60 MB | 400x225 | 4.0 s | unreferenced (CUARL perception) |
| `pos_tracking_depth_30hz_with_video_0822_0553_rgb.gif` | 1.53 MB | 400x225 | 2.3 s | unreferenced |
| `pos_tracking_depth_30hz_with_video_0822_0553_depth.gif` | 0.59 MB | 400x225 | 2.3 s | unreferenced |
| `tors_prvfvb.gif` | 0.04 MB | 232x485 | single frame | unreferenced (linear systems) |
| `torscfg_s6ktxj.gif` | 0.02 MB | 358x316 | single frame | unreferenced |

All in `public/images/uploads/`. `public/gifs/` holds only a `.gitkeep`. Three of the four animated GIFs in use are home-page thumbnails, so about 17 MB of GIF loads on the home page alone.

### 7.4 Videos

- `public/videos/bg_1080p.mp4`: hero (section 5.2).
- `public/videos/hero_bg_1_1080p.mp4`: unreferenced older hero cut.
- `public/videos/uploads/*.mp4` (18 files, 500 MB): raw phone footage dated 2024-04 to 2025-10, mostly 1920x1080 at 14 to 20 Mbps with rotation metadata, two HEVC files (`20241216_052709.mp4`, `VID_397570823_173928_182.mp4`). None are referenced by any page. They are the natural source pool for the planned robot videos page; each needs to be watched and labelled before use. Per-file duration, resolution, bitrate, codec, and rotation are in the JSON.
- `public/images/uploads/whatsapp-video-2025-11-10-at-17-13-59_ea31ae98-trim.mp4` (7.2 MB, 1904x922, 15.9 s) and `public/images/uploads/img_5011.mov` (1.2 MB, 480x852, 3.2 s): unreferenced.

### 7.5 Duplicates and name problems

Byte-identical pairs (sha1):

- `images/hero/031058170035.jpg` = `images/uploads/031058170035.jpg`
- `images/uploads/IMG_7778.JPG` = `images/uploads/img_7778_jbumzr.jpg` (both referenced: profile cycle and TA thumbnail)
- `images/uploads/IMG_7789.JPG` = `images/uploads/img_7789_pplt7x.jpg`
- `images/uploads/IMG_7782.JPG` = `images/uploads/img_7782_ptlnww.jpg`
- `images/uploads/screenshot-2025-10-22-032938.png` = `images/uploads/screenshot_2025-10-22_032938_zak7ne.png` (both referenced: sumo-robot body image and Definitely Overkill thumbnail)
- `images/uploads/trajectory_3d_combined.png` = `images/uploads/trajectory_3d_combined_he9nqs.png`
- `images/uploads/20250812_193358.jpg` = `images/uploads/20250812_193358-1.jpg`
- `images/uploads/img_9743.HEIC` = `images/uploads/img_9743-1.HEIC`

Names: mixed case extensions (`.JPG`, `.jpg`, `.HEIC`), spaces are absent but there are double underscores and a leading dash segment (`batch_size_sweep_-fp16-_analysis.png`), a doubled extension (`20240416_034507.mp41728672007457.mp4`), meaningless names (`imrasage.png`, `imraage.png`, `new.png`, `kdsjfsdl.jpg`, `dapimage.png`, `image-8.png`). Two HEIC files will not display in most browsers. Rename to lowercase descriptive slugs during the port and keep a mapping.

Orientation: 50 JPEGs carry a non-default EXIF orientation (mostly phone photos stored 4000x2252 landscape with "rotate 90"). Any conversion must apply EXIF rotation before resizing (`sharp().rotate()`, ImageMagick `-auto-orient`, ffmpeg does it by default for stills only in recent builds, so verify). The JSON lists `exifOrientation` and the display dimensions.

### 7.6 Broken references

- `/images/uploads/IMG_7786.JPG` in `components/sections/AboutPreview.tsx` (profile cycle frame 2): file missing.
- `/docs/reference-letter-ta.pdf` in `app/resume/ResumePage.tsx`: file and folder missing.
- No case-mismatch references were found (all other content paths match the on-disk case exactly, which matters on Vercel/Linux).

### 7.7 Recommended targets

| Asset class | Count | Now | Target |
|---|---|---|---|
| Photos used as thumbnail/cover/gallery (JPEG, WebP) | 58 | 1 to 13 MB each, up to 8044 px wide | Auto-orient, max 1600 px long edge, WebP q80 (about 150 to 300 KB), `loading="lazy"`, explicit width/height |
| Card thumbnails (`image`) | 28 | same originals, shown at 64 to 400 px | Additional 640 px wide WebP (about 40 to 80 KB) |
| Diagrams, plots, screenshots (PNG) | 19 | 0.1 to 1.9 MB, up to 7031 px wide | WebP lossless or q90 at max 1600 px wide (2000 px for the two RNA architecture diagrams so labels stay legible) |
| Profile cycle frames | 11 | 65 MB total | 480x480 square crop WebP (plus 960 for 2x), about 30 to 60 KB each |
| Concordia logo `concordia.png` | 1 | 225x225, 4 KB | keep, or swap for an SVG |
| Career path diagram `images/about/career_path.png` | 1 | 1905x298, 115 KB | keep as WebP/PNG if the diagram is kept at all; it contains baked-in text |
| Animated GIFs in use | 4 | 4 to 9 MB each | Muted looping MP4 (H.264, CRF 28, max 640 px wide, `autoplay muted loop playsinline`) + WebP poster; expect 0.2 to 0.8 MB each. The EKF cover (3600x1050) should be scaled to 1600 px wide |
| Hero video | 1 | 21 MB, 1080p60 with audio (or YouTube embed) | If kept: H.264 720p, CRF 26 to 28, 30 fps, no audio, `+faststart`, about 2 to 4 MB, with a poster frame; never block first paint on it |
| Raw clips for the robot videos page | up to 18 | 4 to 66 MB each | H.264 720p CRF 26, 30 fps, AAC 96 kbps or muted, apply rotation, `+faststart`, poster frame, `preload="none"`; or host on YouTube and embed with a click-to-load poster |
| PDFs | 2 (+1 orphan, +1 missing) | 0.24 and 1.8 MB | copy as-is |
| Favicon | 1 | 500x500 PNG, 280 KB | 32 px PNG/ICO, 180 px apple-touch, 512 px; a few KB each |
| Noise textures, `005.png`, `030.png` | 4 | 150 MB | drop |
| Sounds | 4 | 8.3 MB | drop |
| CAD, HEIC, unreferenced uploads | about 100 | about 330 MB images | leave in the v1 archive; do not copy into v2 |

Rough budget after conversion: all referenced content images under about 20 MB total across the whole site, with any single page under about 1.5 MB excluding video.

---

## 8. Performance and animation liabilities (do not port)

| Item | Where | Why it hurts |
|---|---|---|
| Preloader | `components/ui/Preloader.tsx`, mounted in both `app/layout.tsx` and `app/page.tsx` | Fake progress counter (40 ms interval) that holds the home page until the hero video reports ready, with a 5 s fallback; hero waits up to 10 s for `preloader-done`. Shows a "Desktop Recommended" gate under 1024 px |
| Film grain overlay | `components/ui/GrainOverlay.tsx`, every page | Full-viewport fixed layer at z-index 99999 using `/noise.png` (20 MB, 7680x4320) with a continuously animated background position; `/noise_light.png` is 41 MB |
| Hero | `components/sections/Hero.tsx` | 350vh pinned section, GSAP ScrollTrigger scrub timeline, per-letter framer-motion entrance, YouTube IFrame API player forced to 1080p as a background, navbar fade tied to scroll, audio cross-fade logic |
| 3D timeline | `components/ui/Timeline3D.tsx` (45 KB) | three.js WebGL renderer with a 6000-star twinkling starfield (18000 in light mode), camera fly-through, per-frame DOM transforms and blur filters on every card, 400 px of scroll per card plus a 150vh hold |
| Sounds | `components/providers/SoundProvider.tsx`, `SoundToggle.tsx` | Four `Audio` elements preloaded on every page including 7.9 MB `bg-music.mp3`; hover and click sounds wired into navbar and footer |
| GlowWrapper | `components/ui/GlowWrapper.tsx` (16 KB), imported by 18 files | Mouse-tracking glow with GSAP on every button, card, and the profile photo |
| Glitch effects | `components/ui/GlitchEffects.tsx`, keyframes `glitchRed`, `glitchCyan`, `distortShake`, `glowPulse` in `app/globals.css` | Chromatic-aberration hover text; component is not imported anywhere but the CSS ships |
| Blob animation | `blobAnim` keyframes, used on the profile photo and its rings | Constant border-radius animation on three layers |
| Horizontal gallery | `components/ui/HorizontalGallery.tsx` | GSAP pinned section that converts vertical scroll to horizontal movement; replace with a plain grid or CSS scroll-snap row |
| Sticky stacked sections | `AboutPreview` (`sticky top-0 ... mb-[60vh]`), sticky blurred section headers | Scroll-jacking feel, `backdrop-blur` layers |
| framer-motion | 32 files | Entrance animations on nearly every element (`initial`/`whileInView`), `layoutId` nav indicator, `AnimatePresence` |
| GSAP | 11 files | ScrollTrigger registered in section components that no longer use it |
| Fonts | `lib/fonts.ts` | `next/font/google` loads Inter (6 weights), Poppins (5 weights) twice under different variables, Barlow Condensed twice (12 and 6 faces, unused by the active set but still instantiated), JetBrains Mono. The hero also names `font-['Poppins']` directly. Target for v2: one or two families, 2 to 3 weights, self-hosted woff2 |
| Client-only rendering | every list and detail page is `'use client'` | Whole pages hydrate just to run entrance animations; markdown is rendered in the browser with `react-markdown` |
| next/image on huge originals | all cards and covers | On-demand optimisation of 4 to 13 MB JPEGs and multi-MB GIFs (GIFs pass through unoptimised) |
| Server pieces | `/api/auth`, `/api/callback`, `/admin` (Sveltia CMS from unpkg) | Not needed for a static site; the OAuth routes need server runtime and secrets (`GITHUB_CLIENT_ID`, `GITHUB_CLIENT_SECRET`) |
| Third-party embeds | Google Docs viewer iframe on `/resume`, YouTube IFrame API on `/` | External dependencies on first view; replace with a direct PDF link (or `<object>`), and a poster image |
| Unused dependencies | `cloudinary`, `next-mdx-remote`, `@next/mdx`, `shiki`, `rehype-pretty-code`, `js-yaml`, `three` (after timeline removal) | Listed in `package.json`, not needed for the content |
| Forced dark theme | `app/layout.tsx` (`forcedTheme="dark"`, inline script adding `dark`) | Light palette exists in CSS (`:root`) but is unreachable; v2 needs a working light/dark pair |

Design tokens worth knowing (not necessarily keeping): background `#0a0a0a`, secondary `#242424`, foreground `#fafafa`, secondary text `#a3a3a3`, border `#1f1f1f`, muted `#737373`, accent burgundy `#800020` (light `#a3002a`, dark `#5c0017`). Type colours on the timeline: blue (projects), emerald (jobs), violet (education), amber (extracurricular). The accent is used on nearly every interactive element, heading dot, chip hover, and glow.

AI-look signatures present in v1 copy and UI, for the reviewer: 109 em dashes across 26 of the 31 content files, 25 arrow characters, emoji status bullets in the MIMIC entry, a trophy emoji before awards, accent dot after every heading, pill chips everywhere, glass cards, an underline indicator under the active nav item, "By The Numbers" tables, bold-label bullet lists, and closing aphorisms ("Sometimes you just build a crane.").

---

## 9. Stale or inconsistent content (not fixed)

Status and dates

1. Hero label says "Undergraduate Portfolio"; education ends 2026-05-01 and `Docs/USER_INFO.md` says "Graduation: May 2026". As of December 2026 this is out of date, as are "Computer Engineering Student" in `siteConfig.title` / `description`, the About metadata description, and "4th year" wording in defaults.
2. `numic-robotics` (MIMIC): `status: in-progress`, empty `endDate` (renders "Present"), body section "Current Status" lists restoration, teleoperation, data collection, and training as in progress or pending. The capstone year has ended. No mention of a startup.
3. `numic-robotics` term is "Fall 2025 - Winter 2025"; the second half should presumably be Winter 2026. The non-standard string also creates a separate term group on `/projects` and the timeline.
4. `numic-robotics` slug is a misspelling of "mimic".
5. `concordia-ta`: empty `endDate` renders "May 2024 — Present"; term "Summer 2024". Needs a real end date if the role has ended.
6. `cuarl-robotics-intern` description is present tense ("Working on CRAWLR...") although it ended 2025-12-01.
7. `6-axis-robotic-arm` body is present tense ("Leading a multidisciplinary team of 6...") with `status: completed`; legacy `date: 2024-06-01` disagrees with `startDate: 2024-07-25`.
8. `iot-automation` body ends with "Status: Active Development" while frontmatter says `completed` and endDate 2025-01-31.
9. `ekf-sensor-fusion` legacy `date: 2024-09-01` disagrees with startDate 2025-10-01 (harmless today, since startDate wins).
10. IEEEXtreme: titled "IEEEXtreme 18.0" with dates 2023-10-19/20 and term Fall 2023. IEEEXtreme 18.0 was held in October 2024; October 2023 was 17.0. Either the edition number or the year is wrong. The education body repeats "IEEExtreme 18.0" (and spells it differently).
11. Hovercraft result conflicts: project page and description say "4th place", education body says "3rd Place - Autonomous Hovercraft Class Competition", USER_INFO says "4th Place (3rd in hearts)".
12. Robowars '25 is in term "Summer 2025" (17 May) while both of its robots' project entries are in "Winter 2025" with the same end date. Robowars '24 is dated 2024-03-17 while the Black Copy project ends 2024-03-23.
13. Workshop volunteer entries have an endDate one day after the start (two-day range for a 3-hour workshop).
14. Date shift bug: dates are parsed as UTC midnight and formatted in the visitor's local timezone, so in Montreal every first-of-month date displays as the previous month (for example CUARL "2025-05-01 to 2025-12-01" shows "Apr 2025 — Nov 2025", education shows "Aug 2022 — Apr 2026"). Format from the date string in v2.

Course and naming mismatches

15. `ekf-sensor-fusion` body says the course is "Autonomy for Mobile Robots (ELEC 484)" but the report file is `473_report_achal_patel_40227663.pdf`; the education body also lists ELEC 484. Confirm the course code. The filename also contains what looks like a student ID number.
16. `linear-systems-controller` GitHub URL is `.../ELEC-4E1-Linear-Systems` while the course is written as ELEC 481. Verify the repo name resolves.
17. `rna-folding-ml`: title says "2D RNA Folding" but the body says "predict how RNA sequences fold in 3D space"; `public/pdf/ml_report_rev2.pdf` exists but is not linked (no `report:` field).
18. Slugs that no longer match titles: `forest-fire-drone` (title "The Autonomous Drone Project"), `sumo-robot` (title "Black Copy: Back with Vengeance — Robowars '25"), `numic-robotics`.
19. Microchip title differs between the site ("Validation Engineering & Semiconductor Design Intern") and USER_INFO ("Validation Engineering Intern").
20. MakeUofT '25 mentions "YOLO v12 World"; YOLO-World is its own model family, so the name is probably loose.
21. Teammate names in CEC/QEC/Englympic tables ("Mathias Deroshes", "Alex Fontaine", "Ben Benjamin") should be spell-checked with the owner.

Links

22. Resume page second LOR button points to `/docs/reference-letter-ta.pdf`, which does not exist (404). Its labels disagree with each other and with the variable name: desktop "LOR — Capstone Supervisor (McGill MRL)", mobile "TA Coordinator LOR", variable `taReferenceUrl`.
23. Resume "View LaTeX Source" links to `resume_2025.tex`; the download relies on a GitHub release asset named `resume.pdf` in `ac-pate/LaTeX-Resume`. Both should be verified live. `Docs/LATEX_RESUME_SETUP.md` is referenced in comments and in `Docs/README.md` but is not in the repo (same for `PORTFOLIO_CUSTOMIZATION_GUIDE.md`, `DECAP_CMS_GUIDE.md`, `CONTENT_GUIDE.md`).
24. `forest-fire-drone` `github` is just the profile URL `https://github.com/ac-pate`.
25. `iot-automation` puts a Notion URL in the `github` field, so the button reads "View Source" with a GitHub icon but opens Notion.
26. `lerobot-intro-to-imitation-learning` has no links at all.
27. Timeline cards for extracurricular entries use the frontmatter `link`, so 6 of 8 go to `#` and 2 leave the site; none open the entry's own page.
28. Profile hover cycle frame `/images/uploads/IMG_7786.JPG` does not exist.
29. Photography is in the main nav but the page is a "Gallery coming soon." placeholder.
30. `/volunteer` and `/education` are not reachable from the nav; `/volunteer/[slug]` pages say "Back to Volunteer Work" even though users arrive from `/extracurricular`.

Typos and wording (verbatim, with location)

31. `rna-folding-ml` title: "Competetion".
32. `6-axis-robotic-arm` description: "A, 3D-printed, 6-DOF robotic arm with custom cycloidal actuator and build on ROS2 framework to use tool such as Gazebo and Moveit2 along with our custom hardware, URDFs, Controllers interfaces for our custom robot."
33. `canadian-engineering-competition-cec` description: "beign"; "the Organizer's best time beign >1 min".
34. `cuarl-robotics-intern` body: "on fist a simulated robotic arm", "Transferd", "swithing to ZED2/ZED SDK an onboard Jetson AGX Xavier", "message send wirelessly".
35. `content/about/index.mdx`: "Teleopeation", "a out of box solution", "co leading", "low level", "perception based".
36. `ble-rfid-scanner...` body: "competetions", "database storage ." (space before period), "embedded product with an android app".
37. `definitely-overkill-robowars-2025` body: "And how its so Overkill."
38. `robowars-2025` body: "And most importantly realise my own limitations in handling multiple complex projects in parallel." (fragment)
39. `sumo-robot` body: "3s - 12v Lipos" vs "6s - 24v LiPo" (inconsistent casing).
40. Resume page: "Letter of Reccomendations".
41. Home quote in MDX differs from the default in code ("building robots for the real world" vs "building robotic solutions that actually perceive and act in the real world"); only the MDX one is shown.
42. Inconsistent capitalisation of the same things across entries: "Moveit2" / "MoveIt2", "Node-Red" / "Node-RED" / "Node RED", "IEEEXtreme" / "IEEExtreme", "CORAL TPU" / "Coral TPU", "Mimic" / "MIMIC", "Robowars 2025" / "Robowars '25".

Structure and rendering

43. Extracurricular detail page prints the `description` twice (once under the title, once as a larger paragraph).
44. The "Workshop Details" blocks in the two workshop volunteer entries are pipe rows with no header separator row (`| **Duration** | 3 hours |` ...), so GFM does not treat them as tables and they render as literal pipe text. The WIEEE entry uses an empty `| | |` header to get a table. Only `ProjectDetail` defines table styling; the other detail pages render tables unstyled.
45. `sumo-robot` has no `coverImage`; its inline body image has empty alt text and is the same file as Definitely Overkill's thumbnail (a screenshot of the other robot's project, likely misplaced).
46. `ieeextreme` has no image at all.
47. `iot-automation` has no `projectType`. `numic-robotics` uses `projectType: Research`, which is not an allowed value in the CMS config or the TypeScript type.
48. `black-copy-robowars-2024` and `definitely-overkill-robowars-2025` have no legacy `date`; fine, but frontmatter key sets differ file to file (see key lists in section 2).
49. Education honors show only 4 items in frontmatter while the body lists 6; "IEEExtreme 18.0" is listed under "Competitions & Awards" though it was participation only.
50. About page interest icons (Rocket, Camera, Film, Mountain, TrendingUp) are not in the icon map, so all five render as the same CPU icon.
51. `featured: true` on 8 projects but only 6 can show; `iot-automation` and `forest-fire-drone` never appear on the home page.
52. Three different term sort orders exist (section 2.8), so `/experience` order on home differs from calendar order.
53. Footer says "Built with Next.js" (will be untrue after the rebuild).
54. Strengths line "Comfortable across the full stack — Hardware, Firmware to ML inference." differs from USER_INFO ("firmware to ML inference").
55. The CMS config (`public/admin/config.yml`) has no `report` field for projects and points per-collection media folders at empty directories; all real uploads are in `public/images/uploads`.

---

## 10. Leftover and non-build files in the v1 repo

Not part of the site; listed so nobody ports them by accident.

- `temp_about.tsx`, `temp_about_old.tsx`, `temp_hero_old.tsx` (root): old component copies. `temp_about_old.tsx` has an older flicker list that also names `IMG_7782.JPG`, `IMG_7789.JPG`, and `20240317-p1933148.jpg`.
- `font-preview.html`, `task.md` (a note about reverse-engineering studiolumio.com effects), `BUG_ANALYSIS.md`, `debug.log`, `README.md`.
- `Docs/IMPLEMENTATION_PROMPT.md`, `Docs/README.md`, `Docs/USER_INFO.md`.
- `.env.local` (one variable, `NEXT_PUBLIC_VIDEO_URL`, unused).
- Dead components: `components/sections/About.tsx`, `components/sections/Projects.tsx`, `components/ui/Timeline.tsx`, `TimelineCard.tsx`, `TermIndicator.tsx`, `ThemeToggle.tsx`, `GlitchEffects.tsx`; `ExtracurricularPreview` is imported but commented out.
- `public/projects/`, `public/gifs/`, `public/images/{education,jobs,projects}/` contain only `.gitkeep`; `public/images/{extracurricular,volunteer}/` are empty.

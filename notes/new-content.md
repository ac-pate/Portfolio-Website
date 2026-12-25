# New content for portfolio-v2 (capstone onward)

Drafted 2026-12-25 from files on this machine. Nothing here was checked against a live website. Public URLs are derived from git remotes. Image paths in frontmatter are source paths, not site paths. Media details (size, resolution, duration) are in `new-media.json` next to this file.

Contents

1. MIMIC capstone (project, replaces `numic-robotics.mdx`)
2. Dream Arena (project)
3. CADENCE corner selection, COMP 598 Assignment 2 (project)
4. FleetDeck, COMP 598 final project (project)
5. CRAWLR at CUARL (job entry, replaces `cuarl-robotics-intern.mdx`)
6. Other candidates since the capstone (short list)
7. "Hands on" page: clips of robots being operated
8. Old site `public/videos/uploads`: what each of the 18 clips shows
9. Home page "Updates" lines
10. Newest résumé
11. Needs Achal's OK
12. Open questions
13. Corrections to old site

---

## 1. MIMIC capstone

```yaml
---
title: "MIMIC: a low-cost bimanual mobile manipulator"
description: "Six-person capstone. We built a two-armed mobile robot, collected our own demonstrations, and trained ACT, SmolVLA and X-VLA policies that run on the robot. We also revived a Kinova MOVO and built teleoperation arms for it."
startDate: 2025-09-01
endDate: 2026-04-17
tags: [Robotics, Imitation Learning, VLA Models, Bimanual Manipulation, LeRobot, Teleoperation, Mobile Robotics, ROS2]
projectType: [Academic, Research]
image: "D:\\Desktop\\Startup\\Capstone\\Website\\assets\\video-mimic-working-poster.jpg"
coverImage: "D:\\Desktop\\Startup\\Capstone\\Website\\assets\\hero-mimic-movo-axe.jpg"
github: "https://github.com/The-Mimic-Robotics"
demo: "https://the-mimic-robotics.github.io/"
featured: true
status: completed
term: "Fall 2025 to Winter 2026"
date: 2025-09-01
---
```

MIMIC was my capstone project at Concordia (ENGR 490), done by a team of six from September 2025 to April 2026. We were supervised by Dr. Krzysztof Skonieczny at Concordia, and by Dr. David Meger and Dr. Chris Yee Wong at McGill. The goal was to train modern imitation learning policies on a robot we built ourselves, and to bring a Kinova MOVO at McGill's Mobile Robotics Lab back into working order.

### The robot

MIMIC has two SO-101 follower arms and two leader arms mounted on a mecanum base, with an onboard PC (RTX 5070 Ti) and four cameras. One policy drives both arms and the base through a 15-dimensional action. The hardware came to CAD $5,397.67 in total. The onboard PC was $2,735.40 of that, so the robot without its computer cost about $2,500.

### Data and training

We recorded 720 teleoperated episodes of one task at 15 Hz: pick up a tic-tac-toe piece with one arm, hand it to the other arm, and place it on the square named in the instruction. That is 80 episodes for each of the nine squares. We trained ACT (about 50M parameters), SmolVLA (about 1.28B) and X-VLA (about 0.9B) on Concordia's SPEED cluster and on our own machines. On an A100 we could train X-VLA at batch size 40. A 24 GB card allowed 9 and a 12 GB card allowed 4.

### Result

We tested in a room the policies had never seen. ACT failed there and SmolVLA struggled. X-VLA was logged for 15 trials on 3 of the 9 squares. It picked the piece in 11 of 15, completed the handover in 10 of those 11, and placed correctly in 5 of the 10 that reached placing. That is 5 of 15 for the full task. Most placing failures were the right motion on the wrong square, so the weak point was following the instruction and not the manipulation. A speech interface and a vision-language model sit on top so that a person can play a game against the robot by talking to it.

### MOVO and Axe4

The MOVO runs on three computers (a Jetson AGX Orin and two NUCs, one on ROS 1 and one on ROS 2). We wrote a single start script, a homing routine, and Cartesian control through MoveIt Servo. We also designed Axe4, a teleoperation arm that reads its own pose from forward kinematics and an IMU, at a parts cost of $123.00 per arm. We teleoperated the MOVO with it at the public demo on 31 March 2026. We did not get to training policies on the MOVO, which was one of our objectives.

### What I did

I co-led the team. My part was the base electronics and its ESP32 controller, power and onboard compute, and the training side: a training manager that queues runs across our machines and the cluster, the dataset merging that keeps each episode's instruction intact, and the evaluation runs. On the MOVO I wrote the Jacobian-based mapping that turns Cartesian teleoperation commands into joint velocities while holding selected joints still.

### After the capstone

The project continued as MISC Robotics, an early-stage startup I co-founded with two teammates. Its first product direction is the teleoperation arm. I also reused the capstone data and the X-VLA policy in Dream Arena.

Body word count: about 470.

### Sources

| Fact | Source |
|---|---|
| ENGR 490, six authors, three supervisors and labs, April 2026, public URL from remote | `D:\Desktop\Startup\Capstone\Website\index.html`; `git remote` of `D:\Desktop\Startup\Capstone\Website` |
| Final report dated 17 Apr 2026 (endDate) | `D:\Desktop\Startup\Capstone\Reports\Capstone_Final_Report.pdf`; `D:\Desktop\Startup\Capstone\Website notes\RESULTS.md` |
| Robot description, 15-D action, 4 cameras, RTX 5070 Ti | `D:\Desktop\Startup\Capstone\Website notes\CONTENT.md` |
| CAD $5,397.67 total, $2,735.40 onboard PC, about $2,500 core | `Website notes\RESULTS.md` |
| 720 episodes, 80 per square, 15 Hz | `Website notes\RESULTS.md`, `CONTENT.md` |
| Model sizes; batch 40, 9, 4 | `Website notes\RESULTS.md` |
| ACT failed, SmolVLA struggled, X-VLA 11/15, 10/11, 5/10, 5/15, 3 of 9 squares, wrong-square failures | `Website notes\RESULTS.md` |
| MOVO three computers, start script, homing, MoveIt Servo; objective on MOVO policies not achieved | `Website notes\CONTENT.md`, `RESULTS.md` |
| Axe4 $123.00 per arm; teleoperated MOVO at the demo on 31 Mar 2026 | `Website notes\RESULTS.md`, `MEDIA.md` |
| My role (co-led; control stack, electronics, dataset management, training and evaluation pipelines; Jacobian mapping) | `D:\Desktop\Masters\Admissions\Grad-Applications\SOP\sections\capstone.tex` (his own wording); `D:\Obsidian\Achal\Efforts\Career\Masters\Applications\info dump\final_AGENT_Achal_summary_for_SOP.md` |
| Training manager, prompt-preserving merge, ESP32 base controller | `final_AGENT_Achal_summary_for_SOP.md` |
| Startup grew from the capstone, co-founded with two teammates, first product direction is the teleoperation interface | `D:\Obsidian\Achal\Efforts\Startup\Knowledge Base\` (01 to 09); `SOP\sections\industry.tex` |

### Media shortlist

1. `D:\Desktop\Startup\Capstone\Website\assets\hero-mimic-movo-axe.jpg`, 1600x900. All three systems in one photo. Cover image. Operator seen from behind, bystanders at the left edge.
2. `...\assets\video-mimic-working.mp4`, 720x1280, 19.9 s, 4.9 MB. The headline task on the real robot. Visitors' faces visible.
3. `...\assets\video-axe-teleop.mp4`, 1280x720, 24.2 s, 7.4 MB. MOVO teleoperated with Axe4 at the demo. Faces visible.
4. `...\assets\video-xvla-lowlight.mp4`, 480x854, 30.9 s, 4.3 MB. X-VLA working with the lights off.
5. `...\assets\mimic-platform-labeled.png`, 864x859. Labeled CAD render.
6. `...\assets\pick-handover-place.jpg`, 1400x1120. The task as the cameras see it.
7. `...\assets\chart-phase-success.svg`. Per-stage success chart.
8. `...\assets\team.jpg`, 1600x1200. Team photo, six faces.

More: `...\assets\gallery\01..22-*.jpg`, captioned with face notes in `D:\Desktop\Startup\Capstone\Website notes\MEDIA2.md`.

---

## 2. Dream Arena

```yaml
---
title: "Dream Arena: testing a robot policy inside a world model"
description: "A small action-conditioned video world model trained from scratch on my capstone data, used to run and score the capstone's X-VLA policy without the robot."
startDate: 2026-09-01   # course term start. Exact project start not found in the files read.
endDate: 2026-12-21
tags: [World Models, Diffusion Transformer, Flow Matching, Robot Learning, VLA Models, PyTorch, Evaluation]
projectType: [Academic, Research]
image: "D:\\Desktop\\Masters\\McGill\\COMP765\\Dream Arena\\docs\\assets\\video\\hero-dream-912.mp4"
coverImage: "D:\\Desktop\\Masters\\McGill\\COMP765\\Dream Arena\\docs\\assets\\img\\og-dream-step.png"
github: ""          # site repo is https://github.com/ac-pate/Dream-Arena ; model code is not public yet
demo: "https://ac-pate.github.io/Dream-Arena/"
featured: true
status: completed
term: "Fall 2026"
date: 2026-12-21
---
```

Dream Arena was my final project for COMP 765 (World Models for Robotic Decision Making and Control) at McGill in fall 2026. I worked alone. The question was whether a small world model, trained from scratch on one GPU, is good enough to evaluate a robot policy when the robot is not available.

That was my actual situation. The capstone robot's onboard computer burned out its CPU within a day of starting the project, so I could not run anything live. What I had was the capstone's recordings and its trained X-VLA policy.

### Data

I rebuilt the dataset from the capstone recordings: 1,276 episodes, 10.5 hours, 569,577 steps at 15 Hz. Of these, 1,242 are teleoperated demonstrations and 34 are recordings of X-VLA running on the real robot. I held out all 34 policy recordings for testing, used 93 episodes for validation and 1,149 for training. Two problems had to be fixed first. Red and blue were swapped in the overhead videos of the teleoperated data, and some episodes had more frames than actions.

### Model

The model takes the last four steps from three cameras, plus the robot's actions, and generates the next frames. Images go through NVIDIA's frozen Cosmos tokenizer. A diffusion transformer with 16 layers and about 174M parameters is trained with flow matching and samples in 8 steps. During training I add noise to the context frames, so that the model learns to work from its own imperfect outputs. It trained for 150,000 steps on a single A100 in about two days. The approach follows Ctrl-World with about 75 times fewer episodes and a model about 9 times smaller.

### Results

When I replay recorded actions from the held-out episodes, the model's predicted joint state stays within 0.026 of the real one after 20 seconds, against 0.75 for a baseline that holds the first frame.

Then I put the unmodified X-VLA policy in the loop: it sees generated frames, outputs actions, and the model generates what happens next. Over 30 dreamed trials of 60 seconds each, the policy picked the piece in 13, handed it over in 8 of those 13, and placed it correctly in 4 of those 8. That is 4 of 30 for the full task. The same policy completed 5 of 15 on the real robot. So the dream is pessimistic, but it fails at the same stages the real robot does.

Context noise mattered most. With it set to zero at test time, all 9 dreams collapsed within 4 to 11 seconds.

### Limits

The dream changes what the policy does. Replacing only the left wrist camera with its generated version raised X-VLA's action error from 3.57 to 4.73. Part of that is the tokenizer alone: encoding and decoding real frames raised the error from 1.77 to 3.43. A 60 second dream takes about four minutes to generate. Success was judged by watching the videos, and 30 trials is a small sample.

The report has an AI-use statement. I used AI tools for figures, experiment setup and a good part of the training and evaluation code. The architecture, the data pipeline and the experimental design are mine.

Body word count: about 480.

### Sources

| Fact | Source |
|---|---|
| Title, course, solo, fall 2026, motivation (burned CPU), Ctrl-World comparison (75x, 9x) | `D:\Desktop\Masters\McGill\COMP765\Dream Arena\dream-arena-report\main.pdf` (8 pp., 21 Dec 2026); text extract at `D:\ClaudeTemp\claude\s\959315674182\scratchpad\content\dream_main.txt` |
| 1,276 episodes, 10.5 h, 569,577 steps, 1,242 + 34, split 1,149 / 93 / 34, two data fixes | same report; `D:\Obsidian\Achal\Efforts\Projects\MRL\Mimic Dream Arena.md` |
| Cosmos tokenizer, 16 layers, about 174M parameters, 4 past steps, 3 views, flow matching, 8 steps, 150,000 steps on one A100 in about 2 days | report; `...\Dream Arena\notes\our_model_facts.md` |
| Replay error 0.026 vs 0.75 after 20 s | report |
| 30 trials: 13/30, 8/13, 4/8, 4 of 30; 5 of 15 real | report; site text in `...\Dream Arena\docs\index.html` |
| Context noise 0: all 9 collapsed in 4 to 11 s | report |
| Action error 3.57 to 4.73; tokenizer 1.77 to 3.43; four minutes per 60 s dream | report |
| AI-use statement | report, "Use of AI tools" section |
| Public URL, commit dates 18 to 21 Dec 2026 | `git remote`, `git log` of `...\Dream Arena` |

### Media shortlist

1. `...\Dream Arena\docs\assets\video\real-vs-dream-1263.mp4`, 648x296, 43.9 s, 2.6 MB. Real against dream, the clearest single clip.
2. `...\docs\assets\video\hero-dream-912.mp4`, 804x176, 20.3 s, 0.8 MB. Site hero, good card video.
3. `...\videos\showcase\01_closed_loop_SUCCESS_full_task_BL_eid912.mp4`, 816x400, 60 s. A full dreamed success.
4. `...\docs\assets\video\fail-no-context-noise-1247.mp4`, 804x356, 10.0 s, 0.8 MB. The collapse without context noise.
5. `...\docs\assets\img\arch.png`, 2800x1616, 1.05 MB. Architecture figure (dark background).
6. `...\docs\assets\img\stages_viewswap.png`, 1380x1288. Real against dream stage success.
7. `...\docs\assets\img\replay.png`, 2800x766. Replay test curves.
8. `...\docs\assets\img\mimic_robot.webp`, 1744x1100. Photo of the robot beside its CAD.

All figures are drawn on a dark background. They will need a light variant or a dark panel in light mode.

---

## 3. CADENCE corner selection (COMP 598 Assignment 2)

```yaml
---
title: "Corner selection for connected multi-robot coverage"
description: "A deterministic rule for choosing where the next robot goes in CADENCE-style connected coverage. It needed 63% fewer deployments than random placement over 300 paired runs."
startDate: 2026-11-05
endDate: 2026-12-18
tags: [Multi-Robot Systems, Coverage, Path Planning, Heuristics, Python, Simulation]
projectType: [Academic]
image: "D:\\Desktop\\Classes\\Fall_2026\\COMP 598\\Assignment_2\\docs\\assets\\gifs\\single_ray_frontier.gif"
coverImage: "D:\\Desktop\\Classes\\Fall_2026\\COMP 598\\Assignment_2\\report\\figures\\v2_how_it_works.png"
github: "https://github.com/ac-pate/CADENCE-corner-selection"
demo: "https://ac-pate.github.io/CADENCE-corner-selection/"
featured: false
status: completed
term: "Fall 2026"
date: 2026-12-18
---
```

This was the second assignment in COMP 598 at McGill in fall 2026. It builds on CADENCE, a method from Meriaux et al. for covering an unknown building with a team of robots that must stay in radio contact. Robots are deployed one at a time. Each new robot goes to a corner that some already placed robot can see, so the team stays connected. The open question is which corner to pick. The original method picks at random among the candidates.

### The rule

I wrote a rule called `ray_frontier`. For each candidate corner it casts rays into the part of the map nobody has seen yet. Each unknown cell along a ray adds to the score, and a cell's weight is multiplied by 0.3 for every seen wall the ray has already crossed, so cells behind walls count for little. The rule then adds the number of frontier cells the corner can see directly. The corner with the highest score gets the next robot. There is no randomness in it.

### Result

I compared rules over 300 paired runs: 30 maps with 10 starting seeds each. `ray_frontier` used 15.2 deployments on average to cover a map. Random placement used 41.0. That is 63% fewer, and it was fewer in every one of the 300 runs. On 29 of the 30 maps, its worst start still beat random's best start.

The rule wastes less. Random placement made 21.4 deployments per run that revealed nothing new, which is 52% of its deployments. `ray_frontier` made 1.1, or 7%. It reached 90% coverage after 8.8 deployments against 21.3.

I also implemented the paper's own "most edge" heuristic as well as I could from the description. It averaged 24.4 deployments.

### Limits

One variant I tried, `expected_view`, scored better at 13.2 deployments. I excluded it because it gains from a quirk in how the simulator reveals cells, not from a better decision. A simpler rule of mine, `gray_los_wide`, averaged 17.5 and still beat `ray_frontier` in 73 of the 300 runs. `ray_frontier` is also slower, at 0.23 seconds per decision against 0.06. The simulator teleports robots to their corners, so travel cost is not counted. I tuned the constants on 10 of the 30 maps.

The assignment also had a counting part. With n waypoints and two robots there are (n+1)! ways to split and order the route, and I formulated the min-max version of the two-robot problem.

Body word count: about 400.

### Sources

| Fact | Source |
|---|---|
| Course, title, CADENCE background, random baseline | `D:\Desktop\Classes\Fall_2026\COMP 598\Assignment_2\report\main.pdf`; extract `...\scratchpad\content\a2.txt` |
| Scoring rule with 0.3 decay and frontier count, deterministic | same report, Part II |
| 300 runs (30 maps x 10 seeds), 15.2 vs 41.0, 63%, all 300 | same report |
| 29 of 30 maps worst beat random's best | same report |
| Wasted 1.1 (7%) vs 21.4 (52%); 90% coverage at 8.8 vs 21.3 | same report |
| most_edge 24.4, own best-effort implementation | same report |
| expected_view 13.2 excluded; gray_los_wide 17.5, better in 73 of 300; 0.23 s vs 0.06 s; teleport; tuned on 10 of 30 maps | same report, limits |
| (n+1)! and min-max formulation | same report, Part I |
| Paper reference: Meriaux et al., "On Mobile Ad Hoc Networks for Coverage of Partially Observable Worlds", arXiv 2512.09495 | same report, references |
| Public URLs, commit dates 5 Nov to 18 Dec 2026 | `git remote`, `git log` of `...\Assignment_2` |

### Media shortlist

1. `...\Assignment_2\docs\assets\gifs\five_dungeon_483_seed_0.gif`, 1406x688, 28.8 s, 657 KB. Five rules on one map.
2. `...\docs\assets\gifs\single_ray_frontier.gif`, 450x502, 7.8 s, 32 KB, with `single_random.gif`, 450x502, 29.3 s, 84 KB. A side by side pair that shows the result without a chart.
3. `...\report\figures\v2_how_it_works.png`, 2130x772. How the score is computed.
4. `...\report\figures\v2_per_map.png`, 748x429. Deployments on each of the 30 maps.
5. `...\report\figures\v2_relative.png`, 711x389. Deployments relative to random.
6. `...\report\figures\v2_trace.png`, 1681x467. Four decisions from one run.

Do not use `...\report\figures\useful_vs_wasted.png` or `coverage_curves.png`. I looked at both and they come from the earlier version of the report (rule names "gray", "gray-LOS", "min-dist"), not the final one.

---

## 4. FleetDeck (COMP 598 final project)

```yaml
---
title: "FleetDeck: checking and repairing LLM mission plans for a vehicle fleet"
description: "An operator types a mission for five simulated vessels. A locally hosted language model drafts a plan, code checks and repairs it, and the operator approves it in a browser console."
startDate: 2026-10-15
endDate: 2026-12-22
tags: [LLM Planning, Multi-Robot Systems, Human-Robot Interaction, Verification, Simulation, Python, TypeScript]
projectType: [Academic]
image: "D:\\Desktop\\Classes\\Fall_2026\\COMP 598\\Project\\demo_video\\out\\report_harbour_map_1920.png"
coverImage: "D:\\Desktop\\Classes\\Fall_2026\\COMP 598\\Project\\report\\figures\\fig1_overview.png"
github: ""
demo: ""
featured: false
status: completed
term: "Fall 2026"
date: 2026-12-22
---
```

FleetDeck was my final project for COMP 598 at McGill in fall 2026. I worked alone. The course posed the problem of human validation of plans: if a language model writes the plan for a group of robots, how does a person know it is safe to approve?

### How it works

The operator types a mission in plain language for a fleet of five simulated vessels in a harbour. An open-weight language model running locally proposes a plan in a typed format, one list of steps per vessel. The plan is not trusted. Seventeen rules check it for errors such as entering a no-go area, and the simulator then rehearses it. A check takes 0.33 seconds at the median. When a vessel's steps fail, only that vessel's part is sent back for repair with the failure named, up to 10 model calls. The language model never draws routes. Every "go to" step is routed by code on a visibility graph around the islands and restricted areas. The operator sees the result in a browser console and approves, edits or rejects it.

The simulator is PettingZoo MPE2, the plans are typed with DSPy, the models run under Ollama, and the console is React and TypeScript. I developed on one harbour of 400 by 300 m, tested on a second harbour the system had not seen, and dropped in a map of Montreal's Old Port with no code change.

### Results

With Qwen3 8B on a single RTX 3080, over 240 episodes, none of the 240 first plans was valid. The naive baseline, which executes the first plan, failed all 40 of its episodes and entered a no-go area 5.5 times per episode on the development harbour. The full system with code routing completed 7 of 20 missions on the development harbour and 2 of 20 on the held-out harbour, with no no-go entries in either.

I also planted errors in valid plans. The checks caught 94.9% of the planted error types on the development harbour and 94.4% on the held-out one, with no false alarm on 120 clean plans.

On a generated set of missions at four difficulty levels, gpt-oss 20B produced valid plans 94% of the time, and Qwen3-Next 80B reached 100%. The fixed loop matched tool-calling agents while making far fewer model calls.

### Limits

Completion is low. Seven of 20 and 2 of 20 is not a system you would hand to an operator. The checks cover what a plan does, not what the operator meant: errors of intent, such as surveying the wrong area, were caught 0 times by design, which is the reason a person stays in the loop. Wording mattered more than it should. Rephrasing one mission changed success from 1 of 10 to 6 of 10. I built a human review trial but did not run it, so I have no data on how well people catch the remaining errors.

Body word count: about 440.

### Sources

| Fact | Source |
|---|---|
| Title, course, solo, problem statement ("Hard Problem B") | `D:\Desktop\Classes\Fall_2026\COMP 598\Project\report\main.pdf` (8 pp., 22 Dec 2026); extract `...\scratchpad\content\p598.txt` |
| 17 rules plus rehearsal, 0.33 s median, per-vehicle repair up to 10 calls, visibility-graph routing | same report |
| Stack: PettingZoo MPE2, DSPy, Ollama, React + TypeScript | same report; `...\Project\comp598-fleet\README.md` |
| Five vessels, 400 x 300 m development harbour, held-out harbour, Montreal Old Port | same report |
| Qwen3 8B on RTX 3080, 240 episodes, 0 of 240 first plans valid, naive failed 40 of 40 with 5.5 no-go entries per episode | same report; figure `...\report\figures\fig_exp1.png` (viewed) |
| 7 of 20 and 2 of 20, no no-go entries | same report; `fig_exp1.png` |
| 94.9% and 94.4% of planted error types, no false alarm on 120 clean plans, intent errors 0 | same report; `fig_checker.png` (viewed) |
| gpt-oss 20B 94%, Qwen3-Next 80B 100%, fixed loop vs tool-calling agents | same report; `fig_models.png` |
| Wording 1 of 10 vs 6 of 10 | same report |
| Human review trial built, not run | `...\Project\HANDOFF.md`, `NOTES_FOR_ACHAL.md` |
| No public URL: repo `D:\Desktop\Classes\Fall_2026\COMP 598` has no remote | `git remote -v` |

### Media shortlist

1. `...\Project\demo_video\out\report_harbour_map_1920.png`, 1920x1080, 1.7 MB. The console with routes on the map. Best single still.
2. `...\Project\submission\demo_video.mp4`, 1920x1080, 88.8 s, 4.6 MB. Small enough to host as is.
3. `...\Project\demo_video\out\fleetdeck_demo_v12.mp4`, 1920x1080, 187.3 s, 118 MB. Newest and most complete cut. Needs re-encoding.
4. `...\Project\report\figures\fig1_overview.png`, 2130x1139. The loop in one figure (dark).
5. `...\Project\report\figures\fig_ladder.png`, 1019x674. Errors per plan as parts are added.
6. `...\Project\report\figures\fig_exp1.png`, 1019x585. Missions completed and no-go entries.
7. `...\Project\report\figures\fig_checker.png`, 1019x194. What the checks catch.
8. `...\Project\demo_video\out\console_plain_names_1920.png`, 1920x1080. Plan graph view.

---

## 5. CRAWLR at CUARL (job entry)

```yaml
---
title: "Research Intern, then Research Assistant"
company: "Concordia University Aerospace Robotics Lab (CUARL)"
location: "Montreal, QC"
startDate: 2025-05-01
endDate: 2026-09-04      # end of the last contract found. Simulation follow-on in December 2026 is informal.
description: "Teleoperation, onboard pose tracking and measurement tools for CRAWLR, a wheel-legged planetary rover."
technologies: [ROS 2, ZED 2i, Docker, Jetson AGX Xavier, OpenCV, Python, C++, Gazebo, MoveIt 2, Isaac Lab]
type: research
image: "D:\\Desktop\\Projects\\Portfolio\\portfolio_site\\public\\images\\uploads\\20250806_180732-1.gif"
coverImage: "D:\\Desktop\\Concordia\\COOP\\Internship #2\\crawlr-rl\\out\\2_cad_rover\\visual_rover_v4_photo_compare.png"
featured: true
term: "Summer 2025 to Summer 2026"
---
```

CRAWLR is a wheel-legged rover at Concordia's Aerospace Robotics Lab, built to study ways of moving through soft soil where ordinary wheels sink. It has 16 actuators. I joined Dr. Krzysztof Skonieczny's lab as an intern in May 2025 and stayed on part time.

### Summer 2025: teleoperation and simulation

When I started, the hardware existed but nobody could drive it remotely. I wrote the first teleoperation package in ROS 2, so that the wheels and legs could be driven from a game controller, and set up a simulation of the rover in Gazebo with MoveIt 2.

### Fall 2025: onboard pose tracking

A colleague's inching controller needed the rover's pose as feedback. My first approach tracked ArUco markers and reached 13.2 Hz, which was too slow. I replaced it with visual-inertial tracking from a ZED 2i stereo camera, running in a Docker container on the rover's Jetson AGX Xavier. On 20 recordings from October 2025 it produced pose at about 24 Hz. With the rover standing still, position noise was 0.1 to 0.8 mm per axis, and drift was at most 3 mm over 7 minutes. I never measured its accuracy against a ground-truth system, so I can state how steady it is but not how accurate. The tracking stayed on the rover, and a PhD student in the lab went on to use it for experiments.

### Summer 2026: wheel sinkage from video

Terramechanics experiments need to know how deep each wheel sinks, and this was being read off by hand. During a three-week research assistant contract in August and September 2026, I built a vision pipeline that finds the wheel centres from coloured markers in side-view video, fits the soil surface with RANSAC, and writes the sinkage of each wheel for every frame to a CSV with an overlay video. It is a prototype. It has not been validated against manual measurements.

### Paper

I am the second of three authors on a manuscript about variable-velocity inching for this rover, submitted to a journal in December 2026 and under review. I also made the supplemental video for the submission, which combines footage of the real rover with a visualization I built in NVIDIA Isaac Sim.

### December 2026: simulation and learning

I have started building a simulation of CRAWLR in MuJoCo and Isaac Lab to study learned locomotion. So far I have re-implemented two of the lab's existing controllers in it and trained first policies with PPO. A wheeled driving policy trained on flat ground with 4,096 parallel rovers drove a 6.2 m test course with a 10 degree rise without further training. A first inching policy stalls on the same rise. Many physical values in the model are still placeholders, and none of this has been run on the real rover.

Body word count: about 430.

### Sources

| Fact | Source |
|---|---|
| Rover purpose, 16 actuators | `D:\Desktop\Masters\Admissions\Grad-Applications\SOP\sections\research\project1.tex`; `D:\Desktop\Concordia\COOP\Internship #2\crawlr-rl\docs\proposal\crawlr_rl_proposal.pdf`; reference letter `D:\Desktop\Projects\Portfolio\portfolio_site\public\pdf\reference-letter-cuarl.pdf` (16-DOF) |
| Start May 2025, intern then part time | `...\portfolio_site\content\jobs\cuarl-robotics-intern.mdx`; `SOP\sections\research\overview.tex` |
| Teleoperation package, simulation, tracking in use by a PhD student | `reference-letter-cuarl.pdf`; screen recordings in `...\Internship #2\ss and videos\` (viewed) |
| ArUco 13.2 Hz replaced; ZED 2i, Docker, Jetson AGX Xavier; 20 recordings 2025-10-20; about 23.5 to 24 Hz; std 0.1 to 0.8 mm; drift at most 3 mm in 7 min; no ground truth | `...\Internship #2\crawlr-rl\docs\context\internship_work_survey.md`; `...\crawlr-zed\README.md`; `git log` of `crawlr-zed` (32 commits, 2025-09-18 to 2025-11-13) |
| RA contract 17 Aug to 4 Sep 2026; sinkage pipeline details; prototype, not validated | `...\crawlr-sinkage\README.md`, `docs\PROJECT_HISTORY.md`; `final_AGENT_Achal_summary_for_SOP.md` |
| Manuscript: second of three authors, initial submission, PDF dated 16 Dec 2026 | page 1 of `...\crawlr-video\ieee-access\momtaz-reference\IEEE_Acess_manuscript.pdf` |
| Supplemental video made by him, Isaac Sim visualization | `...\crawlr-video\ieee-access\HANDOFF_IEEE_VIDEO.md`, `MORNING_REPORT_23DEC.md`; title card frame of `draft_outputs\ieee_v28_sound_mix4_1080p_under100MB.mp4` (viewed) |
| Simulation in MuJoCo and Isaac Lab, two controllers re-implemented, PPO, 4,096 rovers, 6.2 m course with 10 degree rise zero-shot, inching v1 stalls, placeholders | `...\crawlr-rl\docs\proposal\crawlr_rl_proposal.pdf` (pp. 1 to 2) |

Two numbers conflict with his own statement of purpose, which says pose "at 30 Hz" and that the sinkage pipeline "produced the measurements behind the manuscript's experiments". The measured rate in the survey file is about 24 Hz, and the sinkage README calls the pipeline an unvalidated prototype. The draft above follows the measured files. See Open questions.

### Media shortlist

1. `...\portfolio_site\public\images\uploads\20250806_180732-1.gif`, 654x368, 5.3 s, 4.1 MB. A person crouched with a controller drives the rover. Already on the old site.
2. `...\portfolio_site\public\videos\uploads\20250807_144019.mp4`, 1920x1080, 9.5 s, 17 MB. Rover driving in the lab with two people. Needs re-encoding.
3. `...\Internship #2\crawlr-rl\out\2_cad_rover\visual_rover_v4_photo_compare.png`, 1835x600. Real rover beside the simulation model.
4. `...\crawlr-rl\out\2_cad_rover\visual_rover_v3_mars34.png`, 1600x1000, 2.5 MB. Simulation model on the Mars course.
5. `...\crawlr-sinkage\media\video\normal_sinkage_overlay.mp4`, 1920x1088, 70 s, 89 MB. Sinkage overlay on the rover in the soil bin. Lab footage, needs OK and re-encoding.
6. `...\Internship #2\ss and videos\20250822_045702.jpg`, 2252x4000. The first marker tracking test. No people.
7. `...\crawlr-rl\out\10_showreel\crawlr_showreel_v6.mp4`, 1920x1080, 79.5 s, 154 MB. Simulation showreel. Needs OK (reproduces colleagues' controllers).
8. `...\crawlr-video\ieee-access\draft_outputs\ieee_v28_sound_mix4_1080p_under100MB.mp4`, 1920x1080, 205.6 s, 95 MB. Do not publish until the journal permits.

---

## 6. Other candidates since the capstone

No full entries. Three lines each.

**MOVO on Gamma-zero (November 2026, ongoing).** Adding the Kinova MOVO as a new robot body to Gamma-zero, a single locomotion policy trained in MuJoCo MJX for more than 200 robots, with a PhD student at McGill's Mobile Robotics Lab. The model passes Gamma-zero's structural checks with 0 failures, and MJX simulates it at 1.18M physics steps per second with 8,192 environments. Trained in simulation only so far, and it depends on the maintainers' private code. Source: `D:\Desktop\Masters\McGill\Movo Gamma Zero Project\README.md`, `SUMMARY.md`.

**Camera mounts for underwater and surface robots (November to December 2026).** Parametric 3D-printed mounts for McGill's Mobile Robotics Lab ahead of reef fieldwork in Barbados: a two-camera belly mount for the Aqua2 hexapod, a stereo mount clamped to an ROV rail, and a 360 camera holder for a BlueBoat. Designed in CadQuery and Fusion with automatic checks on every build. Per the state files, not printed yet. Source: `D:\Desktop\Masters\McGill\Aqua Barbados\boat\STATE.md`, `submersible2\STATE.md`, `aqau\stereo mount CAD\HANDOFF_V2.md`.

**Paper on training VLA models on MIMIC (December 2026, in progress).** A paper drafted from the capstone's 56 training runs about what it took to train vision-language-action models on a low-cost robot. Working title: "What It Takes to Teach a Low-Cost Robot with Vision-Language-Action Models". Not written yet, experiments still running. Source: `D:\Desktop\Startup\Undergrad Paper\STATUS.md`, `PLAN_A.md`.

**COMP 598 Assignment 1 (fall 2026).** RRT and kinodynamic planners for the same course. I did not read the report. Source: `D:\Desktop\Classes\Fall_2026\COMP 598\Assignment_1\`.

**RoboWars 2026.** Notes and CAD, code and PCB folders for two robots, Black Copy and Definitely Overkill. The notes describe planned changes (battery packaging, metal gears, power distribution), not a finished robot. Source: `D:\Obsidian\Achal\Efforts\Projects\Robowars\2026\ROBOWARS 2026.md`, `D:\Desktop\ROBOWARS-2026\`.

**COEN 498, Pervasive Computing for Health (winter 2026).** Machine learning on wearable sensor data for activity recognition, done at the graduate project level. Source: `D:\Desktop\Masters\Admissions\Grad-Applications\SOP\sections\coursework.tex`, `D:\Desktop\Classes\Winter 2026\COEN 498\`.

**COEN 320 real-time systems project and AERO 417 report (winter and summer 2026).** Course work, folders only checked by name. Source: `D:\Desktop\Classes\Winter 2026\COEN 320\`, `D:\Desktop\Classes\Summer 2026\AERO 417\Final Report\`.

**Servo robot platform (December 2026).** Research notes only, three files comparing existing servo robots and controllers. An idea, not a project. Source: `D:\Desktop\Startup\Research\Servo robot platform\`.

**MRL holiday video.** A page of ideas for a lab video. Nothing made. Source: `D:\Obsidian\Achal\Efforts\Projects\MRL Christmas Video.md`.

`D:\Desktop\Startup\Projects\` is empty. `D:\Desktop\Classes\Fall_2026\` contains only COMP 598.

---

## 7. "Hands on" page: clips of robots being operated

I looked at sampled frames from every clip below. I did not identify anyone from their face, so "a person" may or may not be Achal. He needs to confirm who is in each. Full details are in `new-media.json` (records with `robot_page: true`).

**Count: 33 clips proposed.** Two of them are cuts of the same scene (the old home background). Six more are duplicates or originals of clips already listed and are kept in the JSON for sourcing only.

### Kinova MOVO (5)

| Path | Res, duration, size | Shows | Suggested caption |
|---|---|---|---|
| `D:\Desktop\Startup\Capstone\Website\assets\video-axe-teleop.mp4` | 1280x720, 24.2 s, 7.4 MB | MOVO teleoperated with the Axe4 arms at the public demo, visitors watching | Teleoperating the Kinova MOVO with our Axe4 arms, March 2026. |
| `...\Website\assets\video-movo-bimanual.mp4` | 720x1280, 20.0 s, 3.2 MB | Both MOVO arms driven from a game controller in the lab | Both MOVO arms under controller teleoperation. |
| `D:\Desktop\Startup\Capstone\images\WhatsApp Video 2026-02-21 at 3.17.02 AM.mp4` | 848x478, 57.0 s, 10.7 MB | First person: terminal, a hand on a controller, then the MOVO arm moves | First arm motion on the MOVO after the bring-up, February 2026. |
| `...\images\WhatsApp Video 2026-02-21 at 3.53.43 AM.mp4` | 636x848, 37.2 s, 11.9 MB | First person, controller in hand, MOVO arm moving | Driving a MOVO arm from a handheld controller. |
| `...\images\WhatsApp Video 2026-02-21 at 3.53.48 AM.mp4` | 636x848, 37.7 s, 12.0 MB | MOVO arm and gripper test, whole robot in frame | MOVO arm and gripper test. |

Also `...\images\WhatsApp Video 2026-02-21 at 3.17.06 AM.mp4` (848x478, 26.3 s, 5.0 MB), MOVO arms beside the desk. Counted below under MIMIC era extras.

### MIMIC (10)

| Path | Res, duration, size | Shows | Suggested caption |
|---|---|---|---|
| `...\Website\assets\video-mimic-working.mp4` | 720x1280, 19.9 s, 4.9 MB | Pick, handover, place at demo day | MIMIC running X-VLA on the full task. |
| `...\Website\assets\video-xvla-lowlight.mp4` | 480x854, 30.9 s, 4.3 MB | Same task with the lights off and a flashlight | X-VLA still working with the room lights off. |
| `...\Website\assets\video-voice-to-action.mp4` | 848x480, 60.0 s, 8.7 MB | Talking to the tic-tac-toe agent (pieces placed by hand, per MEDIA.md; not viewed) | Talking to the tic-tac-toe agent. |
| `D:\Downloads\Bimanula_handover_test_working.mp4` | 464x832, 34.1 s, 8.9 MB | Early handover test, several people watching and reacting | The first working bimanual handover. |
| `D:\Downloads\20260302_173546.mp4` | 640x360, 17.3 s, 3.8 MB | A person places a blue O by hand, playing against the robot | Playing tic-tac-toe against MIMIC. |
| `D:\Downloads\20260217_224639.mp4` | 854x480, 27.4 s, 7.7 MB | Arms placing a red X on the board | A policy rollout, February 2026. |
| `D:\Downloads\20260219_224201_1.mp4` | 854x480, 27.2 s, 8.2 MB | A hand starts a run from a laptop, arms move pieces | Starting a policy run from the laptop. |
| `D:\Downloads\20260105_235104.mp4` | 854x480, 16.9 s, 5.2 MB | First person, hand on a teleoperation arm, follower arms moving | Recording demonstrations, January 2026. |
| `...\images\WhatsApp Video 2026-02-21 at 3.17.06 AM.mp4` | 848x478, 26.3 s, 5.0 MB | MOVO arms moving beside the lab desk | MOVO arms under joint control. |
| `...\portfolio_site\public\videos\uploads\20251017_184059.mp4` | 1920x1080, 30.8 s, 66 MB | Lab montage, people working on the MIMIC frame | Building MIMIC, October 2025. |

### Before the capstone: SO-101 arms and the base (5)

| Path | Res, duration, size | Shows | Suggested caption |
|---|---|---|---|
| `...\portfolio_site\public\videos\bg_1080p.mp4` | 1906x1080, 30.2 s, 21 MB | Old home background: two SO-101 arms hand over a blue block on a bench, one person seated behind | Two SO-101 arms handing over a block, summer 2025. |
| `...\portfolio_site\public\videos\hero_bg_1_1080p.mp4` | 1920x1080, 33.2 s, 10.7 MB | Second cut of the same scene | Same. Use one of the two. |
| `...\public\images\uploads\single-arm-auto-demo-1.gif` | 260x462, 17.8 s, 5.8 MB | One SO-101 arm picks a block and places it in a box | A single arm policy picking and placing. |
| `...\public\images\uploads\20250827_224916-1.gif` | 368x654, 5.4 s, 6.6 MB | Mecanum base driven from an Xbox controller in the foreground | First drive of the mecanum base, August 2025. |
| `...\public\videos\uploads\20250828_065026.mp4` | 1920x1080 rotated, 8.3 s, 10.5 MB | Early MIMIC frame, a team member moving the arms | The first MIMIC frame, August 2025. |

The 4K original of the background scene is `D:\Downloads\Bimanual Working.mp4` (3840x2176, 30.4 s, 281 MB).

### CRAWLR rover (4)

| Path | Res, duration, size | Shows | Suggested caption |
|---|---|---|---|
| `...\public\images\uploads\20250806_180732-1.gif` | 654x368, 5.3 s, 4.1 MB | A person crouched with a controller drives the rover | Teleoperating CRAWLR, August 2025. |
| `...\public\images\uploads\20250806_181029-1.gif` | 654x368, 2.7 s, 2.8 MB | Rover drives past a seated operator | CRAWLR under joystick control. |
| `...\public\videos\uploads\20250807_144019.mp4` | 1920x1080, 9.5 s, 17 MB | Rover driving, one person with a controller, one crouched | Driving CRAWLR with the teleoperation package. |
| `...\public\videos\uploads\20250812_192235.mp4` | 1920x1080 rotated, 6.8 s, 12 MB | Rover crossing the lab floor | CRAWLR on the lab floor. |

### Earlier robots from the old site (9)

| Path | Res, duration, size | Shows | Suggested caption |
|---|---|---|---|
| `...\videos\uploads\20240414_085822.mp4` | 1920x1080 rotated, 6.7 s, 14 MB | Hovercraft released by hand on a wood floor | The autonomous hovercraft, April 2024. |
| `...\videos\uploads\20240416_034507.mp41728672007457.mp4` | 1080x1920, 25.4 s, 28 MB | Hovercraft on a walled track | The hovercraft on the course. |
| `...\videos\uploads\20240801_161636.mp4` | 1080x1920, 9.5 s, 20 MB | Small drone flown in an alley by two people | Drone test flight, August 2024. |
| `...\videos\uploads\20250208_191552.mp4` | 1920x1080 rotated, 13.0 s, 24 MB | Drone on a desk, a person with the transmitter, map on a laptop | Drone bench test, February 2025. |
| `...\videos\uploads\20250315_135158.mp4` | 2400x1080 rotated, 9.9 s, 25 MB | Clear and red competition build on a table, several people | Caption needed from Achal. |
| `...\videos\uploads\20250316_151914.mp4` | 2400x1080 rotated, 17.2 s, 43 MB | The same build running in a tub of water | Caption needed from Achal. |
| `...\videos\uploads\VID-20241221-WA0012.mp4` | 848x478, 22.7 s, 4.2 MB | Wheeled robot with an arm seen from above, one person beside it | Caption needed from Achal. |
| `...\videos\uploads\VID_397570823_173928_182.mp4` | 1080x1920, 42.9 s, 25 MB | Small white wheeled robot on a green tape course, text banner burned in | Caption needed from Achal. |
| `...\videos\uploads\20250221_044841.mp4` | 1920x1080 rotated, 9.1 s, 19 MB | Printed gear train turning on a motor (mechanism only) | Printed gearbox test. Optional. |

### Not found

No RoboWars match footage turned up. `D:\Desktop\ROBOWARS-2026`, `D:\Desktop\Projects\ROBOWARS2025`, `D:\Desktop\Projects\RoboWars-2024` and `D:\Desktop\Projects\Definitely Overkill - Robowars 2025` contain no mp4 or mov files. The only RoboWars clip is `...\videos\uploads\20250925_192936.mp4`, a promo video projected on a window, with no robot in it.

### Notes for whoever builds the page

Most phone clips are 10 to 66 MB at 1080p and several carry a rotation flag. Re-encode to 720p H.264 without audio and bake the rotation in. The old site's gifs are 3 to 7 MB each and should become mp4.

---

## 8. Old site `public/videos/uploads`: the 18 clips

One row of four frames was extracted from each clip with ffmpeg and viewed. Contact sheets are in `D:\ClaudeTemp\claude\s\959315674182\scratchpad\content\sheets\upA.jpg` and `upB.jpg`.

| # | File | Res, duration, size | What it shows | Use |
|---|---|---|---|---|
| 1 | `20240414_085822.mp4` | 1920x1080 rotated, 6.7 s, 14.3 MB | Black hovercraft on a wood floor, a hand releases it | Hands on, hovercraft entry |
| 2 | `20240416_034507.mp41728672007457.mp4` | 1080x1920, 25.4 s, 27.9 MB | Hovercraft moving along a walled track | Hands on, hovercraft entry |
| 3 | `20240801_161636.mp4` | 1080x1920, 9.5 s, 20.5 MB | Small drone flown in an alley, two people with controllers, camera pans up a building | Hands on, drone entry |
| 4 | `20240829_153629.mp4` | 1920x1080 rotated, 20.5 s, 41.0 MB | Outdoor booth under a tent with an IEEE Concordia banner, visitors trying a headset | Not a robot clip |
| 5 | `20241112_193246.mp4` | 1920x1080 rotated, 21.5 s, 46.5 MB | Monitors with scrolling test logs in an office | Not a robot clip (likely the Microchip entry) |
| 6 | `20241216_052709.mp4` | 1280x720, 12.8 s, 16.5 MB | 3D printer dashboard on a screen | Not a robot clip |
| 7 | `20241220_000110.mp4` | 1920x1080, 9.9 s, 21.2 MB | LED strip lighting in a dark room | Not a robot clip (likely IoT automation) |
| 8 | `20250208_191552.mp4` | 1920x1080 rotated, 13.0 s, 23.5 MB | Drone on a desk beside a laptop with a map, a person holding the transmitter | Hands on, drone entry |
| 9 | `20250221_044841.mp4` | 1920x1080 rotated, 9.1 s, 19.3 MB | Close up of a red printed gear train on a motor | Optional, RoboWars entry |
| 10 | `20250315_135158.mp4` | 2400x1080 rotated, 9.9 s, 25.0 MB | Clear and red competition build on a table, several people with lanyards | Hands on once captioned |
| 11 | `20250316_151914.mp4` | 2400x1080 rotated, 17.2 s, 43.4 MB | The same build running in a tub of water | Hands on once captioned |
| 12 | `20250807_144019.mp4` | 1920x1080, 9.5 s, 17.0 MB | CRAWLR rover driving in the lab, one person with a controller, one crouched | Hands on, CRAWLR entry |
| 13 | `20250812_192235.mp4` | 1920x1080 rotated, 6.8 s, 12.1 MB | CRAWLR crossing the lab floor, a person walks through | Hands on, CRAWLR entry |
| 14 | `20250828_065026.mp4` | 1920x1080 rotated, 8.3 s, 10.5 MB | Early MIMIC: SO-101 arms on the frame over the base, a team member moving them, CAD on a monitor | Hands on, MIMIC entry |
| 15 | `20250925_192936.mp4` | 1920x1080 rotated, 30.8 s, 66.0 MB | RoboWars promo video projected on a building window at night | Not a robot clip |
| 16 | `20251017_184059.mp4` | 1920x1080, 30.8 s, 66.1 MB | Lab montage: people at the MIMIC frame, a video edit on a monitor | Hands on, MIMIC entry |
| 17 | `VID-20241221-WA0012.mp4` | 848x478, 22.7 s, 4.2 MB | Wheeled robot with an arm, seen from above, one person beside it | Hands on once identified |
| 18 | `VID_397570823_173928_182.mp4` | 1080x1920, 42.9 s, 24.6 MB | Small white wheeled robot on a green tape course, banner text burned in, people crouched nearby | Hands on once identified |

---

## 9. Home page "Updates"

Newest first. Each line is backed by a file named in the sections above.

- **Dec 2026** Finished FleetDeck, my COMP 598 final project on checking LLM mission plans for a simulated fleet of five vessels.
- **Dec 2026** Published the Dream Arena report and project page, a world model trained on my capstone data and used to test a robot policy without the robot.
- **Dec 2026** Published a corner selection rule for connected multi-robot coverage that needed 63% fewer deployments than random placement over 300 runs.
- **Nov 2026** Started adding the Kinova MOVO to Gamma-zero with McGill's Mobile Robotics Lab.
- **Sep 2026** Finished a research assistant contract at CUARL, building a tool that measures rover wheel sinkage from video.
- **Apr 2026** Submitted the MIMIC capstone final report.
- **Mar 2026** Demonstrated MIMIC and teleoperated a Kinova MOVO with our own arms at the capstone showcase.

Held back until approved (see Needs Achal's OK):

- **Dec 2026** Second author on a journal manuscript about inching locomotion for the CRAWLR rover, now under review.
- **May 2026** MISC Robotics, the startup that grew out of the capstone, won two awards at Concordia's Gina Cody Demo Day.

Not an update, but useful for the About text: expected graduation is 31 May 2027 (`final_AGENT_Achal_summary_for_SOP.md`).

---

## 10. Newest résumé

`D:\Desktop\Masters\Admissions\Achal Patel Independant Robotics Resume.pdf`, 86,810 bytes, modified 2026-09-16 14:43. It is the newest résumé PDF under both `D:\Desktop\Masters\Admissions` and `D:\Desktop\Concordia\COOP\Internship #3\resume` (an identical copy sits in the second folder, and `D:\Desktop\Concordia\Resume\resume 2026\resume\Achal Patel Masters Resume (1page).pdf` has the same size and timestamp). It predates everything from fall 2026, so it lists none of the McGill work. The file name is targeted at one company and misspells "Independent". The LaTeX source appears to be `...\Internship #3\resume\resume_one_pager.tex`.

---

## Needs Achal's OK

Nothing in this list is in the drafts above unless stated.

1. **Startup name and role.** The MIMIC draft names "MISC Robotics" and says "co-founded with two teammates". It does not give the CTO title. Confirm the name can appear, and whether to add the title.
2. **Startup awards and money.** Innovation Fund support, the Demo Day awards, any amounts, revenue, the McGill arms order, investor conversations, the overseas collaboration, and mentors' names are all left out. The awards were covered in a public Concordia article, so a line without amounts may be fine. His call.
3. **The journal manuscript.** The CRAWLR draft says "second of three authors on a manuscript ... submitted to a journal in December 2026 and under review". It does not give the title, the journal or the co-author's name. Source files say the manuscript is confidential. Confirm even this much is acceptable to the corresponding author.
4. **The supplemental video.** Must not be published anywhere before the journal allows it. It also uses a colleague's footage and data. Listed in media with an embargo flag only.
5. **CRAWLR simulation and RL follow-on.** Unpublished, early, and it reproduces two colleagues' controllers. The draft describes it in one paragraph with no names. Confirm with the lab before showing the showreel or comparison numbers.
6. **Lab footage.** The sinkage overlay video and the side-view experiment clips were recorded for the lab's experiments.
7. **Gamma-zero.** Depends on the maintainers' private code. Kept to the candidates list. Needs their OK before a public entry.
8. **FleetDeck background.** The project was inspired by a day demonstrating a company's operator console at an event, and the course instructor is linked to that company. Left out of the draft.
9. **How FleetDeck and the December work were built.** The handoff files show FleetDeck, the CRAWLR simulation work and the Gamma-zero work were carried out largely through coding agents under his direction. The Dream Arena report has an AI-use statement. The FleetDeck report does not, and its README section on AI tools is an unwritten placeholder. Decide how each entry should describe this. The FleetDeck draft currently says "I built" and "I worked alone".
10. **Auditing.** His statement of purpose says he audited both McGill courses. The CADENCE report says he was auditing and not graded. The drafts say "my final project for COMP 765" and "in COMP 598" without saying audited. Decide whether to state it.
11. **Faces.** Teammates, students and visitors are visible in most capstone clips, the team photo, the CRAWLR clips and several old uploads. Each is flagged in the JSON.
12. **"Co-led" against "equal contribution".** The public capstone site marks three authors as equal contributors. His statement of purpose says "I co-led the team of six". The supervisor's letter says team lead. The draft uses "co-led".
13. **Named people.** Supervisors are named in the MIMIC draft because the public capstone site names them. Colleagues at CUARL and McGill are not named anywhere in the drafts.
14. **Reference letter.** `public\pdf\reference-letter-cuarl.pdf` is in the old site's public folder. Decide whether it should stay public. It mentions a funding amount.
15. **Grades.** The capstone grade and GPA are left out.
16. **Downloads clips.** Five proposed "Hands on" clips come from `D:\Downloads`, which was outside the folders I was asked to scan. They are phone originals that never went on a site.

## Open questions

1. Who is in each "Hands on" clip? I described people by role and did not identify anyone.
2. What are uploads 10, 11, 17 and 18 (the clear and red build in water, the robot with an arm, the small white robot on tape)? Likely competition entries, but nothing I read says which.
3. Pose tracking rate: 24 Hz measured (survey file), 30 Hz in the statement of purpose, 20 to 30 Hz on the old site. Which should the site say? The draft says about 24 Hz.
4. Did the sinkage pipeline produce measurements used in the manuscript? The statement of purpose says yes. The README says it is an unvalidated prototype.
5. Which version of the supplemental video was submitted, and was it submitted by the 23 December deadline?
6. Is the FleetDeck report of 22 December the submitted one, or the 23-page version of 10 December in `submission\`? Can the report or code be made public? There is no public URL at present.
7. Dream Arena start date. The frontmatter uses the term start as a placeholder.
8. Are the three sites live? URLs come from git remotes only: `the-mimic-robotics.github.io`, `ac-pate.github.io/Dream-Arena`, `ac-pate.github.io/CADENCE-corner-selection`.
9. `...\Dream Arena\videos\INDEX.md` still says 2 of 30 full successes. The final report and site say 4 of 30 after re-judging. The draft uses 4 of 30.
10. Capstone report inconsistencies recorded in `Website notes\RESULTS.md`: "over 70%" against 5 of 15, "under $3,000" against $5,397.67, 720 against 678 against 1,340 episodes, onboard RAM 32 against 48 GB, handover "95%" against 10 of 11. The draft uses the logged counts.
11. The paper-in-progress notes say 442 of 678 episodes in one training set named the wrong square in their instruction, and that which checkpoint drove the 34 robot recordings is not recorded. This does not change the 5 of 15 result but is worth knowing before writing more about the capstone results.
12. CRAWLR job dates. The contract found ends 4 September 2026. Is he still formally at the lab?
13. Should the CUARL entry stay a job entry, or become a project entry for CRAWLR with the job entry kept short?
14. The Dream Arena model code is not public. Should the entry link the site repository as "github"?
15. Résumé: is there a newer one outside the two folders searched? The newest found is from September 2026.

## Corrections to old site

`content\projects\numic-robotics.mdx`

1. "Dr. Meyer" should be Dr. David Meger.
2. The third supervisor, Dr. Chris Yee Wong, is missing.
3. Term "Fall 2025 - Winter 2025" should be Fall 2025 to Winter 2026.
4. Status "in-progress" and empty endDate. The final report is dated 17 April 2026.
5. Cost "~$2,000". The final figures are CAD $5,397.67 in total and about $2,500 without the onboard PC.
6. The team table (2 mechanical, 3 electrical or computer, 1 computer science, "Me + Partner (McGill)" as leads) does not match the six authors on the public site. There was no McGill student co-lead.
7. The MOVO price is given as about $100,000 or more. The capstone notes say over $200,000.
8. Teleoperation arms are described as planned. Axe4 was built and demonstrated.
9. The file name misspells the project ("numic").
10. Emojis and em dashes throughout, against the new style rules.

`content\jobs\cuarl-robotics-intern.mdx`

11. The "20 to 30 Hz estimation" claim should follow the measured value, about 24 Hz, and should say the tracking moved from ArUco markers to an onboard ZED 2i camera.
12. Typos: "fist", "Transferd", "swithing".
13. endDate 2025-12-01 misses the August to September 2026 research assistant contract.

Other entries (from the cross-check recorded in `final_AGENT_Achal_summary_for_SOP.md`, not re-verified by me)

14. A teammate's surname is misspelled "Deroshes".
15. The Kalman filter project is labelled ELEC 484. The report says ELEC 473.
16. The same project is called an EKF. It was a linear Kalman filter.
17. The Canadian Engineering Competition robot is described as autonomous. It was teleoperated from a phone.
18. Microchip internship dates should be 3 September to 20 December 2024.
19. MakeUofT 2024 is presented as a win. It was not.

Site-wide

20. `public\videos\uploads` holds about 500 MB across 18 clips, and the two home background videos add 32 MB. Six of the 18 are not robot footage (rows 4, 5, 6, 7, 15 and arguably 9 in section 8).

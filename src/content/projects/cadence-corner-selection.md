---
title: CADENCE corner selection
term: Fall 2026
description: A deterministic rule for choosing where the next robot goes in connected multi-robot coverage. It needed 15.2 deployments against 41.0 for random placement over 300 paired runs.
hero: /cadence/five-rules.gif
heroAlt: Five placement rules covering the same grid map side by side from the same start.
thumb: /cadence/thumb.mp4
role: Sole author
with: COMP 598, McGill
stack: Python
course: COMP 598, McGill
order: 4
startDate: 2026-11-05
endDate: 2026-12-18
date: 2026-12-18
tags:
  - Multi-Robot Systems
  - Coverage
  - Heuristic Search
  - Python
  - Simulation
projectType:
  - Course project
image: /cadence/ray-frontier.gif
coverImage: ''
galleryImages: []
video: /cadence/five-rules.gif
github: https://github.com/ac-pate/CADENCE-corner-selection
demo: https://ac-pate.github.io/CADENCE-corner-selection/
report: /reports/cadence-corner-selection.pdf
featured: true
status: completed
---
This was the second assignment in McGill's COMP 598 in fall 2026. It builds on CADENCE, a method from Meriaux et al. for covering an unknown building with a team of robots that must stay in radio contact. Robots are deployed one at a time, each to a corner that an already placed robot can see. The original method picks that corner at random. I wrote a rule, `ray_frontier`, that picks the corner from which the most unseen space is likely to be visible.

Over 300 paired runs on 30 maps it covered the map in 15.2 deployments on average against 41.0 for random, and it needed fewer in every run.

**The [project site](https://ac-pate.github.io/CADENCE-corner-selection/) has the rule, the comparison and the animations. The code is on [GitHub](https://github.com/ac-pate/CADENCE-corner-selection) and the writeup is in the [report](/reports/cadence-corner-selection.pdf).** A few of the figures are below.

![One run on a dungeon map: at each decision the candidate corners are shaded by score, the best one is starred, an agent is placed there and new cells appear](/cadence/fig2.mp4)

Figure 1. Every decision of one run, at 4 times speed.

![Three panels on a grid map: what the team knows, rays cast from a candidate corner into unknown cells, and the frontier cells that corner can see](/cadence/how.png)

Figure 2. How `ray_frontier` scores one corner.

![Deployments on each of the 30 maps for random, gray-LOS-wide and ray-frontier, with maps sorted by the random baseline's mean](/cadence/per-map.png)

Figure 3. Deployments on each of the 30 maps.

![Violin plot of deployments as a fraction of the random baseline for four rules](/cadence/relative.png)

Figure 4. Deployments relative to random. Lower is better.

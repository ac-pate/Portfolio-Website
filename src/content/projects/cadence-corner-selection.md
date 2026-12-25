---
title: CADENCE corner selection
term: Fall 2026
description: A deterministic rule for choosing where the next robot goes in connected multi-robot coverage. It needed 15.2 deployments against 41.0 for random placement over 300 paired runs.
hero: /cadence/five-rules.gif
heroAlt: Five placement rules covering the same grid map side by side from the same start.
thumb: /cadence/fig2.mp4
thumbFit: contain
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
This was the second assignment in McGill's COMP 598 in fall 2026. It builds on CADENCE, a method from Meriaux et al. for covering an unknown building with a team of robots that must stay in radio contact. Robots are deployed one at a time. Each new robot goes to a corner that an already placed robot can see, so the team stays connected. The open question is which corner to pick. The original method picks at random among the candidates.

The clip above runs 5 placement rules on the same map from the same start.

## The rule

I wrote a rule called `ray_frontier`. For each candidate corner it casts rays into the part of the map nobody has seen yet. Each unknown cell along a ray adds to the score, and a cell's weight is multiplied by 0.3 for every seen wall the ray has already crossed, so cells behind walls count for little. The rule then adds the number of frontier cells the corner can see directly. The corner with the highest score gets the next robot. There is no randomness in it.

![Three panels on a grid map: what the team knows, rays cast from a candidate corner into unknown cells, and the frontier cells that corner can see](/cadence/how.png)

Figure 1. How `ray_frontier` scores one corner.

![One run on a dungeon map: at each decision the candidate corners are shaded by score, the best one is starred, an agent is placed there and new cells appear](/cadence/fig2.mp4)

Figure 2. Every decision of one run on map dungeon_12, 11 deployments, at 4 times speed.

## Result

I compared rules over 300 paired runs: 30 maps with 10 starting seeds each.

| Rule | Mean deployments to cover the map |
|---|---|
| Random (the original method) | 41.0 |
| Most edge (the paper's heuristic, my implementation) | 24.4 |
| `gray_los_wide` (a simpler rule of mine) | 17.5 |
| `ray_frontier` | 15.2 |

`ray_frontier` needed 63% fewer deployments than random, and fewer in every one of the 300 runs. On 29 of the 30 maps its worst start still beat random's best start.

It also wastes less. Random placement made 21.4 deployments per run that revealed nothing new, which is 52% of its deployments. `ray_frontier` made 1.1, or 7%. It reached 90% coverage after 8.8 deployments against 21.3.

![Deployments on each of the 30 maps for random, gray-LOS-wide and ray-frontier, with maps sorted by the random baseline's mean](/cadence/per-map.png)

Figure 3. Deployments on each of the 30 maps.

![Violin plot of deployments as a fraction of the random baseline for four rules](/cadence/relative.png)

Figure 4. Deployments relative to random. Lower is better.

## Limits

One variant, `expected_view`, scored better at 13.2 deployments. I excluded it because it gains from a quirk in how the simulator reveals cells, not from a better decision. `gray_los_wide` still beat `ray_frontier` in 73 of the 300 runs. `ray_frontier` is also slower, at 0.23 s per decision against 0.06 s. The simulator teleports robots to their corners, so travel cost is not counted. I tuned the constants on 10 of the 30 maps.

## Route counting

The assignment also had a counting part. With n waypoints and 2 robots there are (n+1)! ways to split and order the route, and I wrote the min-max formulation of the two-robot problem.

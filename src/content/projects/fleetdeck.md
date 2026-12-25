---
title: "FleetDeck: mission planning for robot fleets with a language model"
term: Fall 2026
description: An operator types a mission for a fleet of vehicles. A locally hosted language model drafts a plan, code checks and repairs it, and the operator approves it in a browser console.
hero: /fleetdeck/demo.mp4
heroAlt: Screen recording of the operator console as a mission is typed, planned, checked and approved.
thumb: /fleetdeck/map-run.mp4
role: Sole author
with: COMP 598, McGill
stack: PettingZoo MPE2, DSPy, Ollama, React, TypeScript
course: COMP 598, McGill
order: 3
startDate: 2026-10-15
endDate: 2026-12-22
date: 2026-12-22
tags:
  - LLM Planning
  - Multi-Robot Systems
  - Plan Verification
  - Human Review
  - Python
  - TypeScript
projectType:
  - Course project
image: ''
coverImage: ''
galleryImages: []
video: /fleetdeck/demo.mp4
github: ''
demo: ''
report: /reports/fleetdeck.pdf
featured: false
status: completed
---
FleetDeck was my final project for McGill's COMP 598 in fall 2026. The course posed the problem of human validation of plans: if a language model writes the plan for a group of robots, how does a person know it is safe to approve?

## How it works

The operator types a mission in plain language for a fleet of simulated vessels in a harbour. An open-weight language model running locally proposes a plan in a typed format, one list of steps per vessel. The plan is not trusted. 17 rules check it for errors such as entering a no-go area, and the simulator then rehearses it. A check takes 0.33 s at the median. When a vessel's steps fail, only that vessel's part is sent back for repair with the failure named, for up to 10 model calls. The language model never draws routes. Every "go to" step is routed by code on a visibility graph around the islands and restricted areas. The operator sees the result in a browser console and approves, edits or rejects it.

![Diagram of the loop in six stages: mission, generate, check, review, repair and execute](/fleetdeck/overview.png)

Figure 1. The loop: generate, check, repair, review, execute.

![The operator console with a harbour map, planned vessel routes, survey areas and restricted areas](/fleetdeck/map.png)

Figure 2. The console with planned routes on the harbour map.

The simulator is PettingZoo MPE2, the plans are typed with DSPy, the models run under Ollama, and the console is React and TypeScript. I developed on one harbour of 400 by 300 m, tested on a second harbour the system had not seen, and loaded a map of Montreal's Old Port with no code change.

## Results

With Qwen3 8B on a single RTX 3080, over 240 episodes, none of the 240 first plans was valid. The naive baseline, which executes the first plan, failed all 40 of its episodes and entered a no-go area 5.5 times per episode on the development harbour.

| Measure | Development harbour | Held-out harbour |
|---|---|---|
| Missions completed, full system with code routing | 7 of 20 | 2 of 20 |
| No-go entries per episode, full system with code routing | 0 | 0 |
| Planted error types caught by the checks | 94.9% | 94.4% |

The checks raised no false alarm on 120 clean plans.

![Bar chart of errors per plan falling from 8.8 for the naive baseline to 1.2 once the checker, per-vehicle repair and code routing are added](/fleetdeck/ladder.png)

Figure 3. Errors per plan as each part of the system is added.

![Two bar charts: missions completed out of 20, and no-go entries per episode, for the naive baseline and the full system on both harbours](/fleetdeck/exp1.png)

Figure 4. Missions completed and no-go entries per episode.

On a generated set of missions at 4 difficulty levels, gpt-oss 20B produced valid plans 94% of the time and Qwen3-Next 80B reached 100%. The fixed loop matched tool-calling agents while making far fewer model calls.

## Limits

Completion is low. 7 of 20 and 2 of 20 is not a system to hand to an operator. The checks cover what a plan does, not what the operator meant. Errors of intent, such as surveying the wrong area, were caught 0 times by design, which is the reason a person stays in the loop.

![Strip chart of planted error types: 11 caught by the static rules, more caught by rehearsal, and 6 intent types never checked](/fleetdeck/checker.png)

Figure 5. Which planted errors the checks catch.

Wording mattered more than it should. Rephrasing one mission changed success from 1 of 10 to 6 of 10. I built a human review trial but did not run it, so I have no data on how well people catch the remaining errors.

## How it was built

I designed the system, chose the checks and the experiments, and ran the evaluation. The code was written with coding agents under my direction.

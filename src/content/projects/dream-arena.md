---
title: Dream Arena
term: Fall 2026
description: A small video world model trained from scratch on my capstone data, used to run and score the capstone's X-VLA policy without the robot.
hero: /dream/closed-loop.mp4
heroAlt: Generated camera views of the robot arms moving over the board while the policy runs inside the world model.
thumb: /dream/arch-anim.mp4
thumbFit: contain
role: Sole author
with: COMP 765, McGill
stack: PyTorch, Cosmos tokenizer, diffusion transformer, X-VLA
course: COMP 765, McGill
order: 2
startDate: 2026-09-01
endDate: 2026-12-21
date: 2026-12-21
tags:
  - World Models
  - Diffusion Transformer
  - Flow Matching
  - VLA Models
  - PyTorch
  - Policy Evaluation
projectType:
  - Research
  - Course project
image: /dream/cover.png
coverImage: /dream/cover.png
galleryImages: []
video: /dream/closed-loop.mp4
github: ''
demo: https://ac-pate.github.io/Dream-Arena/
report: /reports/dream-arena.pdf
featured: true
status: completed
---
Dream Arena was my final project for McGill's COMP 765 (World Models for Robotic Decision Making and Control) in fall 2026. The question was whether a small world model, trained from scratch on one GPU, is good enough to evaluate a robot policy when the robot is not available.

That was my actual situation. The [MIMIC](/projects/mimic) robot's onboard computer burned out its CPU within a day of starting the project, so I could not run anything live. What I had was the capstone's recordings and its trained X-VLA policy.

In the clip above every frame is generated. The policy sees the generated images, outputs actions, and the model generates what happens next.

## Data

I rebuilt the dataset from the capstone recordings: 1,276 episodes, 10.5 hours, 569,577 steps at 15 Hz. Of these, 1,242 are teleoperated demonstrations and 34 are recordings of X-VLA running on the real robot. I held out all 34 policy recordings for testing, used 93 episodes for validation and 1,149 for training. Two problems had to be fixed first. Red and blue were swapped in the overhead videos of the teleoperated data, and some episodes had more frames than actions.

![Photo of the MIMIC robot at its task table beside a labeled CAD render of the same robot](/dream/robot.webp)

Figure 1. MIMIC, the robot the recordings came from.

## Model

The model takes the last 4 steps from 3 cameras, plus the robot's actions, and generates the next frames. Images go through NVIDIA's frozen Cosmos tokenizer. A diffusion transformer with 16 layers and about 174M parameters is trained with flow matching and samples in 8 steps. During training I add noise to the context frames, so that the model learns to work from its own imperfect outputs. It trained for 150,000 steps on a single A100 in about 2 days. The approach follows Ctrl-World, with about 75 times fewer episodes and a model about 9 times smaller.

![Architecture diagram: the past 4 steps pass through a tokenizer into a diffusion transformer, flow sampling produces the next frames, and the X-VLA policy closes the loop](/dream/arch-anim.mp4)

Figure 2. One dream step, and the policy in the loop (animated).

## Results

When I replay recorded actions from the held-out episodes, the model's predicted joint state stays within 0.026 of the real one after 20 s, against 0.75 for a baseline that holds the first frame.

![A real recording of the robot above the world model's replay of the same actions, three camera views each](/dream/real-vs-dream.mp4)

Figure 3. A real recording and the model's replay of the same actions.

Then I put the unmodified X-VLA policy in the loop for 30 dreamed trials of 60 s each.

| Stage | Dream, 30 trials | Real robot, 15 trials |
|---|---|---|
| Pick | 13 of 30 | 11 of 15 |
| Handover | 8 of 13 | 10 of 11 |
| Place | 4 of 8 | 5 of 10 |
| Full task | 4 of 30 | 5 of 15 |

The dream is pessimistic, but it loses trials at the same stages the real robot does.

![Bar charts of stage success on the real robot and in the dream, and of the added action error when one policy input is replaced by its generated version](/dream/stages.png)

Figure 4. Stage success, and how much each generated input shifts the policy's actions.

Context noise mattered most. With it set to 0 at test time, all 9 dreams collapsed within 4 to 11 s.

![A dream with context noise turned off: the generated views dissolve into coloured noise within seconds while the reference stays clean](/dream/no-context-noise.mp4)

Figure 5. With context noise turned off, the generated views in the top row dissolve within seconds.

## Limits

The dream changes what the policy does. Replacing only the left wrist camera with its generated version raised X-VLA's action error from 3.57 to 4.73. Part of that is the tokenizer alone: encoding and decoding real frames raised the error from 1.77 to 3.43. A 60 s dream takes about 4 minutes to generate. Success was judged by watching the videos, and 30 trials is a small sample.

## How it was built

The architecture, the training and evaluation pipeline and the experimental design are mine. AI tools helped with setting up data collection and analysis, and with wording. The report says so in its own section.

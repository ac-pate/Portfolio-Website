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
Dream Arena was my final project for McGill's COMP 765 (World Models for Robotic Decision Making and Control) in fall 2026. I trained a small world model from scratch on one GPU, using the recordings from the [MIMIC](/projects/mimic) robot, and used it to evaluate a robot policy without the robot. In the clip above every frame is generated: the policy sees the generated images, outputs actions, and the model generates what happens next.

**Everything else is on the [project site](https://ac-pate.github.io/Dream-Arena/): the method, the results and the videos.** The full writeup is in the [report](/reports/dream-arena.pdf).

![Architecture diagram: the past 4 steps pass through a tokenizer into a diffusion transformer, flow sampling produces the next frames, and the X-VLA policy closes the loop](/dream/arch-anim.mp4)

Figure 1. One dream step, and the policy in the loop.

During training I add noise to the frames the model is given as context, so that it learns to keep going from its own imperfect outputs. That turned out to matter more than anything else.

![A dream with context noise turned off: the generated views dissolve into coloured noise within seconds while the reference stays clean](/dream/no-context-noise.mp4)

Figure 2. With context noise turned off, the generated views in the top row dissolve within seconds.

More on the [project site](https://ac-pate.github.io/Dream-Arena/).

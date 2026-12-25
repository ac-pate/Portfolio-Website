---
title: First policies on an SO-101 arm
description: A summer spent on imitation learning, VLA models and the Hugging Face LeRobot tools, to understand how robots learn from human demonstration. It became the starting point for MIMIC.
heroAlt: ''
role: One of 2, no fixed roles
with: Personal project with a friend
stack: LeRobot, Hugging Face, PyTorch, ACT
order: 13
term: Summer 2025
startDate: 2025-05-18
endDate: 2025-07-26
projectType:
  - Personal
github: ''
demo: ''
featured: true
status: completed
image: /images/uploads/single-arm-auto-demo-1.gif
coverImage: /images/uploads/20250604_000350.jpg
galleryImages: []
thumb: /images/uploads/single-arm-auto-demo-1.gif
hero: /images/uploads/20250604_000350.jpg
tags:
  - LeRobot
  - Hugging Face
  - Imitation Learning
  - ACT
  - VLA
  - PyTorch
  - Computer Vision
  - Machine Learning
---
The day after Robowars 2025 ended, a friend and I started this project. There was no competition deadline and no course requirement. We wanted to understand how current robots learn from human demonstrations, and we spent the summer on imitation learning, vision-language-action (VLA) models and the tools that make them accessible.

![A small robot arm on a white table with a camera on a stand looking down at it](/images/uploads/20250604_000350.jpg)

Figure 1. The arm and the camera setup.

## What we did

We started with the Hugging Face platform as it is used for robotics: model cards, datasets and deployment workflows, and how the open-source community shares robotics research through it. Then we set up the LeRobot framework, worked through its data collection pipeline, and trained policies from our own demonstration data.

Along the way we studied the fundamentals: how imitation learning differs from reinforcement learning, what behavior cloning is and where it breaks down, and the Action Chunking Transformers (ACT) architecture. We also read up on VLA models, which combine vision, language and action in one policy, on the promise of general robot policies, and on where the field and its research stand.

We had no defined roles. We explored the same material, ran the same experiments and discussed what we found.

![The arm moving over a block on the table during an autonomous run](/images/uploads/single-arm-auto-demo-1.gif)

Figure 2. An autonomous run on the single arm.

## What came of it

The point was intuition, not a deliverable. By the end of the summer we knew how to collect demonstration data for robot learning, how transformer architectures are applied to robotics, what tools exist for researchers and hobbyists, and how far current systems are from general-purpose robots.

This project laid the foundation for [MIMIC](/projects/mimic), my capstone on two-armed manipulation with VLA models. A summer of exploration turned into a year-long research direction.

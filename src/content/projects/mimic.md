---
title: MIMIC capstone project
term: Fall 2025 to Winter 2026
description: A six-person capstone. We built a low-cost two-armed mobile robot, recorded our own demonstrations, and trained ACT, SmolVLA and X-VLA policies that run on it. We also revived a Kinova MOVO and built teleoperation arms for it.
hero: /mimic/hero.jpg
heroAlt: MIMIC and the Kinova MOVO side by side at a wooden table during the capstone demo, with a teammate at a laptop in the foreground.
thumb: /mimic/hero.jpg
role: Co-lead, team of 6
with: Dr. Krzysztof Skonieczny (Concordia), Dr. David Meger and Dr. Chris Yee Wong (McGill)
stack: LeRobot, PyTorch, ROS 2, ESP32
course: ENGR 490, Concordia
order: 1
startDate: 2025-09-01
endDate: 2026-04-17
date: 2025-09-01
projectType:
  - Research
  - Capstone
image: ''
coverImage: /mimic/hero.jpg
video: /hands/mimic-working.mp4
github: https://github.com/The-Mimic-Robotics
demo: https://the-mimic-robotics.github.io/
report: https://the-mimic-robotics.github.io/assets/mimic-capstone-final-report.pdf
featured: true
status: completed
galleryImages:
  - /images/uploads/20250827_191149.jpg
tags:
  - Imitation Learning
  - VLA Models
  - Bimanual Manipulation
  - LeRobot
  - Teleoperation
  - Mobile Robotics
  - ROS 2
  - ESP32
  - Robotics
---
MIMIC was my capstone project at Concordia (ENGR 490), done by a team of six from September 2025 to April 2026. We built a low-cost two-armed mobile robot, recorded our own demonstrations on it, and trained imitation learning policies that pick up a tic-tac-toe piece, hand it to the other arm and place it on the square named in the instruction. We also brought a Kinova MOVO at McGill's Mobile Robotics Lab back into working order and built our own arms to teleoperate it. We were supervised by Dr. Krzysztof Skonieczny at Concordia, and by Dr. David Meger and Dr. Chris Yee Wong at McGill.

**The robot, the data, the policies and the results are on the [project site](https://the-mimic-robotics.github.io/), and in full in the [final report](https://the-mimic-robotics.github.io/assets/mimic-capstone-final-report.pdf).** This page is about my side of it.

## How it started

MIMIC is a direct continuation of my summer of [first policies on an SO-101 arm](/projects/lerobot-intro-to-imitation-learning). The first thing we built, in August 2025, was the mecanum base.

We worked on two robots on purpose. Our own platform cost about $2,000, was always available and could take risks. The MOVO is worth more than $100,000, sat in a lab with scheduled time, and could not be risked. The team was two mechanical engineering students, three in electrical and computer engineering, and one in computer science.

![The mecanum base driving sideways and forward on the lab floor from an Xbox controller](/images/uploads/20250827_224916-1.gif)

Figure 1. The base that became MIMIC, on its first drive.

![Black poster titled How do robots learn human skills, with chalk-style drawings of MIMIC, the Axe4 controller and the MOVO, for a live demo at the Concordia EV Atrium on March 31st, 2026](/mimic/poster.jpg)

Figure 2. The poster for our live demo on 31 March 2026.

## My part

I co-led the team. I owned the base electronics and its ESP32 controller, power and onboard compute, and the training side: a training manager that queues runs across our machines and the cluster, the dataset merging that keeps each episode's instruction intact, and the evaluation runs. On the MOVO I wrote the Jacobian-based mapping that turns Cartesian teleoperation commands into joint velocities while holding selected joints still.

![The Kinova MOVO driven by a seated operator using two Axe4 teleoperation arms at the capstone demo](/hands/axe-teleop-movo.mp4)

Figure 3. Teleoperating the MOVO with our Axe4 arms at the demo.

![3D plot of the left and right teleoperation arms drawn as joint chains, with the commanded Cartesian velocity of each arm printed above](/mimic/axe-fk.png)

Figure 4. Checking the kinematics of the two teleoperation arms.

Not everything worked. Training policies on the MOVO was one of our objectives and we did not get to it. On our own robot the best policy completed the full task in 5 of 15 trials in a room it had never seen, and most of its failures were the right motion on the wrong square.

## After the capstone

The capstone grew into MISC Robotics, a startup I co-founded as CTO with two teammates. Concordia's [Innovation Fund](/activities/gcs-innovation-fund) backed it in December 2025, McGill became our first customer, and in May 2026 we won a $20,000 Judges' Award and the Most Innovative Award at the fund's Demo Day.

I also reused the capstone data and policy in [Dream Arena](/projects/dream-arena), a world model for testing the policy without the robot.

![The six of us standing behind the MOVO and MIMIC at the capstone demo](/mimic/team.jpg)

Figure 5. The team with both robots at the capstone demo.

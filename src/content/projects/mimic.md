---
title: MIMIC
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
MIMIC was my capstone project at Concordia (ENGR 490), done by a team of six from September 2025 to April 2026. We were supervised by Dr. Krzysztof Skonieczny at Concordia's Aerospace Robotics Lab, and by Dr. David Meger and Dr. Chris Yee Wong at McGill. We set out to train current imitation learning policies on a robot we built ourselves, and to bring a Kinova MOVO at McGill's Mobile Robotics Lab back into working order.

The task we trained for: pick up a tic-tac-toe piece with one arm, hand it to the other arm, and place it on the square named in the instruction.

## The robot

MIMIC has 2 SO-101 follower arms and 2 leader arms on a mecanum base, with an onboard PC (RTX 5070 Ti) and 4 cameras. One policy drives both arms and the base through a 15-dimensional action. The hardware cost CAD $5,397.67 in total. The onboard PC was $2,735.40 of that, so the robot without its computer cost about $2,500.

![CAD render of MIMIC with numbered callouts for the leader and follower arm pairs, the mecanum base, the camera system and the onboard PC](/mimic/platform.png)

Figure 1. The MIMIC platform: leader and follower arm pairs (1), mecanum base (2), camera system (3) and onboard PC (4).

![MIMIC beside a wooden table that holds the tic-tac-toe board, seen against a window](/mimic/workspace.jpg)

Figure 2. MIMIC at the task table.

## Data and training

We recorded 720 teleoperated episodes of the task at 15 Hz, 80 for each of the 9 squares. A vision-language-action (VLA) model takes camera images and a text instruction and outputs robot actions. We trained two of them, SmolVLA (about 1.28B parameters) and X-VLA (about 0.9B), along with ACT (about 50M), a smaller policy with no language input. Training ran on Concordia's SPEED cluster and on our own machines. On an A100 we could train X-VLA at batch size 40. A 24 GB card allowed 9 and a 12 GB card allowed 4.

![Diagram of the pipeline from teleoperation and episode recording, through training on the cluster, to inference on the onboard PC and the speech interface](/mimic/pipeline.png)

Figure 3. From teleoperation to onboard inference.

![Grid of nine camera frames showing the two wrist views and the top view during pick, handover and place](/mimic/task-views.jpg)

Figure 4. Pick, handover and place as the three policy cameras see them.

## Result on the real robot

We tested in a room the policies had never seen. ACT failed there and SmolVLA struggled. X-VLA was logged for 15 trials on 3 of the 9 squares.

| Stage | X-VLA, 15 trials in a new room |
|---|---|
| Pick | 11 of 15 |
| Handover | 10 of 11 |
| Place on the named square | 5 of 10 |
| Full task | 5 of 15 |

Most placing failures were the right motion on the wrong square. The weak point was following the instruction, not the manipulation. A speech interface and a vision-language model sit on top, so a person can play a game against the robot by talking to it.

![MIMIC picking up a piece, handing it to its other arm and placing it on the board](/hands/mimic-working.mp4)

Figure 5. X-VLA running the full task: pick, handover and place.

![X-VLA placing a piece on the board in a dark room lit by a flashlight](/hands/xvla-lowlight.mp4)

Figure 6. The same policy with the room lights off. It was never trained in this lighting.

## MOVO and Axe4

The MOVO is a two-armed mobile manipulator from Kinova. It runs on 3 computers: a Jetson AGX Orin and 2 NUCs, one on ROS 1 and one on ROS 2. We wrote a single start script, a homing routine and Cartesian control through MoveIt Servo. We also designed Axe4, a teleoperation arm that reads its own pose from forward kinematics and an IMU, at a parts cost of $123.00 per arm. We teleoperated the MOVO with it at the public demo on 31 March 2026.

Training policies on the MOVO was one of our objectives. We did not get to it.

![The Kinova MOVO driven by a seated operator using two Axe4 teleoperation arms at the capstone demo](/hands/axe-teleop-movo.mp4)

Figure 7. Teleoperating the MOVO with the Axe4 arms at the capstone demo.

![Render of the Axe4 teleoperation arm with numbered callouts](/mimic/axe.png)

Figure 8. Axe4, the teleoperation arm.

![3D plot of the left and right teleoperation arms drawn as joint chains, with the commanded Cartesian velocity of each arm printed above](/mimic/axe-fk.png)

Figure 11. Checking the forward kinematics and calibration of the two teleoperation arms: each arm is drawn from its joint readings, and the tool motion is turned into a Cartesian command.

## My part

I co-led the team. I owned the base electronics and its ESP32 controller, power and onboard compute, and the training side: a training manager that queues runs across our machines and the cluster, the dataset merging that keeps each episode's instruction intact, and the evaluation runs. On the MOVO I wrote the Jacobian-based mapping that turns Cartesian teleoperation commands into joint velocities while holding selected joints still.

![The six of us standing behind the MOVO and MIMIC at the capstone demo](/mimic/team.jpg)

Figure 9. The team with both robots at the capstone demo.

![Black poster titled How do robots learn human skills, with chalk-style drawings of MIMIC, the Axe4 controller and the MOVO, for a live demo at the Concordia EV Atrium on March 31st, 2026](/mimic/poster.jpg)

Figure 12. The poster for our live demo in the Concordia EV Atrium on 31 March 2026.

## How it started

MIMIC is a direct continuation of my summer of [first policies on an SO-101 arm](/projects/lerobot-intro-to-imitation-learning). The first thing we built in August 2025 was the mecanum base.

![The mecanum base driving sideways and forward on the lab floor from an Xbox controller](/images/uploads/20250827_224916-1.gif)

Figure 10. The base that became MIMIC, on its first drive.

We worked on two robots on purpose. Our own platform cost about $2,000, was always available and could take risks. The MOVO is worth more than $100,000, sat in a lab with scheduled time, and could not be risked. The low-cost platform mirrors the MOVO's architecture so that what we developed on one transfers to the other. The team was interdisciplinary: two mechanical engineering students, three in electrical and computer engineering, and one in computer science.

## After the capstone

The capstone grew into MISC Robotics, a startup I co-founded as CTO with two teammates, backed by Concordia's Innovation Fund with a first award of $10,000 in December 2025. McGill became our first customer, ordering robot arms for teaching. At the fund's Demo Day on 25 May 2026 we won the next seed round, a $20,000 Judges' Award, along with the Most Innovative Project award.

I also reused the capstone data and the X-VLA policy in [Dream Arena](/projects/dream-arena), a world model for testing the policy without the robot.

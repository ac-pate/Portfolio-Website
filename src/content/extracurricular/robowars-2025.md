---
title: Robowars 2025
description: I entered two sumo robots. One ran a state machine on a Teensy, the other ran YOLO on a Jetson with a depth camera.
heroAlt: A black sumo ring on a concrete floor with a black robot and a purple robot on it.
role: Solo entry, 2 robots
with: IEEE Concordia
stack: Teensy 4.0, VESC, Jetson Orin Nano, Intel RealSense, YOLO
term: Summer 2025
startDate: 2025-05-17
endDate: 2025-05-17
type: competition
location: Concordia University, Montreal
featured: true
link: ''
award: ''
image: /images/uploads/20250517_105750.jpg
coverImage: ''
galleryImages:
  - /robowars/shell.jpg
  - /robowars/internals.jpg
  - /robowars/wiring.jpg
thumb: /robowars/ring-all-robots.jpg
hero: /robowars/match-hero.mp4
tags:
  - Sumo
  - Autonomous
  - BLDC
  - Computer Vision
  - Embedded Systems
  - CAD
  - Robotics
gallery:
  - src: /robowars/more-melee.mp4
    caption: All the robots on one ring at once.
  - src: /robowars/more-mat.mp4
    caption: Two other robots on the ring with the red and blue mat.
  - src: /robowars/more-venue.mp4
    caption: A pan across the venue and the crowd around the rings.
---
Robowars is IEEE Concordia's annual autonomous sumo robot competition. After learning the basics with Black Copy in 2024, I came back with two robots.

[Black Copy Back with Vengeance](/projects/sumo-robot) is the sequel to my first robot. It has brushless motors on VESCs, Time-of-Flight sensors, a Teensy 4.0 microcontroller and a finite state machine.

[Definitely Overkill](/projects/definitely-overkill-robowars-2025) has a Jetson Orin Nano for compute, an Intel RealSense depth camera, YOLO-based opponent detection and point cloud processing for 3D awareness.

| Aspect | Back with Vengeance | Definitely Overkill |
| --- | --- | --- |
| Compute | Microcontroller (Teensy) | Edge AI (Jetson) |
| Sensing | ToF distance sensors | RGB-D camera + YOLO |
| Control | State machine | ML inference pipeline |

![A black box-shaped robot and a purple robot start on opposite sides of a black sumo ring and drive at each other, with spectators standing behind a barrier](/robowars/more-round.mp4)

Figure 1. Back with Vengeance, in black, and a purple opponent at the start of another round.

![A black robot with BLACK COPY lettering on its lid in the foreground of a sumo ring, facing a yellow robot on the far edge](/robowars/faceoff.jpg)

Figure 2. Back with Vengeance facing a yellow opponent across the ring.

Both robots competed and performed well. They were two stages of my learning: one refined the traditional approach, and the other explored what is possible with modern AI hardware. Building them in parallel showed me the tradeoffs between classical embedded control and a learned perception pipeline at first hand. Running two builds at once was also more than I could handle well.

![About a dozen sumo robots of different shapes and colours sitting on one ring with red and blue floor tiles around it](/robowars/ring-all-robots.jpg)

Figure 3. About a dozen robots on one ring.

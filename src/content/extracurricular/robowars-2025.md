---
title: Robowars 2025
description: I entered two sumo robots. One ran a state machine on a Teensy, the other ran YOLO on a Jetson with a depth camera.
heroAlt: The black sumo ring at Robowars 2025 seen from above, with two robots on it and spectators behind a barrier.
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
galleryImages: []
thumb: /images/uploads/20250517_105750.jpg
hero: /images/uploads/20250517_105750.jpg
tags:
  - Sumo
  - Autonomous
  - BLDC
  - Computer Vision
  - Embedded Systems
  - CAD
  - Robotics
---
Robowars is IEEE Concordia's annual autonomous sumo robot competition. After learning the basics with Black Copy in 2024, I came back with two robots.

[Black Copy Back with Vengeance](/projects/sumo-robot) is the sequel to my first robot. It has brushless motors on VESCs, Time-of-Flight sensors, a Teensy 4.0 microcontroller and a finite state machine.

[Definitely Overkill](/projects/definitely-overkill-robowars-2025) has a Jetson Orin Nano for compute, an Intel RealSense depth camera, YOLO-based opponent detection and point cloud processing for 3D awareness.

| Aspect | Back with Vengeance | Definitely Overkill |
| --- | --- | --- |
| Compute | Microcontroller (Teensy) | Edge AI (Jetson) |
| Sensing | ToF distance sensors | RGB-D camera + YOLO |
| Control | State machine | ML inference pipeline |

Both robots competed and performed well. They were two stages of my learning: one refined the traditional approach, and the other explored what is possible with modern AI hardware. Building them in parallel showed me the tradeoffs between classical embedded control and a learned perception pipeline at first hand. Running two builds at once was also more than I could handle well.

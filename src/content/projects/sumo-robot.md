---
title: Black Copy Back with Vengeance, Robowars 2025
description: The sequel to my first **sumo robot**, rebuilt with brushless motors on VESCs, a Teensy 4.0, Time-of-Flight sensors and a finite state machine.
heroAlt: ''
role: Solo build
with: IEEE Concordia Robowars
stack: Teensy 4.0, VESC, embedded C++, Time-of-Flight sensors, Fusion 360
order: 15
term: Winter 2025
startDate: 2024-11-01
endDate: 2025-05-17
projectType:
  - Personal
  - Competition
github: ''
demo: ''
featured: true
status: completed
date: 2025-02-01
image: /images/uploads/screenshot-2025-02-20-090218.png
coverImage: ''
galleryImages:
  - /robowars/shell.jpg
  - /robowars/internals.jpg
  - /robowars/wiring.jpg
  - /robowars/faceoff.jpg
thumb: /images/uploads/screenshot-2025-02-20-090218.png
hero: /images/uploads/screenshot-2025-02-20-090218.png
tags:
  - Teensy 4.0
  - VESC
  - Brushless Motors
  - Time of Flight
  - State Machine
  - Embedded C++
  - CAD
  - Advanced 3D Printing
---
After learning the basics on my first sumo robot, I rebuilt Black Copy from the ground up and upgraded every subsystem. It was one of two robots I entered in Robowars 2025. Definitely Overkill went the computer vision route. This one was about clean state machine logic, responsive sensors and brushless power.

| Component | V1 (2024) | V2 (2025) |
| --- | --- | --- |
| Motors | Brushed DC | Brushless with VESCs |
| Sensors | Analog IR | Digital Time-of-Flight |
| Controller | Arduino | Teensy 4.0 |
| Code | Ad-hoc logic | Finite State Machine |
| Power | 3S 12 V LiPos | 6S 24 V LiPo with proper fusing |

## What I built

I refined the CAD in Fusion 360 for better weight distribution and a low centre of gravity, and printed the chassis to tighter tolerances than the first one.

The motors are brushless, driven by VESC speed controllers. Time-of-Flight sensors measure the distance to the opponent, and a Teensy 4.0 gives faster processing and better I/O than the Arduino it replaced. Power comes from a 6S LiPo with proper fusing and power distribution.

![A black open-topped robot with exposed wiring and a white battery drives around a practice sumo ring](/robowars/practice-ring.mp4)

Figure 1. The robot driving on a practice ring with its lid off.

The code is embedded C++ built around a finite state machine, which keeps the behaviour predictable and the code easy to debug. The sensor readings are fused to detect and track the opponent. The parts talk over UART, SPI and I2C.

![CAD view of the drivetrain: two brushless motors geared to the wheels on a perforated base plate](/images/uploads/screenshot-2025-02-20-090218.png)

Figure 2. The drivetrain in CAD.

## What it taught me

I learned brushless motor control on this robot: VESC configuration, sensorless and sensored FOC operation, and current limits. I also learned LiPo battery management, fusing and safe discharge rates, and how much better a project gets when it is rebuilt with the lessons of the first attempt.

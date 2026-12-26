---
title: Autonomous hovercraft
description: An autonomous hovercraft for the ENGR 290 class competition, built by a team of six that I led. A coordinator kept the craft for his office shelf.
role: Team lead, team of 6
with: ENGR 290, Concordia
stack: C, Arduino, IMU, ultrasonic sensors, 3D printing
course: ENGR 290, Concordia
order: 20
term: Winter 2024
startDate: 2024-01-22
endDate: 2024-05-01
projectType:
  - Academic
github: ''
demo: ''
featured: false
status: completed
date: 2024-01-01
image: /images/uploads/screenshot_20241011_143625_gallery.jpg
coverImage: /hovercraft/cover-labelled.jpg
galleryImages:
  - /images/uploads/screenshot-2024-04-14-012848.png
  - /images/uploads/20240325_191222.jpg
thumb: /hovercraft/hovercraft-thumb.mp4
hero: /hovercraft/cover-labelled.jpg
heroAlt: "Labelled CAD model of the hovercraft on its black foam board base: the single fan, the 3D printed splitter that sends 50% of the air to thrust and 50% to lift, the one ultrasonic sensor at the front, and the 3D printed electronics case holding the controller and two LiPo batteries"
tags:
  - C
  - Arduino
  - IMU
  - Ultrasonic Sensors
  - CAD
  - "3D Printing"
  - GitHub
---
ENGR 290 is the first introduction to robotics for engineering students at Concordia: microcontrollers, electronics, programming and mechanical design in one team project. The project: an autonomous hovercraft that gets through a walled course. It ran in the same term as Robowars 2024, so I came in with a head start from building Black Copy.

## What I built

I led a team of six. I did the complete mechanical design and CAD, the 3D printing, and the electronics integration and wiring. I also coordinated the team and set up our Git workflow. A teammate focused on the software.

The chassis is fully 3D printed, in black, with single-layer-thick walls to keep the weight down, because a hovercraft has to be light. It went through several prototype iterations, and I kept the cable management and mounting clean.

The controller is an Arduino programmed in C. Ultrasonic sensors measure distance and an IMU gives orientation. DC motors provide thrust and steering. Navigation is reactive wall avoidance: the ultrasonic sensors check front, left and right, and the craft goes wherever there is the most clearance.

## Result

We missed the podium because of design flaws: the craft was a bit too large.

Several people called it the best-looking hovercraft in the competition. One of the competition coordinators liked the design enough to take the hovercraft and keep it on his office shelf. It was not a prize.

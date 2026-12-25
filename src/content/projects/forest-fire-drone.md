---
title: Hovering drone
description: An IEEE Concordia drone that began as a competition entry and ended as an autonomous hovering platform. We learned ArduPilot, optical flow and PID tuning on the way.
heroAlt: Two students holding the drone and its controller at an outdoor booth on campus.
role: One of 2 main builders, team of 4
with: IEEE Concordia
stack: ArduPilot, optical flow sensor, PID tuning
order: 19
term: Summer 2024
startDate: 2024-05-01
endDate: 2024-11-30
tags:
  - Drone
  - ArduPilot
  - Optical Flow
  - PID Control
  - Autonomous Systems
projectType:
  - Personal
  - IEEE Concordia
github: ''
demo: ''
featured: true
status: completed
date: 2024-07-01
image: /images/uploads/20241001_221609.jpg
coverImage: /images/uploads/img_9980.jpg
galleryImages:
  - /images/uploads/20240801_161751.jpg
  - /images/uploads/20240801_162018.jpg
  - /images/uploads/20240824_094925.jpg
  - /images/uploads/20240922_065409.jpg
  - /images/uploads/20240922_065554.jpg
  - /images/uploads/20250208_160918.jpg
thumb: /images/uploads/20241001_221609.jpg
hero: /images/uploads/img_9980.jpg
---
This project started as an entry for the NARC UAV competition: a forest fire prevention drone with autonomous mission planning. To compete we needed drone licenses, competition applications and funding to send a team to Ontario. None of that came through, so we cut the scope to something we could finish: a stable platform that hovers on its own.

| Original goal | Final deliverable |
| --- | --- |
| Forest fire detection | Autonomous hover mode |
| GPS mission planning | Optical flow altitude hold |
| Human following | Stable flight platform |
| Competition entry | Learning experience |

## What we built

When hover mode is engaged the drone holds position with no pilot input, like a helicopter. An optical flow sensor measures ground velocity for the position hold, which is how a drone can fly indoors without GPS. The flight controller runs ArduPilot firmware. We filtered the sensor readings to get a reliable altitude estimate and spent hours tuning the PID parameters until the flight was stable.

Human following was the advanced goal: a camera-based system where the drone follows a person like a dog. We had the concept but not the compute hardware or the remaining capacity, so it was not built.

The team was officially 4 people. Realistically it was 2 full-time contributors, me and a friend. The others helped briefly, and the two of us did the bulk of the build, the tuning and the testing.

## Result

We did not compete and we did not build a fire-detection drone. We built something that flies and hovers autonomously. I came away knowing ArduPilot configuration, PID tuning and sensor integration, and knowing that licenses, funding and logistics decide a competition entry as much as the engineering does.

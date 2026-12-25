---
title: Extended Kalman filter for IMU and GNSS fusion
description: An Extended Kalman Filter that fuses IMU and GNSS data to estimate vehicle position. Course project for ELEC 473, Autonomy for Mobile Robots.
heroAlt: Animated trajectory plots comparing the path from inertial data alone with the path from the Kalman filter.
role: Individual project
with: ELEC 473 Autonomy for Mobile Robots, Concordia
stack: MATLAB
course: ELEC 473, Concordia
order: 11
term: Fall 2025
startDate: 2025-10-01
endDate: 2025-12-01
tags:
  - Kalman Filter
  - Sensor Fusion
  - MATLAB
  - IMU
  - GNSS
  - State Estimation
projectType:
  - Academic
github: ''
demo: ''
featured: true
status: completed
report: /reports/ekf-sensor-fusion-r.pdf
date: 2024-09-01
image: /images/uploads/animation_pipeline_inspection.gif
coverImage: /images/uploads/animation_ins_vs_kalman_a2qvr9.gif
galleryImages: []
thumb: /images/uploads/animation_ins_vs_kalman_a2qvr9.gif
hero: /images/uploads/animation_ins_vs_kalman_a2qvr9.gif
---
This was the course project for Autonomy for Mobile Robots (ELEC 473). I implemented an Extended Kalman Filter for sensor fusion, which means combining several noisy sensors into one better estimate.

The first part was trajectory extraction. I extracted the vehicle trajectory from raw IMU/INS data, computed the motion parameters and reconstructed the path.

The second part was the filter. I wrote the Extended Kalman Filter myself, fused the IMU and GNSS measurements, and handled sensor noise and the propagation of uncertainty to get a real-time position estimate.

![Animated 3D plot of the trajectories of two pipeline inspection vehicles, one at 16 m and one at ground level](/ekf/pipeline.gif)

Figure 1. The two pipeline inspection vehicles whose trajectories I reconstructed, at 3 times speed.



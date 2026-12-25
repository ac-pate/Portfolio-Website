---
title: State feedback control of a torsional plant
description: State-feedback controllers and observers for a 2-DOF torsional apparatus that simulates satellite docking. ELEC 481 course project in modern control theory.
heroAlt: ''
role: ''
with: ELEC 481 Linear Systems, Concordia
stack: MATLAB, Simulink
course: ELEC 481, Concordia
order: 12
term: Fall 2025
startDate: 2025-09-22
endDate: 2025-12-15
tags:
  - MATLAB
  - Simulink
  - Control Systems
  - State-Space
  - Observer Design
  - PID
projectType:
  - Academic
github: ''
demo: ''
report: /reports/linear-systems-controller.pdf
featured: false
status: completed
date: 2025-09-01
image: /images/uploads/lab_ecp_equipment_girzoj.jpg
coverImage: /images/uploads/q8_3_pid_noise_comparison_pscxfq.png
galleryImages: []
thumb: /images/uploads/lab_ecp_equipment_girzoj.jpg
hero: /images/uploads/q8_3_pid_noise_comparison_pscxfq.png
---
This was the course project for ELEC 481 (Linear Systems), on control design with state-space methods.

## The plant

The plant is a laboratory apparatus with two rotating discs connected by a flexible shaft, which gives it 2 degrees of freedom. Its oscillations and coupling stand in for satellite docking, specifically the torsional stress applied when two spacecraft modules connect. In that setting over-aggressive control causes oscillations and an under-damped response causes structural stress, so the tuning matters.

![The torsional apparatus on a lab bench: a tall frame holding the discs, beside its control computer](/images/uploads/lab_ecp_equipment_girzoj.jpg)

Figure 1. The torsional apparatus in the lab.

## Controllers

The project went through four designs.

The PID controller was the baseline: proportional, integral and derivative gains tuned for acceptable performance.

The state feedback controller uses full state feedback with pole placement. It responds faster and damps better than PID, but it needs every state to be measurable.

The full-order observer estimates all the states from limited measurements. Combined with state feedback, it allows control from the output alone.

The reduced-order observer estimates only the unmeasured states. It computes faster and gives the same control performance.

System modeling, controller design and analysis were done in MATLAB, with Simulink for real-time simulation and visualization.

![Four plots of the PID controller's response to a small step, with and without measurement noise](/images/uploads/q8_3_pid_noise_comparison_pscxfq.png)

Figure 2. The PID controller with measurement noise.

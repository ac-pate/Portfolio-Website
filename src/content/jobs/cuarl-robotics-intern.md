---
title: Research intern, then research assistant
company: Concordia University Aerospace Robotics Lab (CUARL)
location: Montreal, QC
startDate: 2025-05-01
endDate: 2026-09-04
description: Teleoperation, onboard pose tracking and a wheel sinkage measurement tool for CRAWLR, a wheel-legged rover built to study locomotion in soft planetary soil.
hero: /images/uploads/20250806_180732-1.gif
heroAlt: Me crouching beside the CRAWLR rover on the lab floor while it moves under teleoperation.
thumb: /images/uploads/20250806_180732-1.gif
role: Research intern, then research assistant
with: Dr. Krzysztof Skonieczny
stack: ROS 2, ros2_control, MoveIt 2, Gazebo, ZED SDK, OpenCV
technologies:
  - ROS 2
  - Python
  - C++
  - CAN Bus
  - Gazebo
  - ZED SDK
  - ArUco
  - Xacro
  - Docker
  - OpenCV
type: research
image: /images/uploads/20250806_180732-1.gif
coverImage: ''
galleryImages:
  - /images/uploads/20250827_191149.jpg
featured: true
term: Summer 2025 to Summer 2026
---
CRAWLR (Concordia Robotic Articulated Wheel-Legged Rover) is a rover at Concordia's Aerospace Robotics Lab, built to study ways of moving through soft soil where ordinary wheels sink. It has 16 actuators. I joined Dr. Krzysztof Skonieczny's lab as an intern in May 2025, stayed on part time through the fall, and came back for a research assistant contract in August 2026.

## Control stack and teleoperation

I integrated ros2_control and ros2_controllers with a Virtual CAN workflow using ros2_canopen. With the motor drivers simulated in Gazebo over Virtual CAN, the same control stack can be tested without the physical rover. I learned trajectory planning and execution with MoveIt 2 on a simulated robot arm first, then used that to add a motion planning pipeline to the rover simulation.

When I started, the hardware existed but nobody could drive it remotely. I built the first Xbox joystick teleoperation package for the rover. Joy messages become Twist commands, a diff-drive and skid-steer solver turns those into wheel commands as a Float64MultiArray, and those go out over CAN. I validated it in Gazebo and on the hardware.

![Desktop screenshot of the rover model in simulation next to terminal windows running the control stack](/images/uploads/screenshot_2025-06-12_173712_vbkktl.png)

Figure 1. The rover in simulation with the control stack running.

## Onboard pose tracking

A closed-loop controller in the lab needed the rover's pose as feedback. My first approach used ArUco markers and an offboard camera. It reached 13.2 Hz, which was too slow, so I replaced it with visual-inertial tracking from a ZED 2i stereo camera, running in a Docker container on the rover's Jetson AGX Xavier. The pose is sent as ROS 2 messages over the network to a Simulink controller.

Measured on 20 recordings in October 2025, the pose arrives at about 24 Hz, position noise is 0.1 to 0.8 mm per axis with the rover standing still, and drift is at most 3 mm over 7 minutes. I did not measure accuracy against a ground-truth system, so these numbers say how steady the estimate is, not how accurate.

## Wheel sinkage from video

Soil experiments need to know how deep each wheel sinks, and this was being read off by hand. During a research assistant contract from 17 August to 4 September 2026 I built a vision tool for it. It finds the wheel centres from coloured markers in side-view video and fits the soil surface with RANSAC, a line fit that ignores outliers. It writes the sinkage of each wheel for every frame to a CSV, with an overlay video for checking. It is a prototype and has not been validated against manual measurements.

---
title: 6-axis robotic arm
description: A modular, 3D-printed 6-axis arm built around a cycloidal actuator we designed, run on ROS 2 with Gazebo, MoveIt 2 and our own URDFs and controller interfaces.
hero: /images/uploads/imrasage.png
heroAlt: Render of the blue and black 6-axis arm on its round base.
thumb: /images/uploads/imrasage.png
role: Project lead, team of 6
with: IEEE Concordia
stack: ROS 2, MoveIt 2, Gazebo, ESP32, Jetson Nano, MediaPipe
order: 17
term: Summer 2024
startDate: 2024-07-25
endDate: 2025-04-01
tags:
  - ROS 2
  - Python
  - Inverse Kinematics
  - Computer Vision
  - Jetson Nano
  - 3D Printing
projectType:
  - IEEE Concordia
image: /images/uploads/imrasage.png
coverImage: ''
github: ''
demo: ''
featured: false
status: completed
date: 2024-06-01
---
I led a team of 6 IEEE Concordia students building a 3D-printed 6-axis arm around a cycloidal actuator we designed. A cycloidal actuator is a compact gear reduction that gives high torque for its size. The team came from mechanical, electrical and software engineering.

## What we built

The arm is modular and fully 3D printed. Every joint sits on one CAN bus, so the whole arm is controlled over a single serial line. An ESP32 is the main hardware controller and runs a closed-loop controller for each joint. A Jetson Nano is the solver and the development machine.

The software runs on ROS 2, with Gazebo for simulation and MoveIt 2 for planning, on top of our own URDFs and controller interfaces. An inverse kinematics solver retraces paths in 3D space, and a separate routine aligns the end effector. For vision, MediaPipe object detection runs on the Jetson Nano.

![CAD view of one arm joint with the housing cut away to show the parts inside](/images/uploads/new.png)

Figure 1. One joint in CAD, with the housing cut away.

## My part

I was the project lead. I assigned the tasks and tracked the deliverables, set up ROS 2 and made the architecture decisions, integrated the vision and control systems, and mentored the team in robotics software.

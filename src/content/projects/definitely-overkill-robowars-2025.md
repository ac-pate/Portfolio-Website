---
title: Definitely Overkill, Robowars 2025
description: A 3 kg **sumo robot** carrying a Jetson Orin Nano, an Intel RealSense depth camera, YOLO inference and brushless motors. I built it for fun as my second entry in Robowars 2025.
heroAlt: A monitor showing the robot's camera view with a detection box around a yellow opponent robot, next to the matching depth map.
role: Solo build
with: IEEE Concordia Robowars
stack: Jetson Orin Nano, Intel RealSense, YOLO, OpenCV, ROS, Foxglove
order: 14
term: Winter 2025
startDate: 2025-01-01
endDate: 2025-05-17
projectType:
  - Personal
  - Competition
github: https://github.com/ac-pate/Definitely-Overkill---Robowars-2025
demo: ''
featured: true
status: completed
image: /images/uploads/screenshot_2025-10-22_032938_zak7ne.png
coverImage: /images/uploads/20250517_010628.jpg
galleryImages: []
thumb: /images/uploads/screenshot_2025-10-22_032938_zak7ne.png
hero: /images/uploads/20250517_010628.jpg
tags:
  - Jetson Orin Nano
  - Intel RealSense
  - YOLO
  - Point Cloud
  - Brushless Motors
  - Foxglove
  - Robotics
  - OpenCV
  - Embedded Systems
  - CAD
  - "3D Printing"
  - ROS
---
Most sumo robots run on a microcontroller with IR sensors. I brought a Jetson Orin Nano, an Intel RealSense depth camera and YOLO object detection to a 3 kg sumo fight. It was my second entry in Robowars 2025, alongside Back with Vengeance. None of it was necessary. I built it for fun, to see what happens when modern AI hardware meets a classic robotics problem.

| What most sumo bots use | What I used |
| --- | --- |
| Arduino/STM32 | Jetson Orin Nano |
| IR distance sensors | Intel RealSense D400 depth camera |
| Basic threshold logic | YOLO object detection |
| Brushed DC motors | Brushless with embedded controllers |

## What I built

The RealSense D400 streams RGB and depth. OpenCV preprocesses the images, a YOLO model I trained for this one use detects the opponent on the Jetson GPU in real time, and point cloud analysis of the depth data gives the opponent's distance and position. Analog boundary sensors tell the robot where the ring ends.

![A monitor showing a camera image of a room beside a colour-coded depth map with a green line and a distance readout in metres](/robowars/depth-screen.mp4)

Figure 1. The colour image and the depth map side by side on a monitor.

An embedded microcontroller sits between the Jetson's commands and the motor drivers. The motors are brushless, chosen for their torque-to-weight ratio. I designed the chassis in CAD to fit the camera, the Jetson and the motors inside the weight limit, 3D printed it, and routed the sensor cables cleanly.

Most of the work was integration: setting up the Jetson for real-time inference with CUDA, managing its heat, pulling depth maps out of the RealSense SDK, and getting GPU inference, depth processing and motor control to run together within the latency budget. I used Foxglove and ROS tools to monitor and debug the robot remotely.

![CAD model of Definitely Overkill with the depth camera at the front, a wheel behind a transparent side panel and the robot's name on the top plate](/images/uploads/screenshot_2025-10-22_032938_zak7ne.png)

Figure 2. The chassis in CAD.

## Result

Definitely Overkill competed at Robowars 2025 alongside Back with Vengeance. It connected my embedded systems background with modern AI, which is the combination I have worked on since.

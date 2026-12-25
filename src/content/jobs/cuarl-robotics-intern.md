---
title: Research intern, then research assistant
company: Concordia University Aerospace Robotics Lab (CUARL)
location: Montreal, QC
startDate: 2025-05-01
endDate: 2026-09-04
description: Teleoperation, onboard pose tracking, a wheel sinkage tool and a reinforcement learning simulation for CRAWLR, a wheel-legged rover built to study locomotion in soft planetary soil.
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
CRAWLR (Concordia Robotic Articulated Wheel-Legged Rover) is a rover at Concordia's Aerospace Robotics Lab, built to study ways of moving through soft soil where ordinary wheels sink. It has 16 actuators. I joined Dr. Krzysztof Skonieczny's lab as an intern in May 2025, stayed on part time through the fall, came back for a research assistant contract in August 2026, and have kept working on the rover since.

![Animated render of the rover on Mars-like terrain: the camera orbits and rises to a top view while the 12 leg joints and 4 wheels are highlighted](/crawlr/meet.mp4)

Figure 1. CRAWLR: 4 legs with 3 revolute joints each, and 16 motors. A render from the video I made for the lab's manuscript.

## Control stack and teleoperation

I integrated ros2_control and ros2_controllers with a Virtual CAN workflow using ros2_canopen. With the motor drivers simulated in Gazebo over Virtual CAN, the same control stack can be tested without the physical rover. I learned trajectory planning and execution with MoveIt 2 on a simulated robot arm first, then used that to add a motion planning pipeline to the rover simulation.

When I started, the hardware existed but nobody could drive it remotely. I built the first Xbox joystick teleoperation package for the rover. Joy messages become Twist commands, a diff-drive and skid-steer solver turns those into wheel commands as a Float64MultiArray, and those go out over CAN. I validated it in Gazebo and on the hardware.

![Desktop screenshot of the rover model in simulation next to terminal windows running the control stack](/images/uploads/screenshot_2025-06-12_173712_vbkktl.png)

Figure 2. The rover in simulation with the control stack running.

## Onboard pose tracking

Wheels slip in soft soil. Inching is a gait where the rover anchors one pair of wheels and pushes or pulls the other pair with its legs, and a researcher's closed-loop inching controller needed the rover's pose as feedback.

![Animated side view of the simulated rover doing one push and one pull, with rings marking the anchored pair of wheels](/crawlr/inching.mp4)

Figure 3. One inching cycle, rendered in simulation.

 My first approach used ArUco markers and an offboard camera. It reached 13.2 Hz, which was too slow, so I replaced it with visual-inertial tracking from a ZED 2i stereo camera, running in a Docker container on the rover's Jetson AGX Xavier. The pose is sent as ROS 2 messages over the network to a Simulink controller.

Measured on 20 recordings in October 2025, the pose arrives at about 24 Hz, position noise is 0.1 to 0.8 mm per axis with the rover standing still, and drift is at most 3 mm over 7 minutes. I did not measure accuracy against a ground-truth system, so these numbers say how steady the estimate is, not how accurate. The system is now part of the rover and is used in the experiments run on it, and I am a co-author on the resulting journal manuscript, which is under review.

## Wheel sinkage from video

Soil experiments need to know how deep each wheel sinks, and this was being read off by hand. During a research assistant contract from 17 August to 4 September 2026 I built a vision tool for it. It finds the wheel centres from coloured markers in side-view video and fits the soil surface with RANSAC, a line fit that ignores outliers. It writes the sinkage of each wheel for every frame to a CSV, with an overlay video for checking. It produced the sinkage measurements for the lab's inching experiments, and in September 2026 I ran it on new slope and flat-ground test videos. It has not been validated against manual measurements yet.

## Reinforcement learning in simulation

In December 2026 I started on learned locomotion for the rover. I built a model of CRAWLR in MuJoCo and ported it to Isaac Lab, including the passive bogie differential that lets the wheels follow uneven ground.

![Render of 144 simulated rovers dropping onto flat ground and driving while the camera rises](/crawlr/rl-spawn.mp4)

Figure 4. 144 copies of the rover in parallel during a policy rollout.

A wheeled driving policy trained with PPO in 18.5 minutes, on 4096 parallel rovers and 147.5 million steps, and it outputs all 16 motor commands at 50 Hz. A second PPO policy learned the inching gait: it advances 0.291 m per cycle on flat ground, against 0.299 m for the scripted gait it was trained to follow, and it stalls on a 10 degree ramp.

![Render of a rover wheel climbing a rock while the bogie pivots, with a plot of the bogie angle](/crawlr/bogie.mp4)

Figure 5. The passive bogie differential in simulation.

All of this is on rigid ground with placeholder physical parameters. On rigid ground the simulated rover climbs 10 degrees easily while the real one nearly fails on sand, so the simulation needs a soil model before its results mean anything for the real rover. I am building and comparing fast sand models for that now, and there are no results from it yet.

## The manuscript video

In December 2026 I made the supplemental video for the lab's manuscript on the inching controller. The rendering, compositing, narration and captions are mine, and the experiment footage and data are the first author's. Figures 1 and 3 on this page are from it.

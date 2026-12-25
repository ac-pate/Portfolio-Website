---
title: Research intern, then research assistant
company: Concordia University Aerospace Robotics Lab (CUARL)
location: Montreal, QC
startDate: 2025-05-01
endDate: 2026-09-04
description: Teleoperation, onboard pose tracking, a wheel sinkage tool and a reinforcement learning simulation for CRAWLR, a wheel-legged rover built to study locomotion in soft planetary soil.
role: Research intern, then research assistant
with: Dr. Krzysztof Skonieczny
stack: ROS 2, ros2_control, MoveIt 2, Gazebo, ZED SDK, OpenCV
type: research
featured: true
term: Summer 2025 to Summer 2026
image: /images/uploads/20250806_180732-1.gif
coverImage: /images/uploads/screenshot_2025-06-12_173712_vbkktl.png
galleryImages: []
thumb: /crawlr/floor-close.mp4
hero: /crawlr/twin.mp4
heroAlt: The real rover on the lab floor beside the simulated rover on sand, making the same leg motions together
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
  - ROS2
---
CRAWLR (Concordia Robotic Articulated Wheel-Legged Rover) is a rover at Concordia's Aerospace Robotics Lab, built to study ways of moving through soft soil where ordinary wheels sink. It has 16 actuators. I joined Dr. Krzysztof Skonieczny's lab as an intern in May 2025, stayed on part time through the fall, came back for a research assistant contract in August 2026, and have kept working on the rover since. The first summer is written up in my [ENGR 412 honours research report](/media/reports-crawlr-engr412.pdf).

![Animated render of the rover on Mars-like terrain, with the camera moving around it](/crawlr/orbit.mp4)

Figure 1. CRAWLR has 4 legs with 3 revolute joints each, and a wheel at the end of every leg: 16 motors in all. This is a render of my simulation model.

The cover shows the simulated rover replaying a recording of the real one. The work is listed below, most recent first.

![Wide fixed-camera view of the rover crossing a hall by repeatedly extending and retracting its legs](/crawlr/floor-wide.mp4)

Figure 2. Inching across the hall, sped up 12 times.

![The real rover on a concrete floor, seen from close up, stretching its legs out and pulling them back in to move forward](/crawlr/floor-close.mp4)

Figure 3. The real rover inching on a concrete floor, sped up 5 times.


## Reinforcement learning in simulation

December 2026 to now

In December 2026 I started on learned locomotion for the rover. I built a model of CRAWLR in MuJoCo and ported it to Isaac Lab, including the passive bogie differential that lets the wheels follow uneven ground.

![A phone recording of a monitor showing an early colour-coded model of the rover standing on a grid in the simulator](/crawlr/sim-monitor.mp4)

Figure 4. An early version of the model in the simulator, filmed off the monitor.

![Simulated rover inching across sand-coloured ground scattered with pebbles and up a ramp](/crawlr/mujoco.mp4)

Figure 5. The MuJoCo model inching over sand, pebbles and a 10 degree ramp with a scripted gait, sped up.

![Render of 144 simulated rovers driving on sand-coloured ground while the camera rises](/crawlr/swarm.mp4)

Figure 6. 144 copies of the rover in parallel during a policy rollout.

A wheeled driving policy trained with PPO in 18.5 minutes, on 4096 parallel rovers and 147.5 million steps, and it outputs all 16 motor commands at 50 Hz. A second PPO policy learned the inching gait: it advances 0.291 m per cycle on flat ground, against 0.299 m for the scripted gait it was trained to follow, and it stalls on a 10 degree ramp.

All of this is on rigid ground with placeholder physical parameters. On rigid ground the simulated rover climbs 10 degrees easily while the real one nearly fails on sand, so the simulation needs a soil model before its results mean anything for the real rover. I am building and comparing fast sand models for that now, and there are no results from it yet.

## The manuscript video

December 2026

In December 2026 I made the supplemental video for the lab's manuscript on the inching controller. The rendering, compositing, narration and captions are mine, and the experiment footage and data are the first author's.

## Wheel sinkage from video

August to September 2026

Soil experiments need to know how deep each wheel sinks, and this was being read off by hand. During a research assistant contract from 17 August to 4 September 2026 I built a vision tool for it. It finds the wheel centres from coloured markers in side-view video and fits the soil surface with RANSAC, a line fit that ignores outliers. It writes the sinkage of each wheel for every frame to a CSV, with an overlay video for checking. It produced the sinkage measurements for the lab's inching experiments, and in September 2026 I ran it on new slope and flat-ground test videos. It has not been validated against manual measurements yet.

![Side view through the glass wall of a tilted sand bed while the rover inches up it, with circles drawn on the front and rear wheels, a line on the soil surface and a readout of displacement and sinkage](/crawlr/sinkage-overlay.mp4)

Figure 7. The overlay video from a run on the tilted sand bed, sped up 6 times. The circles are the detected wheels and the green line is the fitted soil surface.

![One frame of the overlay on the flat sand bed, with both wheels circled and the soil line drawn](/crawlr/sinkage-flat.webp)

Figure 8. A frame from a flat run.

![Close-up of one wheel with the fitted circle, its centre and the soil line](/crawlr/sinkage-wheel.webp)

Figure 9. Sinkage is the wheel radius minus the distance from the wheel centre to the soil line.

![CAD model of the rover wheel with a measurement panel showing its diameter](/crawlr/wheel-cad.png)

Figure 10. The wheel's known size sets the scale from pixels to centimetres. Here I am measuring it on the CAD model.

![Camera view of the rover with square AprilTag markers on its wheels and body, each outlined with its detected orientation](/crawlr/apriltags.webp)

Figure 11. Coloured tape depends on the lighting, so I am testing AprilTags as a sturdier way to find the wheels.

## Onboard pose tracking

Fall 2025

Wheels slip in soft soil. Inching is a gait where the rover anchors one pair of wheels and pushes or pulls the other pair with its legs, and a researcher's closed-loop inching controller needed the rover's pose as feedback.

My first approach used ArUco markers and an offboard camera. It reached 13.2 Hz, which was too slow, so I replaced it with visual-inertial tracking from a ZED 2i stereo camera, running in a Docker container on the rover's Jetson AGX Xavier. The pose is sent as ROS 2 messages over the network to a Simulink controller.

![Ground-level camera view of the rover driving toward the camera with a square marker on its front, and a readout of its distance](/crawlr/aruco.mp4)

Figure 12. The first approach: a camera on the floor tracks a marker on the rover and reports its distance. Slowed down 3 times.

![Greyscale depth image from the camera with a small box drawn on the detected marker and a depth reading in millimetres](/crawlr/zed-marker-depth.webp)

Figure 13. The same marker found in the depth image, with its distance read from the depth.

I tested the camera-based tracking on the lab's Clearpath Husky before moving it to CRAWLR, with the camera and a laptop on top. I drove it down a taped lane in the hallway and turned it on the spot, and logged the pose for each run.

![A yellow Clearpath Husky with a laptop and a stereo camera on top driving away down a tiled hallway between two lines of yellow tape](/crawlr/husky-drive.mp4)

Figure 14. A straight test run on the Husky, sped up 6 times.

![A monitor showing a 3D view where a small set of coordinate axes moves as the robot beside the desk is driven](/crawlr/husky-pose.mp4)

Figure 15. The estimated pose moving on screen while the Husky is driven, sped up 3 times.

![Four plots from one straight run: the path, distance against time rising to 3 m, velocity, and the pose rate holding near 24 Hz](/crawlr/zed-straight.png)

Figure 16. A straight run of about 3 m. The pose rate, bottom right, stays near 24 Hz.

![Four plots from a turn on the spot: a circular path, position, velocity, and the pose rate near 24 Hz](/crawlr/zed-turn.png)

Figure 17. A turn on the spot.

![A yellow Clearpath Husky A200 robot in a hallway](/crawlr/husky.jpg)

Figure 18. The Husky.

Measured on 20 recordings in October 2025, the pose arrives at about 24 Hz, position noise is 0.1 to 0.8 mm per axis with the rover standing still, and drift is at most 3 mm over 7 minutes. I did not measure accuracy against a ground-truth system, so these numbers say how steady the estimate is, not how accurate. The system is now part of the rover and is used in the experiments run on it, and I am a co-author on the resulting journal manuscript, which is under review.

## Control stack and teleoperation

May to August 2025

I integrated ros2_control and ros2_controllers with a Virtual CAN workflow using ros2_canopen. With the motor drivers simulated in Gazebo over Virtual CAN, the same control stack can be tested without the physical rover. I learned trajectory planning and execution with MoveIt 2 on a simulated robot arm first, then used that to add a motion planning pipeline to the rover simulation.

When I started, the hardware existed but nobody could drive it remotely. I built the first Xbox joystick teleoperation package for the rover. Joy messages become Twist commands, a diff-drive and skid-steer solver turns those into wheel commands as a Float64MultiArray, and those go out over CAN. I validated it in Gazebo and on the hardware.

![Desktop screenshot of the rover model in simulation next to terminal windows running the control stack](/images/uploads/screenshot_2025-06-12_173712_vbkktl.png)

Figure 19. The rover in simulation with the control stack running.

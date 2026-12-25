---
title: MakeUofT 2025
description: My second year at Canada's largest make-a-thon. We built SightSync, a baseball cap with a depth camera that guides visually impaired users to objects by vibration.
heroAlt: A monitor showing a colour-coded depth map of four people beside the camera view of the same four people, with a green box drawn around one of them and detection logs below.
role: Team member
with: Hackathon team
stack: Intel RealSense, Jetson Nano, YOLO World, Whisper, Arduino Nano
term: Winter 2025
startDate: 2025-02-15
endDate: 2025-02-16
type: competition
location: University of Toronto, Toronto, ON
featured: false
link: https://github.com/ac-pate/MakeUofT
award: ''
image: /makeuoft/cap-side.jpg
coverImage: /makeuoft/hero-depth.jpg
galleryImages:
  - /makeuoft/ir-view.jpg
  - /makeuoft/detection-teammate.jpg
  - /makeuoft/detection-screen.jpg
  - /makeuoft/motors-bag.jpg
  - /makeuoft/servo-parts.jpg
  - /makeuoft/code-6am.jpg
  - /makeuoft/team-table.jpg
  - /makeuoft/cap-demo.jpg
  - /makeuoft/food.jpg
thumb: /makeuoft/cap-side.jpg
hero: /makeuoft/hero-depth.jpg
tags:
  - Intel RealSense
  - Jetson Nano
  - YOLO
  - Whisper
  - Arduino Nano 33 BLE
  - Accessibility
  - OpenCV
  - Hackathon
---
I went back to MakeUofT for a second year. This time we built SightSync, a wearable navigation aid for visually impaired users that combines depth sensing, object detection and haptic feedback, meaning guidance by vibration. The code is on [GitHub](https://github.com/ac-pate/MakeUofT).

## How it works

The device is a baseball cap with an Intel RealSense depth camera on the front. The user says, for example, "find me a red apple". OpenAI Whisper converts the speech to text. A YOLO World model then searches the camera image for that object in real time, and the depth camera gives its distance and position. Motors on the left and right sides of the cap vibrate to guide the user: the left motor means turn left, the right motor means turn right, and the vibration changes as the target gets closer.

We chose YOLO World because ordinary object detection has to be trained in advance on a fixed set of classes. YOLO World takes a text prompt at runtime, so the user can search for anything that can be described in words.

![Side view of a red baseball cap with a small depth camera strapped to the brim and wires at the back, in front of a monitor showing a depth map](/makeuoft/cap-side.jpg)

Figure 1. The cap with the depth camera strapped to the front.

![A teammate in the red cap holds a keyboard in front of a monitor where the camera view shows a box around the keyboard, while another teammate holds up the camera](/makeuoft/keyboard-test.jpg)

Figure 2. Testing detection on a keyboard at 6 am.

| Component | Technology |
| --- | --- |
| Vision | Intel RealSense D435 (colour and depth) |
| Compute | Jetson Nano |
| Detection | YOLO World (runtime-configurable targets) |
| Speech | OpenAI Whisper |
| Actuation | Arduino Nano controlling haptic motors |
| Integration | Custom pipeline connecting all subsystems |

## The 24-hour build

In one overnight session we integrated four separate AI systems (vision, depth, speech and detection), built the haptic feedback hardware, made it wearable and demonstrated a working end-to-end prototype.

![A laptop and a monitor both showing a webcam view with coloured detection boxes and labels over code](/makeuoft/detection.mp4)

Figure 3. Detection boxes from an early test.

![A teammate holds the depth camera towards a monitor showing a colour-coded depth map, then waves a hand in front of it](/makeuoft/depth-wave.mp4)

Figure 4. Waving at the live depth map from the RealSense.

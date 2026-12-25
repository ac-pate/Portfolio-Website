---
title: MakeUofT 2025
description: My second year at Canada's largest make-a-thon. We built a hat that guides visually impaired users to objects by vibration, using depth sensing and voice commands.
heroAlt: A monitor showing the depth camera's colour-coded depth map beside the camera view of people at the table, with a terminal below.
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
image: /images/uploads/20250216_060005.jpg
coverImage: /images/uploads/20250216_125707.jpg
galleryImages: []
thumb: /images/uploads/20250216_060005.jpg
hero: /images/uploads/20250216_125707.jpg
tags:
  - Intel RealSense
  - Jetson Nano
  - YOLO
  - Whisper
  - Arduino Nano
  - Accessibility
  - OpenCV
  - Hackathon
---
I went back to MakeUofT for a second year. This time we built a wearable navigation aid for visually impaired users that combines depth sensing, object detection and haptic feedback, meaning guidance by vibration.

## How it works

The device is a hat. The user says, for example, "find me a red apple". OpenAI Whisper converts the speech to text. A YOLO v12 World model then searches the camera image for that object in real time, and an Intel RealSense D400 gives its distance and position. Motors on the left and right sides of the hat vibrate to guide the user: a stronger left motor means turn left, a stronger right motor means turn right, both get stronger as the target gets closer, and the vibration peaks when the object is reached.

We chose YOLO World because ordinary object detection has to be trained in advance on a fixed set of classes. YOLO World takes a text prompt at runtime, so the user can search for anything that can be described in words.

| Component | Technology |
| --- | --- |
| Vision | Intel RealSense D400 (RGB + Depth) |
| Compute | Jetson Nano |
| Detection | YOLO v12 World (runtime-configurable targets) |
| Speech | OpenAI Whisper |
| Actuation | Arduino Nano controlling DC haptic motors |
| Integration | Custom pipeline connecting all subsystems |

```
[Voice] -> [Whisper] -> [Semantic Token]
                              |
                              v
[RealSense] -> [YOLO World] -> [Detection + Depth]
                              |
                              v
               [Haptic Controller] -> [L/R Motors]
```

![A teammate in a red cap standing beside the monitor that shows the detection output](/images/uploads/20250216_060005.jpg)

Figure 1. Testing at the hackathon.

## The 24-hour build

In one overnight session we integrated four separate AI systems (vision, depth, speech and detection), built the haptic feedback hardware, made it wearable and demonstrated a working end-to-end prototype.

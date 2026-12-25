---
title: MakeUofT 2025
description: My second year at Canada's largest make-a-thon. We built SightSync, a baseball cap with a depth camera that guides visually impaired users to objects by vibration.
heroAlt: A monitor showing a colour-coded depth map of four people beside the camera view of the same four people, with a green box drawn around one of them and detection logs below.
role: Team member
with: Hackathon team
stack: Intel RealSense, Jetson Nano, YOLO, OpenCV, Whisper, Arduino Nano 33 BLE Sense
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
I went back to MakeUofT for a second year. This time we built SightSync, a wearable aid for visually impaired users. It combines a depth camera, object detection and haptic feedback, meaning guidance by vibration. The code is on [GitHub](https://github.com/ac-pate/MakeUofT/tree/branch-showing).

<div class="yt"><iframe src="https://www.youtube-nocookie.com/embed/17DI35ZYQvg" title="SightSync demo video from MakeUofT 2025" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen" allowfullscreen></iframe></div>

Figure 1. Our demo video from the hackathon.

## What it does

The device is a baseball cap with an Intel RealSense depth camera on the brim. By default it looks for obstacles in the user's path. It can also be asked to find a specific object. When it sees an obstacle or the object, two motors in the cap vibrate to point the user towards it or away from it.

We picked this idea because of the depth camera. Many hackathon projects detect objects in an image. We wanted detection that also knows how far away each object is, so it can be used to get around. The camera projects a pattern of infrared dots and views it with two lenses, and from how the dots shift between the two views it works out the distance to each point.

There is also an alert pack for emergencies. When its motion sensor sees a sudden stop, such as a fall, the microcontroller turns into a Bluetooth beacon that a phone within roughly 30 to 50 metres can connect to.

![Side view of a red baseball cap with a small depth camera strapped to the brim and wires at the back, in front of a monitor showing a depth map](/makeuoft/cap-side.jpg)

Figure 2. The cap with the depth camera strapped to the front.

![A teammate in the red cap holds a keyboard in front of a monitor where the camera view shows a box around the keyboard, while another teammate holds up the camera](/makeuoft/keyboard-test.jpg)

Figure 3. Testing detection on a keyboard at 6 am.

## How we built it

A Python script runs YOLO on the camera image and reads the distance to each detection from the depth image. It works out where the object is relative to the user and draws that as an arrow on screen. The same direction goes over a serial cable to an Arduino Nano 33 BLE Sense, which drives the two vibration motors through a small motor driver we built.

| Component | Technology |
| --- | --- |
| Vision | Intel RealSense depth camera |
| Compute | Jetson Nano |
| Detection | YOLO with OpenCV |
| Speech | OpenAI Whisper |
| Feedback | Arduino Nano 33 BLE Sense driving two vibration motors |
| Emergency | Motion sensor and Bluetooth on the same Arduino |

![The inside of the red cap held open, with a small Arduino board and orange wires fixed to the back strap](/makeuoft/arduino-cap.png)

Figure 4. The Arduino wired into the back of the cap.

![A teammate wearing the red cap with the depth camera on the brim, working at a table full of laptops](/makeuoft/cap-worn.png)

Figure 5. The cap being worn at our table.

## What went wrong

Most of our trouble came from the Jetson Nano. Its Python and OpenCV versions fought each other, it overheated, and it did not have enough computing power to run Whisper speech-to-text and object detection at the same time. Sending microphone audio from the Arduino over the serial cable also lost data.

The DC motors we had were too weak for vibration that could be felt. We took the motor out of a servo and used that instead.

![A laptop and a monitor both showing a webcam view with coloured detection boxes and labels over code](/makeuoft/detection.mp4)

Figure 6. Detection boxes from an early test.

![A teammate holds the depth camera towards a monitor showing a colour-coded depth map, then waves a hand in front of it](/makeuoft/depth-wave.mp4)

Figure 7. Waving at the live depth map from the RealSense.

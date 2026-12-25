---
title: MakeUofT 2024
description: In 24 hours at Canada's largest hardware hackathon, our team built a machine that stamps Braille cards from typed text and reads them back with a camera.
heroAlt: ''
role: CAD, mechanical assembly and integration
with: IEEE Concordia team
stack: Fusion 360, 3D printing, Arduino, OpenCV
startDate: 2024-02-17
endDate: 2024-02-18
type: competition
location: University of Toronto, Toronto, ON
tags:
  - CAD
  - Fusion 360
  - Computer Vision
  - Arduino
  - Accessibility
  - Hackathon
featured: false
link: ''
award: ''
term: Winter 2024
image: /images/uploads/20240218_145831.jpg
coverImage: /images/uploads/20240217_145723.jpg
galleryImages:
  - /images/uploads/20240218_113753.jpg
thumb: /images/uploads/20240218_145831.jpg
hero: /images/uploads/20240217_145723.jpg
---
MakeUofT is Canada's largest make-a-thon, a 24-hour hardware hackathon at the University of Toronto. Two teams from IEEE Concordia made the trip. One of them won 1st place. I was on the other.

## What we built

We built a Braille translation machine, an accessibility device for visually impaired users that works in both directions. Going from text to Braille, the user types on a computer and the machine stamps Braille characters onto blank cards that can be read by touch. Going from Braille to text, a camera scans an existing card, computer vision detects and decodes the dot patterns, and the text is shown on screen or read aloud.

| Component | Technology |
| --- | --- |
| Mechanical | Custom CAD in Fusion 360, 3D printed parts |
| Actuation | Arduino-controlled stamping mechanism |
| Vision | OpenCV for Braille dot detection |
| Translation | Custom encoding/decoding logic |

I did the CAD design and the mechanical assembly, and the integration between the software and the hardware.

![A laptop on the hackathon table showing the CAD model of the stamping parts in Fusion 360](/images/uploads/20240217_145723.jpg)

Figure 1. The stamping parts in CAD during the hackathon.

![Teammates gathered around a laptop at the team's table](/images/uploads/20240218_145831.jpg)

Figure 2. The team at work.

## The 24 hours

It was my first MakeUofT: designing, building and debugging a working hardware prototype overnight. The other IEEE team took home 1st place, which motivated me to come back the next year.

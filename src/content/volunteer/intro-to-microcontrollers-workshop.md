---
title: Intro to microcontrollers with ESP32
term: Winter 2025
organization: IEEE Concordia
startDate: 2025-01-30
endDate: 2025-01-30
description: I taught this 3-hour workshop that took beginners from their first blink sketch to controlling LED brightness from a phone over WiFi, covering GPIO, sensors and wireless communication.
heroAlt: Teaching the workshop at the front of a classroom, pointing at the blackboard.
role: Sole instructor
with: IEEE Concordia
stack: ESP32, Arduino IDE, WiFi web server
featured: false
image: /images/uploads/img_7005.JPG
coverImage: ''
galleryImages: []
thumb: /images/uploads/img_7005.JPG
hero: /images/uploads/img_7005.JPG
tags: []
---
This was another IEEE Concordia bi-weekly workshop, an introduction to microcontrollers. We started from what a microcontroller is and ended with participants controlling LED brightness from their phones over WiFi.

The workshop ran 3 hours for about 30 to 40 students from 1st to 3rd year, beginners welcome. I was the sole instructor. Each participant was given an ESP32 dev kit with sensors, LEDs and components.

## Curriculum

The fundamentals came first: how a microcontroller differs from a computer, GPIO pins and pinouts, and the Arduino IDE. Then programming basics: variables, functions and program structure, the setup() and loop() pattern, and the serial monitor for debugging.

From there we went through digital I/O (digital read and write, LEDs and buttons), analog I/O (analog sensors and the ADC, PWM for analog output), and sensors (digital against analog, reading sensor data, basic signal interpretation). The last topic was WiFi and networking: the ESP32's wireless capabilities, a simple web server, and HTTP requests and responses.

## Exercises

The hands-on exercises built on each other:

1. Blink, the "Hello World" of embedded systems
2. Digital input: reading button states
3. Digital output: controlling multiple LEDs
4. Analog input: reading sensor values
5. PWM output: fading LEDs smoothly
6. WiFi: controlling LED brightness from a phone

By the end, every participant had their ESP32 running a web server. They could open a browser on their phone, connect to the ESP32's network and set the brightness of an LED in real time. I provided the web interface code so students could concentrate on how the hardware and software interact and not get stuck on HTML and JavaScript.

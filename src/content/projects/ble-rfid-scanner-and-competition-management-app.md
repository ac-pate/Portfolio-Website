---
title: BLE RFID scanner and event management Android app
description: A tracking system for large events and competitions, built in COEN 390. A custom RFID scanner sends wristband taps over Bluetooth Low Energy to an Android app backed by Firebase. I built the hardware and firmware.
heroAlt: ''
role: Hardware and firmware, team of 5
with: COEN 390, Concordia
stack: ESP32-C6, BLE, embedded C++, Android Studio, Firebase
course: COEN 390, Concordia
order: 16
term: Winter 2025
startDate: 2025-01-01
endDate: 2025-04-23
projectType:
  - Academic
github: https://github.com/ac-pate/RFIDscannerApp
demo: ''
featured: false
status: completed
image: /images/uploads/20250402_234759.jpg
coverImage: ''
galleryImages: []
thumb: /images/uploads/20250402_234759.jpg
hero: /images/uploads/20250402_234759.jpg
tags:
  - ESP32
  - BLE
  - RFID
  - Firebase
  - Android Studio
  - Embedded C++
  - NFC
  - Hardware Design
---
This was the course project for COEN 390. It combined an embedded hardware product with an Android app and database storage.

## What it was

The system has two sides. Event organizers track participants through a venue using RFID wristbands. Attendees tap their bands at checkpoints (entry, merch booth, food station, session rooms), and the organizer app shows who is where in real time, with each person's checkpoint history. Participants get real-time notifications from the organizers and a dashboard of upcoming competitions sorted by region.

The organizer hands out NFC/RFID wristbands. At a checkpoint the scanner reads the band ID and sends it over Bluetooth Low Energy (BLE) to a paired phone, and the phone uploads it to Firebase.

```plain
[RFID Wristband] -> [ESP32 Scanner] -> [BLE] -> [Android App] -> [Firebase]
                                                      |
                                                      v
                                            [Organizer Dashboard]
```

| Layer | Technology |
| --- | --- |
| Hardware | ESP32 C6 Mini, RFID reader module |
| Firmware | Embedded C++, BLE stack |
| Mobile | Android Studio (Java/Kotlin) |
| Backend | Firebase Realtime Database |
| Protocol | Bluetooth Low Energy (BLE) |

## What I built

We were a team of 5. I did the hardware and the firmware. I selected the components, then soldered and assembled the physical scanner, which had to be portable and scan reliably. I programmed the ESP32 XIAO C6 in C++, wrote the RFID scanning logic and data parsing, and implemented the BLE drivers that talk to the mobile app.

My 4 teammates built the Android app UI, the Firebase setup and the organizer dashboard, and wrote the documentation.

![A hand holding the scanner, a small white box with a cable attached](/images/uploads/20250402_234759.jpg)

Figure 1. The finished scanner.

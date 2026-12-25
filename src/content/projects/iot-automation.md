---
title: Smart lab IoT automation
description: IEEE Concordia's workshop turned into a smart lab. A self-hosted network over WiFi, Zigbee and MQTT, with object detection on camera feeds running on a Google Coral TPU accelerator.
hero: /images/uploads/20241123_205531.jpg
heroAlt: Five small black circuit boards mounted in a row on a white wall.
thumb: /images/uploads/20241123_205531.jpg
role: Project manager and lead developer, team of 6
with: IEEE Concordia
stack: Home Assistant, Node-RED, MQTT, Zigbee2MQTT, InfluxDB, Coral TPU
order: 18
term: Fall 2024
startDate: 2024-09-15
endDate: 2025-01-31
tags:
  - Home Assistant
  - MQTT
  - Zigbee
  - Node-RED
  - Coral TPU
  - IoT
projectType:
  - IEEE Concordia
image: /images/uploads/image_iot.jpg
coverImage: /images/uploads/20241116_234951.jpg
galleryImages:
  - /images/uploads/image_iot.jpg
  - /images/uploads/20241102_140321.jpg
github: ''
demo: ''
featured: true
status: completed
date: 2024-09-01
---
I led a team of 6 that turned the IEEE Concordia club's workshop into a smart lab. I was the project manager and lead developer. It is a parent project made of several sub-projects that together form one system of locally hosted smart devices. The project notes are on the [IEEE Concordia Notion page](https://ieeeconcordia.notion.site/The-IoT-Automation-Project-11140a16c70980c9b8e5e48b1c04cc15).

## What we built

The network is self-hosted and does not depend on any cloud service. The services run in Docker Compose containers, managed through Portainer. Devices connect over WiFi and Zigbee, with Zigbee2MQTT coordinating the Zigbee side and an MQTT broker carrying the messages. We also worked with TUYA devices, Ethernet and Bluetooth Low Energy.

We built our own WiFi and Zigbee devices and sensors and placed them around the lab. Home Assistant ties everything into one automation platform. Node-RED holds the automation flows, and Alexa gives voice control. Sensor data goes into InfluxDB, a time-series database, and Grafana shows it on live dashboards. Lab routines run automatically to save energy.

The security system runs object detection on the camera feeds, with inference on a Coral TPU at the edge. Based on that data the lab controls its own lights, soldering irons and cabinet locks. Network security was part of the design throughout.

## What the work covered

The project took in multi-protocol IoT network design, Docker containerization and orchestration, a real-time data pipeline from sensor to database to dashboard, custom embedded development, automation logic, and system integration across different platforms. The stack also included ESP32 boards, Python and Linux.

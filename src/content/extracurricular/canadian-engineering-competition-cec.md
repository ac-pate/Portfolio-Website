---
title: Canadian Engineering Competition (CEC) 2025
description: Our crane-based dry dock lifted each boat in 2.6 s, against over 1 minute for the organizers' own run. No other team finished a cycle.
role: Programming and embedded control, team of 4
with: Concordia team, representing Quebec
stack: ESP32, C++, RemoteXY, servo motors
term: Winter 2025
startDate: 2025-03-15
endDate: 2025-03-17
type: competition
location: Halifax, NS
tags:
  - Winner
  - National Champion
  - Robotics
  - Hackathon
featured: true
link: ''
award: 1st place, national champions
image: /images/uploads/copy-of-img_5391.JPG
coverImage: /images/uploads/copy-of-war_3735.jpg
galleryImages:
  - /cec/flag-group.jpg
  - /cec/staircase.jpg
  - /images/uploads/copy-of-war_4786.JPG
  - /cec/tub-judging.jpg
  - /cec/lighthouse-window.jpg
  - /cec/dessert-table.jpg
thumb: /images/uploads/copy-of-img_5391.JPG
hero: /images/uploads/copy-of-war_3735.jpg
heroAlt: Four teammates in navy CEC 2025 hoodies crouching together and smiling in a hallway
---
The Canadian Engineering Competition (CEC) is the national level of Canada's engineering competition circuit. After winning Englympic at the university level and placing 2nd at QEC at the provincial level, we flew to Halifax to represent Concordia and Quebec. We came home with 1st place, Concordia's first CEC win in decades.

## The challenge

We competed in the Senior Design category. The theme was maritime Halifax. Each team had 8 hours to build a miniature dry dock and prepare a presentation. A real dry dock floods, a ship floats in, then the water is pumped out and the ship settles onto supports for repairs.

The organizers gave us suction pumps and motors and expected teams to use buoyancy, flooding and draining chambers to raise and lower the ships. Their own solution took 1 minute per ship. The maximum allowed was 3 minutes per boat.

Every other team built a buoyancy system, pumped air in and out to control the water level, and struggled with sealing, timing and stability. Out of 12 teams, not one completed a full lift-and-lower cycle. The closest managed one boat in 2 minutes 30 seconds.

## What we built

We read the rules very carefully. They said the dock had to float. They did not say how the boat had to be lifted. So we built a crane on a floating platform. It positions over the boat, lifts it out of the water and sets it back down. It uses no pumps and never waits for a water level.

The controller is an ESP32, driven from a phone through the RemoteXY app over WiFi, the same stack we used at Englympic and QEC. Servo motors do the lifting. I wrote all the embedded C++ and optimized it for latency so the servos responded with no delay or stutter, with smooth motion profiles and safety lights.

![A clear plastic crane on pink foam floats in a tub of water lifting a red model boat out of the water](/cec/crane-lift.mp4)

Figure 1. The crane lifting a red boat out of the water in the test tub.

![Three red model boats floating in a clear plastic tub of water, seen from above](/cec/boats-tub.jpg)

Figure 2. Three red boats in the test tub.

| Member | Role |
| --- | --- |
| Me | All programming, embedded systems, WiFi control |
| Mathias Desrochers | Electronics |
| Alex Fontaine | Mechanical design |
| Ben Benjamin | Mechanical design |

The same team competed at all three levels.

## Result

| Metric | Our solution | Organizers' solution | Best competitor |
| --- | --- | --- | --- |
| Time per cycle | 2.6 seconds | 60 seconds | Over 150 seconds (incomplete) |
| Boats completed | All 3 weight classes | All 3 | 1 (partially) |
| Reliability | 100% | Not stated | 0% |

The scoring was curved on performance. We got full points and every other team got zero. After the competition the organizers came over and told us they had not considered our approach when they designed the challenge.

![A speaker at a podium in front of a screen reading Senior Design, then the camera swings to teammates in blue scarves cheering](/cec/win-reaction.mp4)

Figure 3. Awards night, with Senior Design on the screen and our reaction a few seconds later.

![Four teammates on a stage in scarves, each holding a certificate, in front of a backdrop with lighthouse logos](/cec/stage-certificates.jpg)

Figure 4. The four of us on stage with scarves and certificates.

Sometimes the best solution is not the obvious one. Sometimes you just build a crane.

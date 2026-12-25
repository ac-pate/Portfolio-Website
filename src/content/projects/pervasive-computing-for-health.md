---
title: Machine learning for health sensors
description: Coursework for COEN 498, Pervasive Computing for Health. I classified daily activities from wrist accelerometer data and estimated heart rate from an in-ear PPG sensor while the wearer walks and runs.
heroAlt: Ten seconds of an in-ear pulse signal during running, the raw trace and the cleaned trace drawn over each other
role: Solo
with: COEN 498, Concordia
stack: Python, scikit-learn, PyTorch, SciPy
course: COEN 498, Concordia
order: 10
term: Winter 2026
startDate: 2026-01-28
endDate: 2026-04-29
projectType:
  - Academic
github: ''
report: /reports/pervasive-computing-for-health.pdf
demo: ''
featured: false
status: completed
date: 2026-01-28
thumb: /coen498/thumb.mp4
hero: /coen498/running-signal.png
tags:
  - Machine Learning
  - Signal Processing
  - Wearables
  - Python
  - PyTorch
---
COEN 498 (Pervasive Computing for Health) is about turning signals from phones, watches and earbuds into something a clinician could use. I took it in Winter 2026 and did all the work alone. The two assignments and one tutorial below are the parts worth showing, including the results that were not good.

## Heart rate from an in-ear sensor

A PPG sensor shines light into the skin and reads the pulse from the reflection. It works at rest and falls apart when the wearer moves, because each step shakes the sensor. I used the EarSet dataset (30 participants, PPG in green, red and infrared with an IMU at 100 Hz, and heart rate from a chest ECG strap as ground truth) and worked on one participant's left ear.

The baseline is a 0.5 to 5 Hz Butterworth bandpass on the green channel followed by peak detection. To reduce motion, I used the infrared channel as a reference: infrared carries the same motion with less of the pulse, so I scaled it by its correlation with green over 10 s windows and subtracted it.

![Four plots for one walking recording: raw green and infrared signals, the two filtered outputs, and detected beats with the bandpass only and after infrared cleaning](/coen498/walking-grid.png)

Figure 1. Walking. With the bandpass alone many beats are missed. After subtracting the infrared reference the beats are more regular.

| Activity | Bandpass only | Infrared cleaned | pyPPG library |
|---|---|---|---|
| Walking | 13.8 bpm | 5.4 bpm | 60.6 bpm |
| Running | 30.6 bpm | 20.3 bpm | 77.9 bpm |

Mean absolute error in heart rate against the chest strap.

The cleaning cut the walking error by more than half. Running stayed poor: the error dropped but 20 bpm is not usable, and the correlation with the true heart rate got worse. A single reference channel is not enough when the motion is that strong.

![Frequency spectrum of the walking recording before and after cleaning](/coen498/walking-spectrum.png)

Figure 2. The spectrum of the walking signal before and after cleaning.

![The same four plots for a running recording](/coen498/running-grid.png)

Figure 3. Running, where the method only partly works.

## Activities from a smartwatch

The first assignment was framed around early detection of cognitive decline: recognise what a person is doing from a wrist accelerometer, so that changes in routine can be noticed over time. The data was about 33 days from one participant at 10 Hz, 1.48 million samples in 7 classes (work, eat, travel, hygiene, cook, exercise, other), with the largest class 24 times the size of the smallest.

I filtered with a 3 Hz low-pass, cut 10 s windows with 75% overlap, and computed 24 statistical features per window. A Random Forest on those features reached an F1 score of 0.80. I also trained an LSTM on the raw windows, sweeping its size on a remote GPU. Its best F1 was 0.56, and weighting the classes to fight the imbalance made it worse (0.53). On this data, hand-made features with a simple model beat the network clearly.

## Daily living with 14 classes

A tutorial used a public wrist-accelerometer dataset of 14 activities of daily living at 32 Hz. Here the test was stricter: leave one volunteer out, train on the rest, and test on the person the model has never seen. The best result was an SVM at F1 0.49, after sweeping the filter, window length and overlap.

![Confusion matrix of the SVM over 14 activities](/coen498/adl-confusion.png)

Figure 4. Where the SVM goes wrong. Climbing stairs is often called walking, and eating with a knife and fork is never recognised: it is read as drinking or pouring.

![Heatmap of F1 score against window size and overlap](/coen498/adl-grid-search.png)

Figure 5. F1 score across window sizes and overlaps.

![Raw X, Y and Z accelerometer traces for each of the 14 activities](/coen498/adl-signals.png)

Figure 6. Raw accelerometer traces for the 14 activities.

The two activity results are not directly comparable, since the datasets and classes differ. Still, 0.80 came from testing on the same person the model was trained on, and 0.49 from testing on people it had never seen.

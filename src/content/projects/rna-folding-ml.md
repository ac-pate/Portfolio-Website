---
title: RNA secondary structure prediction
description: A DeepResUNet-Transformer hybrid for predicting which bases in an RNA sequence pair. It had the highest F1 score on both Kaggle leaderboards in a class of PhD and Master's students.
heroAlt: ''
role: Solo entry
with: COEN 432, Concordia
stack: PyTorch, Kaggle
course: COEN 432, Concordia
order: 10
term: Fall 2025
startDate: 2025-10-01
endDate: 2025-12-01
projectType:
  - Academic
github: https://github.com/ac-pate/Evolutionary-Algorithms-and-Machine-Learning
report: /reports/rna-folding-ml.pdf
demo: ''
featured: true
status: completed
date: 2025-09-01
image: /images/uploads/hybridrna_architecture.png
coverImage: /images/uploads/deepresunetse_architecture.png
galleryImages:
  - /images/uploads/training_metrics_deepresunetse.png
  - /images/uploads/contact_map_comparison.png
  - /images/uploads/batch_size_sweep_-fp16-_analysis.png
  - /images/uploads/threshold_sweep_analysis.png
  - /images/uploads/pos_weight_sweep_analysis.png
  - /images/uploads/model_comparison.png
thumb: /images/uploads/hybridrna_architecture.png
hero: /images/uploads/deepresunetse_architecture.png
tags:
  - PyTorch
  - U-Net
  - ResNet
  - Transformers
  - Kaggle
  - Bioinformatics
  - Machine Learning
  - Python
---
This was the course project for COEN 432 (Evolutionary Algorithms and Machine Learning), run as a Kaggle competition. Given an RNA sequence, a string of A, U, G and C nucleotides, the model has to predict how it folds: which bases pair with which. The output is a contact map. RNA structure determines function, so this prediction matters for drug design, genetic research and understanding disease mechanisms.

## The model

I did not use an off-the-shelf architecture. I built a hybrid, a DeepResUNet-Transformer, in PyTorch.

| Component | Purpose |
| --- | --- |
| ResNet backbone | Extract hierarchical features from sequence data |
| U-Net architecture | Encoder-decoder with skip connections for spatial precision |
| Custom Transformer | Capture long-range dependencies between nucleotides |

I wrote the transformer attention mechanism myself and did not import it from a library, because I wanted to understand exactly how it works. I ran several architecture experiments and hyperparameter sweeps, optimized for F1 because paired bases are a small minority of the map, and trained on a GPU with mixed precision (FP16).

![Block diagram of the DeepResUNetSE model, about 15.3M parameters](/images/uploads/deepresunetse_architecture.png)

Figure 1. The DeepResUNetSE architecture.

![Ground-truth and predicted contact maps side by side for one validation sequence](/images/uploads/contact_map_comparison.png)

Figure 2. Ground truth against prediction for one validation sequence.

## Result

The competition had a public leaderboard for feedback during development and a private leaderboard on a hidden test set for the final evaluation. I had the highest F1 score in the class on both. The class was full of PhD and Master's students and I was an undergraduate. When I asked the professor for feedback, he said: "You have the highest score by far, by a big margin."

![Bar chart of best validation F1 for each model tried, and validation F1 over training epochs](/images/uploads/model_comparison.png)

Figure 3. Validation F1 for each model I tried.

The project allowed teams of two. I worked alone, not because I dislike collaboration but because I wanted every architecture choice, training run and failure to be mine to understand. I spent most of the time learning how U-Net works and why skip connections matter, how residual connections make deep networks trainable, how transformers relate distant positions in a sequence, and how to read loss curves and debug training.

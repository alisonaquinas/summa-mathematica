---
title: Detection
status: tested
sources:
  - computer-vision-repo-derived ch.11
kg_deps:
  def:computer-vision-detection: []
  thm:computer-vision-detection-test:
    - def:computer-vision-detection
exports:
  - def:computer-vision-detection
  - thm:computer-vision-detection-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use detection as a real computer-vision tool rather than a vocabulary list?

## Objections

One objection says practical vision systems only need code and data. Another says modern learned models make classical models optional. A third says visual inspection is enough when outputs look plausible.

## On The Contrary

A vision result is trustworthy only when image evidence, model assumptions, and task metrics agree.

## Main Answer

> [!def] Computer Vision Detection {#def:computer-vision-detection}
> Detection predicts category plus location. Box convention must be stated, such as `(x_min,y_min,x_max,y_max)` or center-width-height, in pixels or normalized coordinates.

> [!thm] Computer Vision Detection Test {#thm:computer-vision-detection-test}
> A solution for detection is complete when it states the output, assumptions, computation, and a task-specific verification check.
> [!proof]
> The output determines what evidence counts. The assumptions determine which equations or algorithms are legal. The computation gives a candidate result. The metric, residual, or diagnostic check decides whether the result answers the intended vision task.

Load-bearing ideas:

- bounding boxes
- IoU
- objectness
- sliding windows
- anchors
- proposals
- one-stage detectors
- two-stage detectors
- NMS
- mAP

Detection predicts category plus location. Box convention must be stated, such as `(x_min,y_min,x_max,y_max)` or center-width-height, in pixels or normalized coordinates.

Candidate boxes come from sliding windows, anchors, dense one-stage heads, or two-stage proposal/classification systems. Non-maximum suppression sorts by confidence, keeps the top box, and suppresses lower-score same-class boxes with high IoU.

Box A `(0,0,4,4)` and B `(2,1,6,5)` have areas 16 and 16. Intersection is `2*3=6`, union is 26, so IoU is 0.231.

Evaluate with confidence-ranked precision/recall, AP or mAP, class-specific errors, and IoU threshold used for matching.

Low NMS threshold can remove one of two nearby people; high threshold can leave duplicate boxes around one object.

Figure note: Show ground-truth box, scored predicted boxes, intersection area, and NMS suppression.

> [!example] Routine construction {#ex:11-detection-routine}
> **Problem.** Compute box IoU.
>
> **Setup.** A is `(0,0,4,4)`, B is `(2,1,6,5)`.
>
> **Steps.**
>
> 1. Compute intersection.
> 2. Compute union.
> 3. Divide.
>
> **Answer.** IoU is `6/26=0.231`.
>
> **Check.** Overlap is counted once in union.

> [!example] Diagnostic check {#ex:11-detection-diagnostic}
> **Problem.** Explain duplicate detections.
>
> **Setup.** Five high-score boxes surround one car.
>
> **Steps.**
>
> 1. Sort by score.
> 2. Compute IoU with top.
> 3. Apply NMS.
>
> **Answer.** Duplicate candidate boxes need suppression.
>
> **Check.** Do not count duplicates as objects.

## Working Method

1. State the target output and coordinate, label, or state space.
2. Name assumptions that make the selected model legal.
3. Compute with units, thresholds, residuals, and confidence visible.
4. Compare against a task metric and at least one failure case.
5. Report uncertainty, rejected evidence, or boundary conditions.

## Practice

1. **routine.** Ranking gives TP, FP, TP after three detections; total GT is 3. Compute precision/recall. Solution: Precision=2/3, recall=2/3.
2. **conceptual.** Why is detection stricter than classification? Solution: It requires class plus location overlap.
3. **derivation.** Describe NMS with threshold 0.5. Solution: Keep top score, remove lower same-class boxes with IoU above 0.5, repeat.
4. **synthesis.** Plan pedestrian detection evaluation. Solution: Use held-out images, IoU matching, AP, precision-recall, and failure gallery for occlusion/small people.
5. **error-diagnosis.** NMS removes one of two overlapping people. What can change? Solution: Raise threshold, use soft-NMS, improve separation, or use crowded-scene detector.

## Common Failure Mode

The common failure is choosing an algorithm before naming image evidence and output contract. The repair is to write a one-sentence task statement: input data, assumed model, computed output, and acceptance metric.

## Replies

To the first objection: implementation is necessary, but model checks explain when code output means anything. To the second: learned models still use image formation, geometry, data splits, losses, and metrics. To the third: plausible pictures can hide wrong coordinates, labels, identities, scale, or uncertainty.

---
title: Feature Descriptors
status: tested
sources:
  - computer-vision-repo-derived ch.4
kg_deps:
  def:computer-vision-feature-descriptors: []
  thm:computer-vision-feature-descriptors-test:
    - def:computer-vision-feature-descriptors
exports:
  - def:computer-vision-feature-descriptors
  - thm:computer-vision-feature-descriptors-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use feature descriptors as a real computer-vision tool rather than a vocabulary list?

## Objections

One objection says practical vision systems only need code and data. Another says modern learned models make classical models optional. A third says visual inspection is enough when outputs look plausible.

## On The Contrary

A vision result is trustworthy only when image evidence, model assumptions, and task metrics agree.

## Main Answer

> [!def] Computer Vision Feature Descriptors {#def:computer-vision-feature-descriptors}
> The detector chooses where to describe; the descriptor chooses what vector or bit string to compare. SIFT-like descriptors pool gradient orientations; ORB-like descriptors store binary intensity comparisons.

> [!thm] Computer Vision Feature Descriptors Test {#thm:computer-vision-feature-descriptors-test}
> A solution for feature descriptors is complete when it states the output, assumptions, computation, and a task-specific verification check.
> [!proof]
> The output determines what evidence counts. The assumptions determine which equations or algorithms are legal. The computation gives a candidate result. The metric, residual, or diagnostic check decides whether the result answers the intended vision task.

Load-bearing ideas:

- detector versus descriptor
- patch normalization
- SIFT-like histograms
- ORB-like binary tests
- nearest-neighbor matching
- ratio test
- RANSAC
- geometric verification

The detector chooses where to describe; the descriptor chooses what vector or bit string to compare. SIFT-like descriptors pool gradient orientations; ORB-like descriptors store binary intensity comparisons.

Real-valued descriptors often use Euclidean distance; binary descriptors use Hamming distance. The ratio test compares nearest distance `d1` to second nearest `d2`. RANSAC then verifies whether matches fit a homography, fundamental matrix, or other scene model.

Distances 0.42 and 0.70 give ratio 0.60 and pass a 0.75 rule. Distances 0.42 and 0.47 give 0.89 and should be rejected even though the nearest distance is identical.

Report detected keypoints, descriptor type, distance metric, ratio threshold, RANSAC inliers, and pixel residual threshold.

Repeated windows create ambiguous descriptors; low texture creates too few keypoints; blur changes gradients; specular highlights violate appearance constancy.

Figure note: Show two images with matched keypoints, solid inlier lines, and dashed rejected matches.

> [!example] Routine construction {#ex:04-feature-descriptors-routine}
> **Problem.** Apply a ratio test.
>
> **Setup.** Nearest distances are `0.42` and `0.70`; threshold is `0.75`.
>
> **Steps.**
>
> 1. Compute ratio.
> 2. Compare threshold.
> 3. Require geometry later.
>
> **Answer.** Ratio is 0.60, so it passes.
>
> **Check.** Descriptor passing is not geometric proof.

> [!example] Diagnostic check {#ex:04-feature-descriptors-diagnostic}
> **Problem.** Diagnose false matches on repeated windows.
>
> **Setup.** Many windows have nearly identical descriptors.
>
> **Steps.**
>
> 1. Check best and second-best distances.
> 2. Reject high ratios.
> 3. Use RANSAC.
>
> **Answer.** Appearance is ambiguous; geometry must verify.
>
> **Check.** Separates descriptor ambiguity from geometric outliers.

## Working Method

1. State the target output and coordinate, label, or state space.
2. Name assumptions that make the selected model legal.
3. Compute with units, thresholds, residuals, and confidence visible.
4. Compare against a task metric and at least one failure case.
5. Report uncertainty, rejected evidence, or boundary conditions.

## Practice

1. **routine.** Compute Hamming distance between `101101` and `111001`. Solution: They differ at two positions, so distance is 2.
2. **conceptual.** Why distinguish detector from descriptor? Solution: Detector finds repeatable locations; descriptor encodes appearance.
3. **derivation.** Distances 30 and 36 with threshold 0.8: pass or reject? Solution: `30/36=0.833`, reject.
4. **synthesis.** Plan poster-image stitching. Solution: Detect, describe, ratio-test, fit homography with RANSAC, check residuals, warp and blend.
5. **error-diagnosis.** RANSAC finds two homographies. What scene condition can cause this? Solution: Multiple planes or strong parallax.

## Common Failure Mode

The common failure is choosing an algorithm before naming image evidence and output contract. The repair is to write a one-sentence task statement: input data, assumed model, computed output, and acceptance metric.

## Replies

To the first objection: implementation is necessary, but model checks explain when code output means anything. To the second: learned models still use image formation, geometry, data splits, losses, and metrics. To the third: plausible pictures can hide wrong coordinates, labels, identities, scale, or uncertainty.

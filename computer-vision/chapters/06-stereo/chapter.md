---
title: Stereo
status: tested
sources:
  - computer-vision-repo-derived ch.6
kg_deps:
  def:computer-vision-stereo: []
  thm:computer-vision-stereo-test:
    - def:computer-vision-stereo
exports:
  - def:computer-vision-stereo
  - thm:computer-vision-stereo-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use stereo as a real computer-vision tool rather than a vocabulary list?

## Objections

One objection says practical vision systems only need code and data. Another says modern learned models make classical models optional. A third says visual inspection is enough when outputs look plausible.

## On The Contrary

A vision result is trustworthy only when image evidence, model assumptions, and task metrics agree.

## Main Answer

> [!def] Computer Vision Stereo {#def:computer-vision-stereo}
> A point in one view must match a point on an epipolar line in the other: `x2^T F x1 = 0`. With intrinsics known, normalized coordinates use `E`, with `F=K2^{-T} E K1^{-1}`.

> [!thm] Computer Vision Stereo Test {#thm:computer-vision-stereo-test}
> A solution for stereo is complete when it states the output, assumptions, computation, and a task-specific verification check.
> [!proof]
> The output determines what evidence counts. The assumptions determine which equations or algorithms are legal. The computation gives a candidate result. The metric, residual, or diagnostic check decides whether the result answers the intended vision task.

Load-bearing ideas:

- epipolar constraint
- fundamental matrix
- essential matrix
- rectification
- disparity
- triangulation
- depth from baseline
- occlusion

A point in one view must match a point on an epipolar line in the other: `x2^T F x1 = 0`. With intrinsics known, normalized coordinates use `E`, with `F=K2^{-T} E K1^{-1}`.

Rectification warps epipolar lines into horizontal scanlines. Disparity is usually `d=x_L-x_R`. For calibrated rectified stereo, `Z=fB/d`, with `f` in pixels, baseline `B` in meters, and depth `Z` in meters.

For `f=800`, `B=0.12`, and `d=24`, depth is `800*0.12/24=4.0` meters.

State calibration status, rectification, matching cost, disparity confidence, depth units, and occlusion policy.

Textureless walls have many disparities with similar cost. Far objects have small disparities, so one-pixel disparity error can cause large depth error.

Figure note: Show two cameras, epipolar lines, rectified scanlines, and disparity-depth triangle.

> [!example] Routine construction {#ex:06-stereo-routine}
> **Problem.** Convert disparity to depth.
>
> **Setup.** Use `f=800`, `B=0.12`, `d=24`.
>
> **Steps.**
>
> 1. Write `Z=fB/d`.
> 2. Compute numerator.
> 3. Divide.
>
> **Answer.** Depth is 4.0 meters.
>
> **Check.** Units are meters because baseline is meters.

> [!example] Diagnostic check {#ex:06-stereo-diagnostic}
> **Problem.** Explain blank-wall failure.
>
> **Setup.** A textureless region has nearly equal costs for many disparities.
>
> **Steps.**
>
> 1. Inspect variation.
> 2. Check cost minimum.
> 3. Mark low confidence.
>
> **Answer.** Correspondence is ambiguous.
>
> **Check.** The issue is matching, not the depth equation.

## Working Method

1. State the target output and coordinate, label, or state space.
2. Name assumptions that make the selected model legal.
3. Compute with units, thresholds, residuals, and confidence visible.
4. Compare against a task metric and at least one failure case.
5. Report uncertainty, rejected evidence, or boundary conditions.

## Practice

1. **routine.** For `f=600`, `B=0.20`, `d=30`, compute depth. Solution: `Z=4.0` meters.
2. **conceptual.** Why does rectification speed matching? Solution: It turns 2D search into 1D scanline search.
3. **derivation.** State relation between `F` and `E`. Solution: `F=K2^{-T} E K1^{-1}`.
4. **synthesis.** Plan stereo depth for a robot hallway. Solution: Calibrate, rectify, match with robust cost, enforce smoothness, mark occlusions, convert disparity.
5. **error-diagnosis.** Why is far depth noisy with 1-pixel disparity error? Solution: Depth is proportional to `1/d`; far disparities are small.

## Common Failure Mode

The common failure is choosing an algorithm before naming image evidence and output contract. The repair is to write a one-sentence task statement: input data, assumed model, computed output, and acceptance metric.

## Replies

To the first objection: implementation is necessary, but model checks explain when code output means anything. To the second: learned models still use image formation, geometry, data splits, losses, and metrics. To the third: plausible pictures can hide wrong coordinates, labels, identities, scale, or uncertainty.

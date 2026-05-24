---
title: Geometry And Calibration
status: tested
sources:
  - computer-vision-repo-derived ch.5
kg_deps:
  def:computer-vision-geometry-and-calibration: []
  thm:computer-vision-geometry-and-calibration-test:
    - def:computer-vision-geometry-and-calibration
exports:
  - def:computer-vision-geometry-and-calibration
  - thm:computer-vision-geometry-and-calibration-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use geometry and calibration as a real computer-vision tool rather than a vocabulary list?

## Objections

One objection says practical vision systems only need code and data. Another says modern learned models make classical models optional. A third says visual inspection is enough when outputs look plausible.

## On The Contrary

A vision result is trustworthy only when image evidence, model assumptions, and task metrics agree.

## Main Answer

> [!def] Computer Vision Geometry And Calibration {#def:computer-vision-geometry-and-calibration}
> Homogeneous image coordinates represent `(u,v)` as any nonzero multiple of `(u,v,1)`. Projective transforms map points by `x' ~ Hx`, then divide by the third coordinate.

> [!thm] Computer Vision Geometry And Calibration Test {#thm:computer-vision-geometry-and-calibration-test}
> A solution for geometry and calibration is complete when it states the output, assumptions, computation, and a task-specific verification check.
> [!proof]
> The output determines what evidence counts. The assumptions determine which equations or algorithms are legal. The computation gives a candidate result. The metric, residual, or diagnostic check decides whether the result answers the intended vision task.

Load-bearing ideas:

- homogeneous coordinates
- projective transforms
- homography
- DLT
- camera matrix
- calibration target
- reprojection error
- degeneracy

Homogeneous image coordinates represent `(u,v)` as any nonzero multiple of `(u,v,1)`. Projective transforms map points by `x' ~ Hx`, then divide by the third coordinate.

A homography relates two views of a plane or a plane to its image. DLT uses equations from `x' cross Hx = 0`. Calibration estimates intrinsics and distortion from known target points, while pose estimates exterior orientation.

Measured `(100.0,80.0)` and predicted `(101.2,78.5)` give residual `(-1.2,1.5)` and error `sqrt(1.44+2.25)=1.92` pixels.

Check camera model, point configuration, non-collinearity, residual magnitude, residual spatial pattern, and calibrated versus uncalibrated assumptions.

Four nearly collinear correspondences make a homography ill-conditioned. Small average calibration error can hide corner distortion if residuals grow toward image edges.

Figure note: Show planar target, four correspondences, homography warp, and residual vectors.

> [!example] Routine construction {#ex:05-geometry-and-calibration-routine}
> **Problem.** Compute reprojection error.
>
> **Setup.** Measured `(100.0,80.0)`, projection `(101.2,78.5)`.
>
> **Steps.**
>
> 1. Subtract projection.
> 2. Compute norm.
> 3. Report pixels.
>
> **Answer.** Residual is `(-1.2,1.5)`, norm 1.92 pixels.
>
> **Check.** Sign convention must be consistent.

> [!example] Diagnostic check {#ex:05-geometry-and-calibration-diagnostic}
> **Problem.** Diagnose degenerate homography.
>
> **Setup.** All points lie on one road lane marking.
>
> **Steps.**
>
> 1. Check configuration.
> 2. Identify missing plane area.
> 3. Choose spread non-collinear points.
>
> **Answer.** The fit is ill-conditioned.
>
> **Check.** Degeneracy comes from scene geometry.

## Working Method

1. State the target output and coordinate, label, or state space.
2. Name assumptions that make the selected model legal.
3. Compute with units, thresholds, residuals, and confidence visible.
4. Compare against a task metric and at least one failure case.
5. Report uncertainty, rejected evidence, or boundary conditions.

## Practice

1. **routine.** Convert homogeneous point `(6,9,3)` to pixels. Solution: Divide by 3 to get `(2,3)`.
2. **conceptual.** Why does a poster admit a homography but a room usually does not? Solution: A poster is planar; a room has depth variation and parallax.
3. **derivation.** State calibration residual check. Solution: Project known target points through intrinsics, pose, and distortion; compare to observed pixels.
4. **synthesis.** Plan phone-camera metric calibration. Solution: Capture target across field, estimate intrinsics/distortion, inspect residuals, undistort, use pose or plane geometry.
5. **error-diagnosis.** Model works at center but not corners. What is missing? Solution: Lens distortion, especially radial distortion.

## Common Failure Mode

The common failure is choosing an algorithm before naming image evidence and output contract. The repair is to write a one-sentence task statement: input data, assumed model, computed output, and acceptance metric.

## Replies

To the first objection: implementation is necessary, but model checks explain when code output means anything. To the second: learned models still use image formation, geometry, data splits, losses, and metrics. To the third: plausible pictures can hide wrong coordinates, labels, identities, scale, or uncertainty.

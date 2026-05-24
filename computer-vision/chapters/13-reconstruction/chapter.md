---
title: Reconstruction
status: tested
sources:
  - computer-vision-repo-derived ch.13
kg_deps:
  def:computer-vision-reconstruction: []
  thm:computer-vision-reconstruction-test:
    - def:computer-vision-reconstruction
exports:
  - def:computer-vision-reconstruction
  - thm:computer-vision-reconstruction-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use reconstruction as a real computer-vision tool rather than a vocabulary list?

## Objections

One objection says practical vision systems only need code and data. Another says modern learned models make classical models optional. A third says visual inspection is enough when outputs look plausible.

## On The Contrary

A vision result is trustworthy only when image evidence, model assumptions, and task metrics agree.

## Main Answer

> [!def] Computer Vision Reconstruction {#def:computer-vision-reconstruction}
> Reconstruction estimates camera poses and 3D structure. SfM is usually offline global reconstruction; SLAM is online pose and map estimation with drift and loop closure.

> [!thm] Computer Vision Reconstruction Test {#thm:computer-vision-reconstruction-test}
> A solution for reconstruction is complete when it states the output, assumptions, computation, and a task-specific verification check.
> [!proof]
> The output determines what evidence counts. The assumptions determine which equations or algorithms are legal. The computation gives a candidate result. The metric, residual, or diagnostic check decides whether the result answers the intended vision task.

Load-bearing ideas:

- SfM
- SLAM
- triangulation
- bundle adjustment
- loop closure
- dense reconstruction
- multi-view stereo
- point clouds
- photogrammetric control

Reconstruction estimates camera poses and 3D structure. SfM is usually offline global reconstruction; SLAM is online pose and map estimation with drift and loop closure.

Triangulation finds 3D points from matched image rays. Bundle adjustment refines cameras and points by minimizing residuals `r_ij=x_ij-project(P_i,X_j)` with robust losses. Dense MVS adds surfaces using photo-consistency, smoothness, and visibility.

If a point projects to `(102,50)` but was observed at `(100,53)`, observed-minus-predicted residual is `(-2,3)` and norm is `sqrt(13)=3.61` pixels.

Report calibration, correspondence source, pose/depth model, residuals, outlier rejection, scale source, control/check points, and reconstruction uncertainty.

Monocular SfM without known baseline or control points has unknown absolute scale. Bad loop closures can fold a map. Repeated texture creates false triangulated points.

Figure note: Show cameras around an object, matched rays, point cloud, reprojection residual arrows, and a pose graph loop closure.

> [!example] Routine construction {#ex:13-reconstruction-routine}
> **Problem.** Write BA residual.
>
> **Setup.** Camera `P_i` observes point `X_j` at `x_ij`.
>
> **Steps.**
>
> 1. Project point.
> 2. Subtract from observation.
> 3. Use residual norm.
>
> **Answer.** `r_ij=x_ij-project(P_i,X_j)`.
>
> **Check.** Residuals are image-coordinate errors.

> [!example] Diagnostic check {#ex:13-reconstruction-diagnostic}
> **Problem.** Diagnose unknown scale.
>
> **Setup.** One moving monocular camera with no baseline or control.
>
> **Steps.**
>
> 1. Check metric information.
> 2. Identify scale ambiguity.
> 3. Add known distance, stereo, GPS/IMU, or control points.
>
> **Answer.** Absolute scale is unavailable.
>
> **Check.** Shape and metric measurement are separate.

## Working Method

1. State the target output and coordinate, label, or state space.
2. Name assumptions that make the selected model legal.
3. Compute with units, thresholds, residuals, and confidence visible.
4. Compare against a task metric and at least one failure case.
5. Report uncertainty, rejected evidence, or boundary conditions.

## Practice

1. **routine.** Projection `(102,50)`, observation `(100,53)`: residual and norm? Solution: Residual `(-2,3)`, norm `sqrt(13)=3.61`.
2. **conceptual.** Contrast SfM and SLAM. Solution: SfM is often offline/global; SLAM is online with drift and loop closure.
3. **derivation.** Why refine cameras and points in BA? Solution: Projection residuals depend on both.
4. **synthesis.** Plan close-range sculpture reconstruction. Solution: Calibrate, capture overlap, use control targets, match, estimate poses, triangulate, BA, dense MVS, report check residuals.
5. **error-diagnosis.** SLAM hallway does not line up on revisit. What is missing? Solution: Loop closure or pose-graph correction failed.

## Common Failure Mode

The common failure is choosing an algorithm before naming image evidence and output contract. The repair is to write a one-sentence task statement: input data, assumed model, computed output, and acceptance metric.

## Replies

To the first objection: implementation is necessary, but model checks explain when code output means anything. To the second: learned models still use image formation, geometry, data splits, losses, and metrics. To the third: plausible pictures can hide wrong coordinates, labels, identities, scale, or uncertainty.

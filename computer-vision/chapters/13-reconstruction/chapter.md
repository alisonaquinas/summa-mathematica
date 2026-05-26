---
title: Reconstruction
status: tested
sources:
  - computer-vision-repo-derived ch.13
kg_deps:
  def:computer-vision-reconstruction: []
  def:reconstruction-workflow:
    - def:computer-vision-reconstruction
  thm:computer-vision-reconstruction-test:
    - def:computer-vision-reconstruction
    - def:reconstruction-workflow
exports:
  - def:computer-vision-reconstruction
  - def:reconstruction-workflow
  - thm:computer-vision-reconstruction-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How can a learner actually use reconstruction on image data, with computations and checks visible?

## Objections

One objection says a computer-vision chapter should mostly name the standard algorithms because real systems use libraries. Another says deep models make classical derivations optional. A third says a plausible visual output is enough evidence that the method worked.

## On The Contrary

A vision result is trustworthy only when the image evidence, model assumptions, computation, and task metric all point to the same conclusion.

## Main Answer

> [!def] Computer Vision Reconstruction {#def:computer-vision-reconstruction}
> Reconstruction estimates camera poses, 3D points, surfaces, or maps from image evidence. It must distinguish visual plausibility from metric accuracy.

> [!def] Reconstruction Workflow {#def:reconstruction-workflow}
> A reconstruction workflow links feature matches, camera calibration, pose estimation, triangulation, bundle adjustment, dense reconstruction, control/check points, and uncertainty reporting.

> [!thm] Computer Vision Reconstruction Test {#thm:computer-vision-reconstruction-test}
> A metric reconstruction is credible only when camera orientation, scale source, reprojection residuals, independent check points, and dense/sparse evidence are all reported.
> [!proof]
> The output determines what evidence counts. The assumptions determine which equations or algorithms are legal. The computation gives a candidate result. The metric, residual, or diagnostic check decides whether the result answers the intended vision task.

Source-backed teaching targets:

- triangulation
- SfM
- SLAM
- bundle adjustment
- pose graph
- loop closure
- multi-view stereo
- photogrammetric control
- collinearity equations

### Data Artifact

Reconstruction artifact:

| stage | evidence | output | check |
| --- | --- | --- | --- |
| matching | feature pairs across views | tracks | ratio/RANSAC residuals |
| relative pose | essential matrix or PnP | camera orientation | cheirality and residuals |
| triangulation | intersecting rays | sparse 3D points | reprojection error |
| bundle adjustment | all cameras and points | refined map | robust residual distribution |
| photogrammetry | control/check points | metric scale and accuracy | independent check residuals |

The artifact prevents the chapter from collapsing SfM, SLAM, and photogrammetry into vocabulary.

### Worked Procedure

Metric reconstruction workflow:
1. Calibrate cameras or state which intrinsics are estimated.
2. Match features and reject outliers with epipolar or homography checks.
3. Estimate camera pose and triangulate points from intersecting rays.
4. Run bundle adjustment on camera and point parameters with robust losses.
5. Attach scale using stereo baseline, known distance, GPS/IMU, or photogrammetric control points.
6. Report reprojection residuals and independent check-point residuals.

These steps are deliberately small enough to audit by hand. A library call can replace arithmetic during implementation, but it cannot replace the model statement or the residual check.

### Source-Spine Notes

The chapter is aligned to Szeliski Ch. 11-13; photogrammetry scout sources. Restricted external sources are used as boundary references only; the teachable prose and examples here are clean-room, repo-owned synthesis. The practical requirement is that a learner can execute the core idea without needing the external book open beside them.

> [!example] Triangulation Rays {#ex:13-reconstruction-triangulation-rays}
> **Problem.** Explain linear triangulation.
>
> **Setup.** Two calibrated image points define two camera rays.
>
> **Steps.**
>
> 1. Represent the 3D point as the least-squares intersection of rays.
> 2. Reject points behind either camera.
> 3. Project the point back and compute residuals.
>
> **Answer.** The accepted 3D point minimizes ray and reprojection disagreement.
>
> **Check.** Cheirality and reprojection checks are both required.

> [!example] Bundle Adjustment {#ex:13-reconstruction-bundle-adjustment}
> **Problem.** Write a bundle-adjustment objective.
>
> **Setup.** Cameras `P_i` observe points `X_j` as pixels `x_ij`.
>
> **Steps.**
>
> 1. Project each visible point into each observing camera.
> 2. Subtract predicted pixels from observed pixels.
> 3. Minimize robust sum of residual norms over cameras and points.
>
> **Answer.** A standard objective is `sum rho(||x_ij - project(P_i,X_j)||^2)`.
>
> **Check.** BA refines both structure and cameras.

> [!example] Photogrammetry Control {#ex:13-reconstruction-photogrammetry-control}
> **Problem.** Use control and check points.
>
> **Setup.** A sculpture scan includes coded targets with known metric distances.
>
> **Steps.**
>
> 1. Use control points to set orientation and scale.
> 2. Reserve check points for independent accuracy.
> 3. Report residuals in object units, not just pixels.
>
> **Answer.** Metric trust comes from independent check residuals.
>
> **Check.** Do not tune on all targets and then call them independent checks.

## Working Method

1. State the desired output and coordinate, label, state, or metric space.
2. Name the assumptions that make the chosen model legal.
3. Compute one representative artifact by hand: a table, residual, mask, cost, or trace.
4. Compare the result with the declared task metric.
5. Report one failure mode and the evidence that would reveal it.

## Practice

1. **routine.** Observed `(100,53)`, projected `(102,50)`. Compute reprojection residual norm. Solution: Residual is `(-2,3)` and norm is `sqrt(13)=3.61` pixels.
2. **conceptual.** Why does monocular SfM lack absolute scale? Solution: Image geometry recovers structure up to a similarity transform unless metric information is added.
3. **derivation.** State the photogrammetric collinearity idea in words. Solution: Object point, camera center, and image point lie on one line after applying interior and exterior orientation.
4. **synthesis.** Plan close-range reconstruction of a sculpture. Solution: Calibrate, capture overlap, place control/check targets, match features, estimate poses, triangulate, bundle-adjust, run dense MVS, and report metric residuals.
5. **error-diagnosis.** A SLAM hallway bends when revisited. What failed? Solution: Drift was not corrected by loop closure or pose-graph optimization.

## Common Failure Mode

The common failure is accepting a plausible point cloud. Repair it with scale source, control/check points, residual distributions, and loop-closure checks.

## Replies

To the first objection: libraries are useful after the model and checks are named; otherwise their output is hard to audit. To the second: learned systems still rely on visual data assumptions, losses, metrics, and failure analysis. To the third: plausible pictures can hide wrong coordinates, labels, identities, scale, or uncertainty.

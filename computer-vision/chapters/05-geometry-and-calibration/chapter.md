---
title: Geometry And Calibration
status: tested
sources:
  - computer-vision-repo-derived ch.5
kg_deps:
  def:computer-vision-geometry-and-calibration: []
  def:geometry-and-calibration-workflow:
    - def:computer-vision-geometry-and-calibration
  thm:computer-vision-geometry-and-calibration-test:
    - def:computer-vision-geometry-and-calibration
    - def:geometry-and-calibration-workflow
exports:
  - def:computer-vision-geometry-and-calibration
  - def:geometry-and-calibration-workflow
  - thm:computer-vision-geometry-and-calibration-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How can a learner actually use geometry and calibration on image data, with computations and checks visible?

## Objections

One objection says a computer-vision chapter should mostly name the standard algorithms because real systems use libraries. Another says deep models make classical derivations optional. A third says a plausible visual output is enough evidence that the method worked.

## On The Contrary

A vision result is trustworthy only when the image evidence, model assumptions, computation, and task metric all point to the same conclusion.

## Main Answer

> [!def] Computer Vision Geometry And Calibration {#def:computer-vision-geometry-and-calibration}
> Projective geometry represents image points up to scale and uses homographies, camera matrices, and calibration parameters to connect pixels with rays, planes, and metric scene structure.

> [!def] Geometry And Calibration Workflow {#def:geometry-and-calibration-workflow}
> A calibration workflow estimates intrinsics, distortion, and pose from known target points, then verifies the result by reprojection residuals and residual patterns across the image.

> [!thm] Computer Vision Geometry And Calibration Test {#thm:computer-vision-geometry-and-calibration-test}
> DLT homography estimation is valid when point correspondences are well spread on a single plane, equations from `x' cross Hx = 0` are assembled, the null-space solution is normalized, and reprojection residuals pass a geometry check.
> [!proof]
> The output determines what evidence counts. The assumptions determine which equations or algorithms are legal. The computation gives a candidate result. The metric, residual, or diagnostic check decides whether the result answers the intended vision task.

Source-backed teaching targets:

- homogeneous coordinates
- homography
- DLT matrix
- camera matrix
- intrinsics and extrinsics
- distortion
- reprojection residuals
- degeneracy

### Data Artifact

DLT artifact:

| Pair | source `(x,y,1)` | target `(u,v,1)` | two linear rows contributed |
| --- | --- | --- | --- |
| p1 | `(0,0,1)` | `(10,20,1)` | `[-x,-y,-1,0,0,0,u*x,u*y,u]`; `[0,0,0,-x,-y,-1,v*x,v*y,v]` |
| p2 | `(1,0,1)` | `(60,22,1)` | same row pattern with the second pair |

Four non-collinear pairs supply eight independent rows for the eight homography degrees of freedom. Nearly collinear pairs make the matrix ill-conditioned.

### Worked Procedure

Calibration and homography workflow:
1. Choose whether the task is planar homography, full camera calibration, or pose estimation.
2. Normalize or scale coordinates so the linear system is numerically stable.
3. Assemble DLT rows from each correspondence.
4. Solve for the null vector, reshape it as `H`, and normalize scale.
5. For calibration, estimate intrinsics and distortion from many target views, then inspect residual magnitude and spatial pattern.

These steps are deliberately small enough to audit by hand. A library call can replace arithmetic during implementation, but it cannot replace the model statement or the residual check.

### Source-Spine Notes

The chapter is aligned to Szeliski Ch. 2, 8, 11; multiple-view geometry lane. Restricted external sources are used as boundary references only; the teachable prose and examples here are clean-room, repo-owned synthesis. The practical requirement is that a learner can execute the core idea without needing the external book open beside them.

> [!example] Homography Map {#ex:05-geometry-and-calibration-homography-map}
> **Problem.** Map a point by a homography.
>
> **Setup.** Let `H=[[2,0,10],[0,3,20],[0,0,1]]` and point `(4,5,1)`.
>
> **Steps.**
>
> 1. Multiply `H x`.
> 2. Divide by the third coordinate.
> 3. Interpret the target pixel.
>
> **Answer.** The mapped point is `(18,35)`.
>
> **Check.** Homogeneous division is still required even when the third coordinate happens to be 1.

> [!example] Dlt Rows {#ex:05-geometry-and-calibration-dlt-rows}
> **Problem.** Write DLT rows for one pair.
>
> **Setup.** Source `(x,y,1)` maps to target `(u,v,1)`.
>
> **Steps.**
>
> 1. Use `x' cross Hx = 0`.
> 2. Keep two independent equations.
> 3. Stack rows for all pairs.
>
> **Answer.** The two rows are the standard `u` and `v` rows shown in the artifact.
>
> **Check.** One pair alone cannot determine `H`.

> [!example] Calibration Residuals {#ex:05-geometry-and-calibration-calibration-residuals}
> **Problem.** Diagnose radial distortion.
>
> **Setup.** Residual vectors point outward and grow near image corners.
>
> **Steps.**
>
> 1. Check residual map by target location.
> 2. Compare center and corner errors.
> 3. Add or refit distortion parameters.
>
> **Answer.** The residual pattern indicates missing or poor distortion calibration.
>
> **Check.** Average error alone can hide spatial structure.

## Working Method

1. State the desired output and coordinate, label, state, or metric space.
2. Name the assumptions that make the chosen model legal.
3. Compute one representative artifact by hand: a table, residual, mask, cost, or trace.
4. Compare the result with the declared task metric.
5. Report one failure mode and the evidence that would reveal it.

## Practice

1. **routine.** Convert homogeneous target `(18,35,1)` to pixels. Solution: The pixel is `(18,35)`.
2. **conceptual.** Why are four collinear point pairs bad for homography estimation? Solution: They do not constrain the plane transform in two dimensions; the DLT matrix loses stable rank.
3. **derivation.** State the residual used after calibration. Solution: Project known target points through intrinsics, distortion, and pose; subtract predicted pixels from observed pixels.
4. **synthesis.** Design a calibration capture session. Solution: Capture a planar target across the image, at multiple orientations and scales, estimate intrinsics/distortion, and inspect residual maps.
5. **error-diagnosis.** A homography aligns a poster center but tears at the edges of a room scene. Why? Solution: The scene is not one plane; depth variation creates parallax.

## Common Failure Mode

The common failure is treating DLT as a magic fit. Repair it by writing the rows, checking point spread, and plotting residuals.

## Replies

To the first objection: libraries are useful after the model and checks are named; otherwise their output is hard to audit. To the second: learned systems still rely on visual data assumptions, losses, metrics, and failure analysis. To the third: plausible pictures can hide wrong coordinates, labels, identities, scale, or uncertainty.

---
title: Reconstruction
status: tested
sources:
  - computer-vision-repo-derived ch.13
kg_deps:
  def:computer-vision-reconstruction:
    []
  def:reconstruction-workflow:
    - def:computer-vision-reconstruction
  def:reconstruction-artifact:
    - def:computer-vision-reconstruction
    - def:reconstruction-workflow
  thm:computer-vision-reconstruction-test:
    - def:computer-vision-reconstruction
    - def:reconstruction-workflow
    - def:reconstruction-artifact
  thm:reconstruction-pipeline-test:
    - def:computer-vision-reconstruction
    - def:reconstruction-workflow
    - def:reconstruction-artifact
exports:
  - def:computer-vision-reconstruction
  - def:reconstruction-workflow
  - def:reconstruction-artifact
  - thm:computer-vision-reconstruction-test
  - thm:reconstruction-pipeline-test
---

<!-- markdownlint-disable MD028 MD029 -->
## Question

How can a learner actually use reconstruction on visual data, with the pipeline, artifacts, computations, and failure checks visible?

## Objections

One objection says a computer-vision chapter can stop at naming standard operators because production systems use libraries. Another says learned models make classical visual evidence optional. A third says a plausible image output is enough proof that the method worked.

## On The Contrary

A vision result teaches and transfers only when the image evidence, model assumptions, intermediate artifact, computation, metric, and failure check are visible together.

## Main Answer

> [!def] Reconstruction {#def:computer-vision-reconstruction}
> Reconstruction estimates camera poses, sparse or dense 3D structure, surfaces, or maps from image evidence and must separate visual plausibility from metric accuracy.

> [!def] Reconstruction Workflow {#def:reconstruction-workflow}
> A reconstruction workflow links calibration, feature tracks, pose estimation, triangulation, bundle adjustment, dense reconstruction, scale, control/check points, and uncertainty.

> [!def] Reconstruction Data Artifact {#def:reconstruction-artifact}
> A data artifact is a small, inspectable table, grid, residual map, mask, cost trace, correspondence list, or routing matrix that makes the visual claim auditable before a library call hides the evidence.

> [!thm] Reconstruction Test {#thm:computer-vision-reconstruction-test}
> A metric reconstruction is credible only when pose, scale source, triangulation residuals, bundle-adjustment residuals, loop or check-point evidence, and dense/sparse consistency are reported.
> [!proof]
> The requested output fixes the evidence space. The assumptions make only certain operations legal. The artifact exposes the intermediate state. The computation proposes an answer. The metric and failure check decide whether the answer is trustworthy for the task.

> [!thm] Reconstruction Pipeline Sufficiency {#thm:reconstruction-pipeline-test}
> A chapter-level pipeline is sufficient for practice when it states the input evidence, the intermediate artifact, the numerical or logical operation, the output contract, and at least one failure diagnostic.
> [!proof]
> Without the input evidence the learner cannot know what is measured. Without the artifact the method is only a name. Without the operation the result cannot be repeated. Without the output contract and diagnostic the result cannot be evaluated.

Source-backed teaching targets:

- triangulation
- essential/PnP pose
- SfM and SLAM
- bundle adjustment
- pose graph and loop closure
- multi-view stereo
- photogrammetric control

### Data Artifact

Reconstruction artifact:

| stage | input evidence | computation | output | check |
| --- | --- | --- | --- | --- |
| feature tracks | matched points across views | RANSAC epipolar/PnP | inlier tracks | residuals and cheirality |
| relative pose | calibrated correspondences | essential matrix | `R,t` up to scale | points in front |
| triangulation | two rays | least-squares point | sparse `X` | reprojection residual |
| bundle adjustment | all poses and points | minimize projection errors | refined map | residual distribution |
| pose graph | keyframe constraints | loop closure optimization | drift-corrected path | before/after loop error |
| photogrammetry | control/check points | orientation and scale | metric model | independent check residuals |

Triangulation mini-table:

| point | camera 1 residual | camera 2 residual | status |
| --- | --- | --- | --- |
| X1 | 0.8 px | 1.1 px | accept |
| X2 | 4.5 px | 5.2 px | inspect |
| X3 | behind camera 2 | n/a | reject |

### Full Worked Pipeline

Reconstruction pipeline:

1. Calibrate intrinsics or declare which intrinsics are estimated.
2. Detect and match features, forming tracks across multiple images.
3. Estimate relative pose or PnP with RANSAC and keep only geometrically consistent inliers.
4. Triangulate points; reject points behind cameras or with large reprojection residuals.
5. Add views incrementally for SfM or maintain keyframes and pose graph for SLAM.
6. Bundle-adjust camera and point parameters with robust losses; inspect residual histograms, not just mean error.
7. Attach metric scale from stereo baseline, known object, GPS/IMU, or photogrammetric control points.
8. Run dense multi-view stereo or surface fitting only after pose quality is credible.
9. Reserve check points for independent metric accuracy; never tune on all targets and then call them checks.

BA residual trace:

| observation | before BA | after BA | note |
| --- | --- | --- | --- |
| cam1-X1 | 2.4 px | 0.7 px | improved |
| cam2-X1 | 2.1 px | 0.9 px | improved |
| cam3-X2 | 9.8 px | 8.7 px | likely outlier |

### Source-Spine Notes

This chapter is aligned to Szeliski Ch. 11-13; photogrammetry scouts for orientation, collinearity, control points, and metric accuracy. The restricted external PDFs, code archives, and data archives are used only as boundary and workflow checks. The prose, examples, exercises, and artifacts here are clean-room, repo-owned teaching material tied to `computer-vision-repo-derived`.

### Worked Examples

> [!example] Audit triangulation from two cameras. {#ex:13-reconstruction-triangulation-rays}
> **Problem.** Audit triangulation from two cameras.
>
> **Setup.** Point X1 has residuals 0.8 px and 1.1 px; X3 is behind camera 2.
>
> **Steps.**
>
> 1. Check cheirality for each camera.
> 2. Compute or read reprojection residuals.
> 3. Accept only points passing both checks.
> 4. Record the resulting artifact and compare it with the stated metric or residual for this visual task.
>
> **Answer.** X1 is acceptable; X3 is rejected.
>
> **Check.** Triangulation needs geometry and residual tests.

> [!example] Choose a pose-estimation route. {#ex:13-reconstruction-pose-estimation}
> **Problem.** Choose a pose-estimation route.
>
> **Setup.** A calibrated camera observes known 3D control points on a facade.
>
> **Steps.**
>
> 1. Use PnP rather than homography if 3D control points are available.
> 2. Run RANSAC to reject bad correspondences.
> 3. Report pose residuals.
> 4. Record the resulting artifact and compare it with the stated metric or residual for this visual task.
>
> **Answer.** PnP estimates exterior orientation from 3D-2D correspondences.
>
> **Check.** Model choice depends on known geometry.

> [!example] Interpret BA residuals. {#ex:13-reconstruction-bundle-adjustment}
> **Problem.** Interpret BA residuals.
>
> **Setup.** Observation cam3-X2 remains near 9 px after BA.
>
> **Steps.**
>
> 1. Compare before and after residuals.
> 2. Flag persistent high residuals.
> 3. Inspect match, calibration, or moving object.
> 4. Record the resulting artifact and compare it with the stated metric or residual for this visual task.
>
> **Answer.** The observation is likely an outlier or model violation.
>
> **Check.** Mean BA error can hide bad tracks.

> [!example] Use control and check points correctly. {#ex:13-reconstruction-photogrammetry-control}
> **Problem.** Use control and check points correctly.
>
> **Setup.** A statue scan has 8 coded targets.
>
> **Steps.**
>
> 1. Use some targets for orientation and scale.
> 2. Reserve independent targets for checking.
> 3. Report check residuals in object units.
> 4. Record the resulting artifact and compare it with the stated metric or residual for this visual task.
>
> **Answer.** Metric trust comes from independent check points.
>
> **Check.** Control points and check points have different jobs.

## Working Method

1. State the desired output and its coordinate, label, state, mask, box, depth, or metric space.
2. Name the assumptions that make the chosen visual model legal.
3. Compute or inspect one concrete artifact by hand.
4. Compare the artifact with the declared task metric.
5. Report one failure mode and the evidence that would reveal it.

## Practice

1. **routine.** Observed pixel `(100,53)` and projected pixel `(102,50)`. Compute residual norm. Solution: Residual is `(-2,3)`, norm `sqrt(13)=3.61` pixels.
2. **routine.** If loop closure reduces drift from 1.2 m to 0.2 m, how much drift was removed? Solution: It removed 1.0 m of drift.
3. **conceptual.** Why does monocular SfM lack absolute scale? Solution: Projection geometry is invariant to a common scale change unless metric information is added.
4. **derivation.** State the collinearity idea in photogrammetry. Solution: Object point, camera center, and image point lie on one ray after applying interior and exterior orientation.
5. **synthesis.** Plan close-range reconstruction of a sculpture. Solution: Calibrate, capture overlapping images, place control/check targets, match features, estimate poses, triangulate, bundle-adjust, run dense MVS, and report metric check residuals.
6. **error-diagnosis.** A SLAM hallway bends when revisited. What failed? Solution: Loop closure, pose-graph optimization, feature geometry, or drift modeling failed.

## Common Failure Mode

Accepting a plausible point cloud. Repair with pose, scale, triangulation residuals, BA residuals, loop closure, and check-point accuracy.

## Replies

To the first objection: libraries are useful after the model, artifact, and checks are named; otherwise their output is hard to audit. To the second: learned systems still rely on visual data assumptions, losses, metrics, and failure analysis. To the third: plausible pictures can hide wrong coordinates, labels, identities, scale, uncertainty, or invalid data splits.

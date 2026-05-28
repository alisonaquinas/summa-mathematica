---
title: Geometry And Calibration
status: tested
sources:
  - computer-vision-repo-derived ch.5
kg_deps:
  def:computer-vision-geometry-and-calibration:
    []
  def:geometry-and-calibration-workflow:
    - def:computer-vision-geometry-and-calibration
  def:geometry-and-calibration-artifact:
    - def:computer-vision-geometry-and-calibration
    - def:geometry-and-calibration-workflow
  thm:computer-vision-geometry-and-calibration-test:
    - def:computer-vision-geometry-and-calibration
    - def:geometry-and-calibration-workflow
    - def:geometry-and-calibration-artifact
  thm:geometry-and-calibration-pipeline-test:
    - def:computer-vision-geometry-and-calibration
    - def:geometry-and-calibration-workflow
    - def:geometry-and-calibration-artifact
exports:
  - def:computer-vision-geometry-and-calibration
  - def:geometry-and-calibration-workflow
  - def:geometry-and-calibration-artifact
  - thm:computer-vision-geometry-and-calibration-test
  - thm:geometry-and-calibration-pipeline-test
---

<!-- markdownlint-disable MD028 MD029 -->
## Question

How can a learner actually use geometry and calibration on visual data, with the pipeline, artifacts, computations, and failure checks visible?

## Objections

One objection says a computer-vision chapter can stop at naming standard operators because production systems use libraries. Another says learned models make classical visual evidence optional. A third says a plausible image output is enough proof that the method worked.

## On The Contrary

A vision result teaches and transfers only when the image evidence, model assumptions, intermediate artifact, computation, metric, and failure check are visible together.

## Main Answer

> [!def] Geometry And Calibration {#def:computer-vision-geometry-and-calibration}
> Projective geometry uses homogeneous coordinates, camera matrices, and transformations to map among image points, rays, planes, and metric targets.

> [!def] Geometry And Calibration Workflow {#def:geometry-and-calibration-workflow}
> A calibration workflow estimates intrinsics, extrinsics, and distortion from target observations, then validates by reprojection residual magnitude and spatial pattern.

> [!def] Geometry And Calibration Data Artifact {#def:geometry-and-calibration-artifact}
> A data artifact is a small, inspectable table, grid, residual map, mask, cost trace, correspondence list, or routing matrix that makes the visual claim auditable before a library call hides the evidence.

> [!thm] Geometry And Calibration Test {#thm:computer-vision-geometry-and-calibration-test}
> A homography or calibration result is acceptable only when the DLT or target equations, normalization, null-space solution, scale choice, and residual map are documented.
> [!proof]
> The requested output fixes the evidence space. The assumptions make only certain operations legal. The artifact exposes the intermediate state. The computation proposes an answer. The metric and failure check decide whether the answer is trustworthy for the task.

> [!thm] Geometry And Calibration Pipeline Sufficiency {#thm:geometry-and-calibration-pipeline-test}
> A chapter-level pipeline is sufficient for practice when it states the input evidence, the intermediate artifact, the numerical or logical operation, the output contract, and at least one failure diagnostic.
> [!proof]
> Without the input evidence the learner cannot know what is measured. Without the artifact the method is only a name. Without the operation the result cannot be repeated. Without the output contract and diagnostic the result cannot be evaluated.

Source-backed teaching targets:

- homogeneous coordinates
- DLT normalization
- homography solve
- intrinsics and extrinsics
- distortion
- reprojection residuals

### Data Artifact

DLT and calibration artifact:

| pair | source `(x,y,1)` | target `(u,v,1)` | DLT rows contributed |
| --- | --- | --- | --- |
| 1 | `(0,0,1)` | `(10,20,1)` | `[0,0,-1,0,0,0,0,0,10]`; `[0,0,0,0,0,-1,0,0,20]` |
| 2 | `(1,0,1)` | `(60,22,1)` | `[-1,0,-1,0,0,0,60,0,60]`; `[0,0,0,-1,0,-1,22,0,22]` |
| 3 | `(1,1,1)` | `(62,80,1)` | contributes rows with both `x` and `y` |
| 4 | `(0,1,1)` | `(12,78,1)` | completes eight equations |

Calibration residual artifact:

| target corner | predicted | observed | residual | location note |
| --- | --- | --- | --- | --- |
| center | `(320,240)` | `(321,239)` | `(1,-1)` | acceptable |
| top right | `(610,50)` | `(603,48)` | `(-7,-2)` | corner pattern |
| bottom left | `(35,455)` | `(42,451)` | `(7,-4)` | opposite corner pattern |

### Full Worked Pipeline

Homography and calibration pipeline:

1. Decide the model: planar homography for one plane, full calibration for camera parameters, PnP for pose from known 3D points.
2. Normalize coordinates by translating them near zero mean and scaling typical distance near 1.
3. Assemble two independent DLT rows per correspondence from `x' cross Hx = 0`.
4. Solve the homogeneous system by the smallest singular vector, reshape it into `H`, and normalize scale.
5. Denormalize and project every source point through `H`.
6. For camera calibration, fit intrinsics, per-view extrinsics, and distortion from multiple target poses.
7. Inspect residual vectors across the image; a ring or corner pattern indicates missing distortion or weak coverage.

A learner does not need to hand-solve a large SVD, but must know what matrix was solved and why four collinear pairs are degenerate.

### Source-Spine Notes

This chapter is aligned to Szeliski Ch. 2, 8, 11; multiple-view geometry lane; photogrammetry boundary for orientation vocabulary. The restricted external PDFs, code archives, and data archives are used only as boundary and workflow checks. The prose, examples, exercises, and artifacts here are clean-room, repo-owned teaching material tied to `computer-vision-repo-derived`.

### Worked Examples

> [!example] Map a point by a simple homography. {#ex:05-geometry-and-calibration-homography-map}
> **Problem.** Map a point by a simple homography.
>
> **Setup.** Use `H=[[2,0,10],[0,3,20],[0,0,1]]` and point `(4,5,1)`.
>
> **Steps.**
>
> 1. Multiply `H` by the homogeneous point.
> 2. Divide by the third coordinate.
> 3. Read the target pixel.
> 4. Record the resulting artifact and compare it with the stated metric or residual for this visual task.
>
> **Answer.** The mapped point is `(18,35)`.
>
> **Check.** Homogeneous division remains part of the method.

> [!example] Assemble rows for one correspondence. {#ex:05-geometry-and-calibration-dlt-assembly}
> **Problem.** Assemble rows for one correspondence.
>
> **Setup.** Use source `(1,0,1)` and target `(60,22,1)`.
>
> **Steps.**
>
> 1. Write the two independent rows from the artifact pattern.
> 2. Place `u=60` and `v=22` into the last three coefficients.
> 3. Remember that four good pairs are needed for a homography.
> 4. Record the resulting artifact and compare it with the stated metric or residual for this visual task.
>
> **Answer.** The rows match pair 2 in the DLT artifact.
>
> **Check.** One pair contributes equations, not a full solution.

> [!example] Interpret a calibration residual map. {#ex:05-geometry-and-calibration-residual-map}
> **Problem.** Interpret a calibration residual map.
>
> **Setup.** Corner residuals are about 7 pixels while center residual is about 1 pixel.
>
> **Steps.**
>
> 1. Compare magnitudes by image location.
> 2. Look for symmetric structure.
> 3. Refit distortion or improve calibration target coverage.
> 4. Record the resulting artifact and compare it with the stated metric or residual for this visual task.
>
> **Answer.** The residual pattern suggests distortion or poor edge coverage.
>
> **Check.** Mean residual is insufficient.

> [!example] Detect a degenerate homography fit. {#ex:05-geometry-and-calibration-degenerate-plane}
> **Problem.** Detect a degenerate homography fit.
>
> **Setup.** Four correspondences lie almost on one straight poster edge.
>
> **Steps.**
>
> 1. Check point spread in two dimensions.
> 2. Expect a rank-deficient or ill-conditioned system.
> 3. Collect points around the whole plane.
> 4. Record the resulting artifact and compare it with the stated metric or residual for this visual task.
>
> **Answer.** The data are geometrically weak.
>
> **Check.** DLT quality depends on point layout.

## Working Method

1. State the desired output and its coordinate, label, state, mask, box, depth, or metric space.
2. Name the assumptions that make the chosen visual model legal.
3. Compute or inspect one concrete artifact by hand.
4. Compare the artifact with the declared task metric.
5. Report one failure mode and the evidence that would reveal it.

## Practice

1. **routine.** Convert homogeneous vector `(36,70,2)` to image coordinates. Solution: Divide by 2 to get `(18,35)`.
2. **routine.** How many rows do five homography correspondences contribute to DLT? Solution: They contribute 10 rows, though only 8 degrees of freedom are needed up to scale.
3. **conceptual.** Why normalize image coordinates before DLT? Solution: Normalization reduces numerical conditioning problems caused by large or uneven coordinate scales.
4. **derivation.** State the reprojection residual after fitting a homography. Solution: Project each source point through `H`, divide by scale, and subtract the observed target point.
5. **synthesis.** Design a camera calibration session. Solution: Use many target views across image regions, estimate intrinsics/extrinsics/distortion, inspect residual maps, and reserve independent checks if metric accuracy matters.
6. **error-diagnosis.** A homography aligns a poster center but not shelves behind it. What assumption failed? Solution: The scene is not one plane; parallax from depth variation violates a single homography.

## Common Failure Mode

Treating DLT or calibration as a black box. Repair by showing the equations, point spread, model choice, and residual map.

## Replies

To the first objection: libraries are useful after the model, artifact, and checks are named; otherwise their output is hard to audit. To the second: learned systems still rely on visual data assumptions, losses, metrics, and failure analysis. To the third: plausible pictures can hide wrong coordinates, labels, identities, scale, uncertainty, or invalid data splits.

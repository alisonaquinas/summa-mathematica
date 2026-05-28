---
title: Image Formation
status: tested
sources:
  - computer-vision-repo-derived ch.1
kg_deps:
  def:computer-vision-image-formation:
    []
  def:image-formation-workflow:
    - def:computer-vision-image-formation
  def:image-formation-artifact:
    - def:computer-vision-image-formation
    - def:image-formation-workflow
  thm:computer-vision-image-formation-test:
    - def:computer-vision-image-formation
    - def:image-formation-workflow
    - def:image-formation-artifact
  thm:image-formation-pipeline-test:
    - def:computer-vision-image-formation
    - def:image-formation-workflow
    - def:image-formation-artifact
exports:
  - def:computer-vision-image-formation
  - def:image-formation-workflow
  - def:image-formation-artifact
  - thm:computer-vision-image-formation-test
  - thm:image-formation-pipeline-test
---

<!-- markdownlint-disable MD028 MD029 -->
## Question

How can a learner actually use image formation on visual data, with the pipeline, artifacts, computations, and failure checks visible?

## Objections

One objection says a computer-vision chapter can stop at naming standard operators because production systems use libraries. Another says learned models make classical visual evidence optional. A third says a plausible image output is enough proof that the method worked.

## On The Contrary

A vision result teaches and transfers only when the image evidence, model assumptions, intermediate artifact, computation, metric, and failure check are visible together.

## Main Answer

> [!def] Image Formation {#def:computer-vision-image-formation}
> Image formation maps scene radiance and 3D structure to sampled pixel values through camera pose, projection, lens distortion, sensor response, color sampling, quantization, and noise.

> [!def] Image Formation Workflow {#def:image-formation-workflow}
> An image-formation workflow states the world, camera, normalized-image, distorted-image, and pixel frames before any pixel distance is treated as geometric or photometric evidence.

> [!def] Image Formation Data Artifact {#def:image-formation-artifact}
> A data artifact is a small, inspectable table, grid, residual map, mask, cost trace, correspondence list, or routing matrix that makes the visual claim auditable before a library call hides the evidence.

> [!thm] Image Formation Test {#thm:computer-vision-image-formation-test}
> A camera measurement is usable when the transform ladder `X_world -> X_camera -> x_normalized -> x_distorted -> pixel -> color sample` is explicit and residuals are checked in both geometry and intensity.
> [!proof]
> The requested output fixes the evidence space. The assumptions make only certain operations legal. The artifact exposes the intermediate state. The computation proposes an answer. The metric and failure check decide whether the answer is trustworthy for the task.

> [!thm] Image Formation Pipeline Sufficiency {#thm:image-formation-pipeline-test}
> A chapter-level pipeline is sufficient for practice when it states the input evidence, the intermediate artifact, the numerical or logical operation, the output contract, and at least one failure diagnostic.
> [!proof]
> Without the input evidence the learner cannot know what is measured. Without the artifact the method is only a name. Without the operation the result cannot be repeated. Without the output contract and diagnostic the result cannot be evaluated.

Source-backed teaching targets:

- coordinate frames
- intrinsics and extrinsics
- distortion
- sensor sampling
- color and demosaicing
- aliasing

### Data Artifact

Coordinate and sensor artifact:

| Stage | Formula or data | Result | Check |
| --- | --- | --- | --- |
| world to camera | `R=I`, `t=(0,0,0)`, `X=(0.24,0.12,3.0)` | `(0.24,0.12,3.0)` | positive depth |
| normalized image | `(X/Z,Y/Z)` | `(0.08,0.04)` | depth division visible |
| radial distortion | `k1=-0.15`, `r^2=0.008` | scale `0.9988` | tiny center effect |
| pixel | `fx=900`, `fy=880`, `cx=320`, `cy=240` | `(391.9,275.2)` | compare observed corner |
| Bayer sample | 2 by 2 tile `[[G,R],[B,G]]` | one red, one blue, two green samples | color is interpolated, not directly observed everywhere |
| stripe target | period 2.4 pixels | possible false banding | sampling artifact, not scene bend |

### Full Worked Pipeline

Full visual pipeline:

1. Draw or name the five frames: world, camera, normalized image, distorted image, and pixel grid.
2. Convert every 3D point to camera coordinates and reject nonpositive depth.
3. Divide by depth to get a ray coordinate; this is where scale ambiguity enters.
4. Apply lens distortion and record whether corner residuals are larger than center residuals.
5. Apply the intrinsic matrix and sensor sampling rule.
6. Separate geometric residuals from photometric effects such as exposure, color filter array interpolation, clipping, and noise.
7. Report one artifact table: predicted pixel, observed pixel, residual vector, and whether the residual pattern is random or structured.

Mini residual table:

| point | predicted pixel | observed pixel | residual |
| --- | --- | --- | --- |
| center dot | `(320,240)` | `(321,239)` | `(1,-1)` |
| right corner | `(575,420)` | `(568,416)` | `(-7,-4)` |
| left corner | `(65,418)` | `(72,414)` | `(7,-4)` |

The symmetric corner residuals point to distortion or calibration coverage, not random detector noise.

### Source-Spine Notes

This chapter is aligned to Szeliski Ch. 2; image-formation and filtering lane; signal-processing color boundary. The restricted external PDFs, code archives, and data archives are used only as boundary and workflow checks. The prose, examples, exercises, and artifacts here are clean-room, repo-owned teaching material tied to `computer-vision-repo-derived`.

### Worked Examples

> [!example] Run a 3D point through the projection ladder. {#ex:01-image-formation-projection-ladder}
> **Problem.** Run a 3D point through the projection ladder.
>
> **Setup.** Use `X=(0.24,0.12,3.0)`, `fx=900`, `fy=880`, `cx=320`, `cy=240`, and `k1=-0.15`.
>
> **Steps.**
>
> 1. Divide by depth to get `(0.08,0.04)`.
> 2. Compute `r^2=0.008` and radial factor `0.9988`.
> 3. Apply intrinsics and compare with the artifact table.
> 4. Record the resulting artifact and compare it with the stated metric or residual for this visual task.
>
> **Answer.** The pixel is about `(391.9,275.2)` after the tiny distortion correction.
>
> **Check.** The method exposes the frame where every number enters.

> [!example] Diagnose a corner residual pattern. {#ex:01-image-formation-distortion-pattern}
> **Problem.** Diagnose a corner residual pattern.
>
> **Setup.** Three residuals are `(1,-1)`, `(-7,-4)`, and `(7,-4)`.
>
> **Steps.**
>
> 1. Compare center and corner magnitudes.
> 2. Notice that opposite corners bend in opposite horizontal directions.
> 3. Prefer a distortion or calibration-coverage explanation over random noise.
> 4. Record the resulting artifact and compare it with the stated metric or residual for this visual task.
>
> **Answer.** The pattern suggests an underfit distortion model.
>
> **Check.** Average residual alone would hide the spatial pattern.

> [!example] Explain why a red edge can shift after demosaicing. {#ex:01-image-formation-demosaic-artifact}
> **Problem.** Explain why a red edge can shift after demosaicing.
>
> **Setup.** Use a 2 by 2 Bayer tile with one red sample at pixel `(1,0)` and blue at `(0,1)`.
>
> **Steps.**
>
> 1. Mark which color is actually sampled at each pixel.
> 2. Interpolate missing colors from neighbors.
> 3. Check whether the edge exists in one channel before interpolation.
> 4. Record the resulting artifact and compare it with the stated metric or residual for this visual task.
>
> **Answer.** A color edge can be partly interpolation-created.
>
> **Check.** Photometric evidence needs the sensor model.

> [!example] Audit a striped calibration target. {#ex:01-image-formation-aliasing-check}
> **Problem.** Audit a striped calibration target.
>
> **Setup.** A stripe period is 2.4 pixels in a phone image.
>
> **Steps.**
>
> 1. Compare pattern frequency with sampling density.
> 2. Look for moire or false low-frequency bands.
> 3. Repair by changing distance, focus, resolution, or prefiltering.
> 4. Record the resulting artifact and compare it with the stated metric or residual for this visual task.
>
> **Answer.** The false bands are sampling artifacts.
>
> **Check.** Do not explain aliasing with scene geometry.

## Working Method

1. State the desired output and its coordinate, label, state, mask, box, depth, or metric space.
2. Name the assumptions that make the chosen visual model legal.
3. Compute or inspect one concrete artifact by hand.
4. Compare the artifact with the declared task metric.
5. Report one failure mode and the evidence that would reveal it.

## Practice

1. **routine.** Project `(0.30,0.15,2.5)` with `fx=700`, `fy=700`, `cx=320`, `cy=240` and identity pose. Solution: Normalized coordinates are `(0.12,0.06)`, so the pixel is `(404,282)`.
2. **routine.** Compute the radial factor for `r=0.7` and `k1=-0.10`. Solution: `1 - 0.10*0.49 = 0.951`.
3. **conceptual.** Why is a Bayer sample not the same as a full RGB observation at every pixel? Solution: A color filter array samples only one channel per photosite, so the other channels are interpolated from neighbors.
4. **derivation.** Explain why a point twice as deep has half the normalized image displacement when `X` and `Y` are fixed. Solution: Normalized coordinates are `(X/Z,Y/Z)`; replacing `Z` by `2Z` divides both coordinates by 2.
5. **synthesis.** Plan a capture for measuring a flat poster with a phone camera. Solution: Calibrate intrinsics and distortion, photograph a planar target, estimate a homography, rectify the poster, measure in the rectified plane, and report corner residuals.
6. **error-diagnosis.** Center residuals are small but corner residuals grow symmetrically. What should be checked? Solution: Check distortion model, calibration images at the edges, and whether coordinates were undistorted before measurement.

## Common Failure Mode

Treating pixels as metric coordinates before declaring projection, distortion, and sampling. Repair by writing the transform ladder and one residual map.

## Replies

To the first objection: libraries are useful after the model, artifact, and checks are named; otherwise their output is hard to audit. To the second: learned systems still rely on visual data assumptions, losses, metrics, and failure analysis. To the third: plausible pictures can hide wrong coordinates, labels, identities, scale, uncertainty, or invalid data splits.

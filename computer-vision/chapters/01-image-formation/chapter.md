---
title: Image Formation
status: tested
sources:
  - computer-vision-repo-derived ch.1
kg_deps:
  def:computer-vision-image-formation: []
  def:image-formation-workflow:
    - def:computer-vision-image-formation
  thm:computer-vision-image-formation-test:
    - def:computer-vision-image-formation
    - def:image-formation-workflow
exports:
  - def:computer-vision-image-formation
  - def:image-formation-workflow
  - thm:computer-vision-image-formation-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How can a learner actually use image formation on image data, with computations and checks visible?

## Objections

One objection says a computer-vision chapter should mostly name the standard algorithms because real systems use libraries. Another says deep models make classical derivations optional. A third says a plausible visual output is enough evidence that the method worked.

## On The Contrary

A vision result is trustworthy only when the image evidence, model assumptions, computation, and task metric all point to the same conclusion.

## Main Answer

> [!def] Computer Vision Image Formation {#def:computer-vision-image-formation}
> Image formation maps world radiance and scene geometry to sampled pixel values. A pinhole camera sends a world point through a camera pose, intrinsic matrix, depth division, lens distortion, sampling, and sensor noise before a pixel value is observed.

> [!def] Image Formation Workflow {#def:image-formation-workflow}
> A camera audit names the coordinate frames, intrinsics, extrinsics, distortion model, photometric assumptions, and sampling/noise limits before treating image distances as evidence.

> [!thm] Computer Vision Image Formation Test {#thm:computer-vision-image-formation-test}
> A projection calculation is usable when it states the world frame, applies `x ~ K [R | t] X`, divides by depth, applies the declared distortion model if needed, and reports pixel-coordinate residuals or uncertainty.
> [!proof]
> The output determines what evidence counts. The assumptions determine which equations or algorithms are legal. The computation gives a candidate result. The metric, residual, or diagnostic check decides whether the result answers the intended vision task.

Source-backed teaching targets:

- pinhole projection
- intrinsics and extrinsics
- depth division
- radial distortion
- sampling and color
- sensor noise

### Data Artifact

Camera artifact:

| World point | Camera point | Normalized image | Pixel with `fx=800`, `fy=800`, `cx=320`, `cy=240` |
| --- | --- | --- | --- |
| `(0.20,0.10,2.00)` | `(0.20,0.10,2.00)` | `(0.10,0.05)` | `(400,280)` |
| `(0.20,0.10,4.00)` | `(0.20,0.10,4.00)` | `(0.05,0.025)` | `(360,260)` |

The table is the missing picture in numeric form: same metric offset, larger depth, smaller pixel displacement. A color or texture classifier should not treat those two pixel distances as equal world distances without the camera model.

### Worked Procedure

Projection workflow:
1. Convert a world point to camera coordinates with `[R | t]`.
2. Reject points with nonpositive camera depth.
3. Divide by depth to get normalized image coordinates.
4. Multiply by the intrinsic matrix and add principal point offsets.
5. Apply radial/tangential distortion if the lens model is part of the calibration.
6. Compare predicted pixels with observed corners or features.

These steps are deliberately small enough to audit by hand. A library call can replace arithmetic during implementation, but it cannot replace the model statement or the residual check.

### Source-Spine Notes

The chapter is aligned to Szeliski Ch. 2; image-formation skill lane. Restricted external sources are used as boundary references only; the teachable prose and examples here are clean-room, repo-owned synthesis. The practical requirement is that a learner can execute the core idea without needing the external book open beside them.

> [!example] Project Depth {#ex:01-image-formation-project-depth}
> **Problem.** Project two points at different depths.
>
> **Setup.** Use the table above with the same lateral world offset and two depths.
>
> **Steps.**
>
> 1. Divide `X` and `Y` by `Z` for each point.
> 2. Multiply by focal length and add the principal point.
> 3. Compare the resulting pixel offsets from `(320,240)`.
>
> **Answer.** The nearer point lands at `(400,280)` and the farther point lands at `(360,260)`.
>
> **Check.** Pixel displacement changes with depth, not just lateral world distance.

> [!example] Distortion Residual {#ex:01-image-formation-distortion-residual}
> **Problem.** Interpret radial distortion.
>
> **Setup.** A corner at normalized radius `r=0.8` uses `k1=-0.20`.
>
> **Steps.**
>
> 1. Compute radial factor `1+k1 r^2`.
> 2. Multiply the normalized coordinate by that factor.
> 3. Check whether residuals grow toward image corners.
>
> **Answer.** The factor is `1-0.20*0.64=0.872`; corners move inward.
>
> **Check.** A center-only residual check can miss lens distortion.

> [!example] Sensor Failure {#ex:01-image-formation-sensor-failure}
> **Problem.** Diagnose aliasing in a striped target.
>
> **Setup.** A fine stripe pattern is sampled by a low-resolution sensor.
>
> **Steps.**
>
> 1. Compare stripe frequency with sampling density.
> 2. Look for alternating false bands.
> 3. Repair with optics, sampling, or low-pass filtering.
>
> **Answer.** The image can show a false low-frequency pattern.
>
> **Check.** The artifact comes from sampling, not scene geometry.

## Working Method

1. State the desired output and coordinate, label, state, or metric space.
2. Name the assumptions that make the chosen model legal.
3. Compute one representative artifact by hand: a table, residual, mask, cost, or trace.
4. Compare the result with the declared task metric.
5. Report one failure mode and the evidence that would reveal it.

## Practice

1. **routine.** Project `(0.3,0.2,3)` with `fx=600`, `fy=600`, `cx=320`, `cy=240` and identity pose. Solution: Normalized coordinates are `(0.1,0.0667)`, so the pixel is approximately `(380,280)`.
2. **conceptual.** Why must a metric measurement name calibration? Solution: Pixel distances depend on focal length, depth, distortion, and pose; calibration supplies the map from pixels to rays or metric geometry.
3. **derivation.** Show how radial distortion changes normalized coordinate `(0.5,0.4)` with `k1=-0.1`. Solution: `r^2=0.41`, factor `0.959`; the distorted point is about `(0.4795,0.3836)`.
4. **synthesis.** Plan a phone-camera capture for measuring a flat poster. Solution: Calibrate intrinsics/distortion, photograph a known planar target, estimate pose or homography, undistort, and report residuals and scale.
5. **error-diagnosis.** Residuals are small at the center and large at corners. What is likely missing? Solution: The lens distortion model or its calibration coverage is inadequate.

## Common Failure Mode

The recurring failure is treating pixels as geometry before declaring the camera model. Repair it by writing the projection chain and one residual check before measuring.

## Replies

To the first objection: libraries are useful after the model and checks are named; otherwise their output is hard to audit. To the second: learned systems still rely on visual data assumptions, losses, metrics, and failure analysis. To the third: plausible pictures can hide wrong coordinates, labels, identities, scale, or uncertainty.

---
title: Image Formation
status: tested
sources:
  - computer-vision-repo-derived ch.1
kg_deps:
  def:computer-vision-image-formation: []
  thm:computer-vision-image-formation-test:
    - def:computer-vision-image-formation
exports:
  - def:computer-vision-image-formation
  - thm:computer-vision-image-formation-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use image formation as a real computer-vision tool rather than a vocabulary list?

## Objections

One objection says practical vision systems only need code and data. Another says modern learned models make classical models optional. A third says visual inspection is enough when outputs look plausible.

## On The Contrary

A vision result is trustworthy only when image evidence, model assumptions, and task metrics agree.

## Main Answer

> [!def] Computer Vision Image Formation {#def:computer-vision-image-formation}
> A pinhole camera first maps a world point into camera coordinates, `X_c = R X_w + t = (X,Y,Z)`, then divides by depth: `(x_n,y_n)=(X/Z,Y/Z)`. Intrinsics convert normalized coordinates to pixels: `u=f_x x_n+s y_n+c_x`, `v=f_y y_n+c_y`, or `x ~ K [R | t] X_w`.

> [!thm] Computer Vision Image Formation Test {#thm:computer-vision-image-formation-test}
> A solution for image formation is complete when it states the output, assumptions, computation, and a task-specific verification check.
> [!proof]
> The output determines what evidence counts. The assumptions determine which equations or algorithms are legal. The computation gives a candidate result. The metric, residual, or diagnostic check decides whether the result answers the intended vision task.

Load-bearing ideas:

- pinhole projection
- intrinsic matrix
- extrinsic pose
- homogeneous coordinates
- radial distortion
- irradiance sampling
- color channels
- sensor noise

A pinhole camera first maps a world point into camera coordinates, `X_c = R X_w + t = (X,Y,Z)`, then divides by depth: `(x_n,y_n)=(X/Z,Y/Z)`. Intrinsics convert normalized coordinates to pixels: `u=f_x x_n+s y_n+c_x`, `v=f_y y_n+c_y`, or `x ~ K [R | t] X_w`.

The geometric model must be paired with a photometric model. Pixels integrate irradiance over sensor area, exposure time, and wavelength band. Blur, aliasing, shot noise, read noise, demosaicing, and white balance can change values before later algorithms see them.

With `K=[[800,0,320],[0,800,240],[0,0,1]]` and `X_c=(0.10,-0.05,2.00)`, normalized coordinates are `(0.05,-0.025)`, so the pixel is `(360,220)`. Radial distortion can then move this ideal point by `x_d=x_n(1+k1 r^2+k2 r^4)` and `y_d=y_n(1+k1 r^2+k2 r^4)`.

The check is in pixels and units: positive depth, stated image-coordinate convention, focal length in pixels, and distortion/noise assumptions before metric measurement.

A common failure is subtracting two pixel x-coordinates and calling the result a world width. Without depth, calibration, plane geometry, or scale, that is only an image measurement.

Figure note: Draw camera center, image plane, principal point `(c_x,c_y)`, depth division, and final pixel `(u,v)`.

> [!example] Routine construction {#ex:01-image-formation-routine}
> **Problem.** Project a calibrated 3D point.
>
> **Setup.** Use `K=[[800,0,320],[0,800,240],[0,0,1]]`, `R=I`, `t=0`, and `X_c=(0.10,-0.05,2.00)`.
>
> **Steps.**
>
> 1. Divide by depth.
> 2. Apply intrinsics.
> 3. Check pixel units.
>
> **Answer.** The pixel is `(360,220)`.
>
> **Check.** Principal-point offset is added after depth division.

> [!example] Diagnostic check {#ex:01-image-formation-diagnostic}
> **Problem.** Diagnose failed metric measurement.
>
> **Setup.** A student measures object width by subtracting image x-coordinates.
>
> **Steps.**
>
> 1. Separate pixel and world distance.
> 2. Name missing focal length, depth, plane, or scale.
> 3. Check distortion.
>
> **Answer.** Pixel separation alone is not metric width.
>
> **Check.** The repair states camera geometry first.

## Working Method

1. State the target output and coordinate, label, or state space.
2. Name assumptions that make the selected model legal.
3. Compute with units, thresholds, residuals, and confidence visible.
4. Compare against a task metric and at least one failure case.
5. Report uncertainty, rejected evidence, or boundary conditions.

## Practice

1. **routine.** Compute `u,v` for `K=[[600,0,300],[0,600,200],[0,0,1]]` and `X_c=(0.2,0.1,4)`. Solution: Normalized coordinates are `(0.05,0.025)`, so `(u,v)=(330,215)`.
2. **conceptual.** Explain why doubling depth halves apparent size. Solution: Projection divides lateral coordinates by depth, so `X/Z` and `Y/Z` are halved.
3. **derivation.** Derive the pixel equations from `x ~ K [R|t] X_w` for a point already in camera coordinates. Solution: Divide by `Z`, then multiply by `K`: `u=f_x X/Z+sY/Z+c_x`, `v=f_y Y/Z+c_y`.
4. **synthesis.** List checks before measuring a door width from one photo. Solution: Calibration or plane homography, distortion correction, endpoint uncertainty, and known scale/depth.
5. **error-diagnosis.** A wide-angle image curves straight wall edges. What failed? Solution: Radial distortion was ignored; undistort or use distorted-ray geometry.

## Common Failure Mode

The common failure is choosing an algorithm before naming image evidence and output contract. The repair is to write a one-sentence task statement: input data, assumed model, computed output, and acceptance metric.

## Replies

To the first objection: implementation is necessary, but model checks explain when code output means anything. To the second: learned models still use image formation, geometry, data splits, losses, and metrics. To the third: plausible pictures can hide wrong coordinates, labels, identities, scale, or uncertainty.

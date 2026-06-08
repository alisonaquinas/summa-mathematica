---
title: Radon Transform And Sinograms
status: drafted
sources:
  - computational-imaging-source-notes section-radon-transform-and-sinograms
kg_deps: []
exports:
  - def:computational-imaging-radon-transform-and-sinograms
  - thm:computational-imaging-radon-transform-and-sinograms
---

<!-- markdownlint-disable MD028 -->

## Question

What does a CT scanner measure before reconstruction turns the measurements into
an image?

## Learning Targets

- Define the x-ray/Radon transform as a family of line integrals.
- Read a sinogram as detector coordinate versus projection angle.
- Identify which geometric parameters belong to the projection model.
- Predict the sinogram of a point object and a centered disk.
- Explain why missing angles and truncated detectors are inverse-problem defects,
  not display defects.

## Prerequisites

This chapter uses multivariable integration, dot products, rotations, and basic
Fourier vocabulary. Its source ID is
`computational-imaging-source-notes section-radon-transform-and-sinograms`.

## Opening Problem

Suppose an object contains one small dense bead at location `(a, b)`. A
parallel-beam scanner rotates around the object and records line integrals.
Where does the bead appear in the data?

The bead does not appear as a bead. At angle `theta`, the detector coordinate is

```text
s(theta) = a cos(theta) + b sin(theta).
```

As `theta` changes, this trace is sinusoidal. That is the first reason CT raw
data are called a sinogram.

## Core Definitions

> [!def] X-Ray Transform And Sinogram {#def:computational-imaging-radon-transform-and-sinograms}
> For an attenuation function `f(x, y)`, the parallel-beam Radon transform is
>
> ```text
> (R f)(theta, s) =
>   integral over x cos(theta)+y sin(theta)=s of f(x, y) dl.
> ```
>
> The function `(theta, s) -> (R f)(theta, s)` is the ideal sinogram. A sampled
> sinogram stores these values at finitely many angles and detector locations.

The x-ray transform is the same modeling idea in geometric language: integrate
the object along rays. In two-dimensional parallel-beam CT, rays are indexed by
angle `theta` and signed distance `s` from the origin. In fan-beam and cone-beam
systems, rays are indexed by source position and detector coordinate instead.

> [!thm] Sinogram Geometry Test {#thm:computational-imaging-radon-transform-and-sinograms}
> A data array is a CT sinogram only after each entry is tied to a ray or line
> through object space. Reordering, resampling, or truncating the array changes
> the inverse problem because it changes the set of line integrals available.

## Projection Geometry

For a fixed `theta`, all lines perpendicular to

```text
n_theta = (cos(theta), sin(theta))
```

are scanned by changing `s`. The line itself is

```text
{r : r dot n_theta = s}.
```

The tangent direction is

```text
t_theta = (-sin(theta), cos(theta)).
```

A useful parametrization is

```text
r(u) = s n_theta + u t_theta.
```

Then

```text
(R f)(theta, s) = integral f(s n_theta + u t_theta) du.
```

This formula makes the boundary of the model explicit. If the object support is
inside a disk, the integral is effectively over a finite interval. If the
detector does not cover all needed `s`, the data are truncated.

## Worked Example: A Disk

Let `f(x, y) = mu` inside the disk `x^2 + y^2 <= rho^2` and zero outside. For a
line at distance `|s| <= rho` from the center, the chord length through the disk
is

```text
2 sqrt(rho^2 - s^2).
```

Therefore

```text
(R f)(theta, s) = 2 mu sqrt(rho^2 - s^2),  |s| <= rho,
(R f)(theta, s) = 0,                       |s| > rho.
```

The result does not depend on `theta` because the disk is rotationally
symmetric. If a measured centered-disk sinogram varies strongly with angle, the
object is not centered, the scanner has angle-dependent gain, or the geometry
has been modeled incorrectly.

## Worked Example: A Point Object

For an ideal point at `r_0 = (a, b)`, the sinogram is concentrated on

```text
s = r_0 dot n_theta = a cos(theta) + b sin(theta).
```

This is not a normal function; it is an idealized distribution. A real small
bead produces a narrow ridge rather than an infinitely thin curve. The example
is still useful because it predicts how object location maps to sinogram shape.

## Reconstruction Consequences

The inverse problem asks for `f` from samples of `R f`. The sampling pattern
matters:

- Full angular coverage supports standard analytic reconstruction.
- Missing-angle data lose directional information and create elongated
  artifacts.
- Detector truncation loses rays through the outside of the support.
- Sparse angles make the inverse problem more dependent on regularization.

These are not numerical annoyances. They are properties of the operator.

## Standard Workflow

1. Specify the ray family and coordinate convention.
2. Map each detector bin to a line or ray through object space.
3. Decide whether the data are line integrals, log-transformed transmission
   data, or raw counts.
4. Check angular coverage, detector coverage, and object support assumptions.
5. Choose analytic or iterative reconstruction according to those assumptions.

## Common Failure Modes

- Treating rows and columns of a sinogram as ordinary image axes.
- Forgetting that `theta` and `theta + pi` encode the same unoriented line with
  reversed `s`.
- Applying parallel-beam formulas to fan-beam data without rebinning or changing
  the geometry.
- Ignoring missing-angle geometry and blaming all artifacts on noise.

## Exercises

1. Derive the point-object trace `s(theta)` for a point at `(-1, 2)`.
2. Compute the Radon transform of a centered disk with `rho = 3` and `mu = 2` at
   `s = 0`, `s = 1`, and `s = 4`.
3. Explain why a vertical edge creates strong sinogram variation near horizontal
   ray normals.
4. State the difference between detector truncation and missing projection
   angles.
5. For a pixel basis, describe what the matrix entry `a_ij` should measure for
   a parallel-beam ray.

## Source Notes

Primary source lane: `docs/computational-imaging-source-notes.md`, especially
the analytical tomography and Radon-transform geometry lane. No restricted source
prose is copied.

## Notebook Figures

![phantom; sinogram](../../figures/src/notebook-02-radon-transform-and-sinograms-01.png)

*Figure 1. Generated by `computational-imaging/notebooks/built/02-radon-transform-and-sinograms.ipynb` to visualize the chapter's computational companion.*

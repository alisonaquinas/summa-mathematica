---
title: CT System Geometries
status: drafted
sources:
  - computational-imaging-source-notes section-ct-system-geometries
kg_deps: []
exports:
  - def:computational-imaging-ct-system-geometries
  - thm:computational-imaging-ct-system-geometries
---

<!-- markdownlint-disable MD028 -->

## Question

How does scanner geometry change the forward operator before any reconstruction
algorithm is chosen?

## Learning Targets

- Distinguish parallel-beam, fan-beam, and cone-beam ray families.
- Convert between source-detector parameters and object-space rays.
- Explain why rebinning is a model change, not just a data-format change.
- Identify when two-dimensional slice formulas fail for three-dimensional data.
- Choose an operator/backprojector pair that matches the acquisition geometry.

## Prerequisites

This chapter assumes the Radon-transform and FBP chapters. Its source ID is
`computational-imaging-source-notes section-ct-system-geometries`.

## Opening Problem

A reconstruction program expects projections indexed by `(theta, s)`, but the
scanner records detector bin `u` from a rotating source at position `S(beta)`.
Treating `u` as `s` is wrong. The data may still be line integrals, but the lines
are indexed by source angle and detector position, not by parallel-beam normal
and signed distance.

## Core Definitions

> [!def] CT Geometry {#def:computational-imaging-ct-system-geometries}
> A CT system geometry is a rule that maps acquisition coordinates to rays
> through object space. Parallel-beam geometry indexes lines by `(theta, s)`.
> Fan-beam geometry indexes rays by source angle and detector coordinate.
> Cone-beam geometry indexes rays by a three-dimensional source position and a
> two-dimensional detector coordinate.

> [!thm] Geometry Consistency Test {#thm:computational-imaging-ct-system-geometries}
> A projector, backprojector, filter, and statistical weight model must use the
> same ray geometry. If the forward model uses fan-beam rays and the adjoint uses
> parallel-beam rays, the reconstruction objective is not the one being solved.

## Parallel-Beam Geometry

Parallel-beam CT uses all lines with a common normal direction at each angle:

```text
r dot n_theta = s,
n_theta = (cos(theta), sin(theta)).
```

It is analytically clean because each projection is a set of parallel line
integrals. The sinogram has axes `theta` and `s`, and FBP applies directly under
the assumptions of the previous chapter.

Parallel-beam geometry is often a mathematical idealization. Many scanners
collect fan-beam or cone-beam data and then either reconstruct with a matching
formula or rebin into approximate parallel-beam samples.

## Fan-Beam Geometry

In fan-beam CT a point source rotates around the object. At source angle `beta`,
each detector bin defines a ray from source point `S(beta)` to detector point
`D(beta, u)`. The forward model is

```text
y(beta, u) = integral over segment/ray S(beta) -> D(beta,u) of mu(r) dl.
```

A common two-dimensional parameter is fan angle `gamma`, the angle between the
central ray and an off-center ray. The same object-space line can be described
by parallel parameters

```text
theta = beta + gamma,
s = R sin(gamma)
```

up to sign and convention, where `R` is source-to-isocenter distance. The
important point is not the exact convention but the dependence: equal detector
steps in fan angle are not automatically equal steps in parallel `s`.

## Cone-Beam Geometry

Cone-beam CT uses a two-dimensional detector and a three-dimensional cone of
rays from each source position. A ray is indexed by

```text
S(beta) + t (D(beta, u, v) - S(beta)),  t >= 0.
```

Cone-beam data are not just stacked fan-beam slices unless the acquisition and
object satisfy special assumptions. The vertical detector coordinate couples to
three-dimensional structure. Approximate algorithms can work well in practice,
but the model should state when it is exact, approximate, or heuristic.

## Worked Example: Ray Matrix Entry

Let a two-dimensional object be represented by square pixels. In fan-beam
geometry, row `i` of `A` corresponds to a source-detector pair. For pixel `j`,

```text
a_ij approx length(ray_i intersect pixel_j).
```

The same row in cone-beam geometry for voxels uses intersection length through a
voxel. A detector blur model could spread one physical ray across nearby bins,
changing `A` from pure intersection lengths to a weighted mixture.

The backprojector must distribute a residual `z_i` along the same ray with the
same weights. If the projector uses Siddon-style intersection lengths but the
backprojector paints unweighted pixels, the pair is not adjoint.

## Rebinning Workflow

Rebinning converts measured samples from one coordinate system into another.
For fan-to-parallel rebinning:

1. Map each fan sample `(beta, gamma)` to a parallel line `(theta, s)`.
2. Interpolate the fan data onto a desired parallel grid.
3. Carry the interpolation weights into the noise model when statistical
   accuracy matters.
4. Apply a parallel-beam reconstruction formula only after the mapped data cover
   the needed angles and detector coordinates.

Rebinning may introduce blur and correlated noise. It is useful, but it is not
free.

## Common Failure Modes

- Applying a two-dimensional FBP formula to cone-beam data without checking the
  axial approximation.
- Ignoring magnification: detector spacing and object-space spacing are not the
  same in fan-beam geometry.
- Using geometric weights in the projector but not in the backprojector.
- Treating interpolation after rebinning as if it preserved independent noise.
- Forgetting that helical, circular, and limited-angle trajectories have
  different completeness properties.

## Exercises

1. Draw the ray family for parallel-beam and fan-beam CT and label the
   acquisition parameters.
2. Explain why a fan-beam detector bin is not usually a parallel-beam detector
   coordinate.
3. For a pixel basis, state the system-matrix entry for a ray-intersection
   model.
4. Give one reason cone-beam reconstruction is a three-dimensional problem.
5. State an adjointness test for a fan-beam projector/backprojector pair.

## Source Notes

Primary source lane: `docs/computational-imaging-source-notes.md`, especially
the CT geometry and scanner-system portions. No restricted source prose is
copied.

---
title: Riemannian Metrics
status: drafted
sources:
  - differential-geometry-source-notes section-riemannian-metrics
kg_deps: []
exports:
  - def:differential-geometry-riemannian-metrics
  - thm:differential-geometry-riemannian-metrics
---

<!-- markdownlint-disable MD028 -->

## Question

What extra structure lets a manifold measure lengths, angles, gradients, and volumes?

## Learning Targets

- Use metrics as a load-bearing idea in examples and checks.
- Use length as a load-bearing idea in examples and checks.
- Use volume as a load-bearing idea in examples and checks.
- Connect coordinate computations to geometric meaning.
- Diagnose one boundary case where the chapter tool does not apply.

## Prerequisites

Use the book prerequisites: calculus, linear algebra, and topology. The prose is clean-room synthesis from the indexed source lane and does not use restricted source caches.

## Motivation

A smooth manifold has calculus but no intrinsic measurement. A Riemannian metric assigns a smoothly varying positive definite inner product to tangent spaces. In coordinates it becomes a matrix, but the inner product is the invariant object.

## Core Definitions

> [!def] Riemannian Metrics Core Object {#def:differential-geometry-riemannian-metrics}
> A Riemannian metric is a smooth symmetric positive definite covariant 2-tensor g. Curve length is the integral of sqrt(g(gamma',gamma')) dt. Volume density in coordinates is sqrt(det(g_ij)) dx^1...dx^n.

> [!thm] Riemannian Metrics Working Test {#thm:differential-geometry-riemannian-metrics}
> Compute metric quantities by writing g_ij, evaluating on tangent vectors, and using sqrt(det g_ij) for volume. Positive definiteness must hold at each point.

## Working Method

1. Write the metric matrix.
2. Check symmetry and positive definiteness.
3. Insert curve velocity for length.
4. Compute determinant for volume.
5. Separate bad coordinates from bad geometry.

## Worked Example

> [!ex] Euclidean Metric In Polar Coordinates {#ex:differential-geometry-riemannian-metrics}
> Problem: Express dx^2+dy^2 in polar coordinates.
> Setup: Use x=r cos theta and y=r sin theta.
> Steps:
> 1. Compute dx=cos theta dr-r sin theta dtheta.
> 2. Compute dy=sin theta dr+r cos theta dtheta.
> 3. Expand dx^2+dy^2 and cancel cross terms.
> 4. Get g=dr^2+r^2 dtheta^2.
> Answer: The speed is sqrt((r')^2+r^2(theta')^2) and area density is r dr dtheta for r>0.
> Check: Degeneracy at r=0 is coordinate failure, not failure of the Euclidean metric.

## Second Example

On S^2, the induced metric in spherical coordinates is dphi^2+sin^2(phi)dtheta^2. Longitude directions shrink near the poles because the theta coefficient is sin^2(phi).

## Teaching Details

The polar metric computation should be expanded line by line. The expressions for dx and dy have cross terms, but those terms cancel in dx^2+dy^2. The result dr^2+r^2 dtheta^2 says radial motion has unit cost while angular motion costs r times angular speed.

This turns directly into curve length. For gamma(t)=(r(t),theta(t)), the squared speed is (r')^2+r^2(theta')^2. A circle r=R therefore has speed R|theta'| and circumference 2 pi R. The metric formula is not a static matrix; it is a measuring device.

Volume follows from the same matrix. The determinant of diag(1,r^2) is r^2, so the area density is r dr dtheta for r>0. The factor r is the familiar polar Jacobian, now understood as metric volume.

Routing check: smooth manifolds give differentiability, not distance. If a problem asks for length, angle, gradient, or volume, the metric is not optional.

## Nonexamples And Failure Modes

A symmetric form with negative directions is not Riemannian. A semidefinite form is not a metric. Coordinate coefficients can look singular when the chart fails.

## Study Routine

A reliable way to study this chapter is to keep three columns on the page. In the first column, write the geometric object and the base point or domain. In the second column, write the coordinate expression or algebraic test. In the third column, write the invariant conclusion. For this chapter the three recurring entries are `metrics`, `length`, and `volume`. The point of the table is to stop formulas from floating away from the geometry they represent.

When reading a proof, underline the exact hypothesis that permits the main theorem or construction. If the proof uses `metrics`, identify where it is introduced. If it uses `length`, identify the computation that verifies it. If it uses `volume`, state whether it is a definition, a theorem output, or a continuation structure. This habit catches most false applications.

When solving exercises, finish with a one-sentence diagnostic: what would break if the main hypothesis were removed? This diagnostic is often more valuable than the computation itself, because it tells the learner why the chapter exists.

## Exercises

1. Compute length of r=R, theta=t, for 0<=t<=2 pi.
2. Compute area of a polar rectangle.
3. Show dx^2+e^{2x}dy^2 is Riemannian.
4. Find grad x in the Euclidean metric.
5. Explain why [[1,0],[0,-1]] is not Riemannian.

## Source Notes

Source lane: `differential-geometry-source-notes section-riemannian-metrics`. This chapter uses the lane for topic boundaries only and gives independent worked mathematics.

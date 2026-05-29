---
title: Curvature
status: drafted
sources:
  - differential-geometry-source-notes section-curvature
kg_deps: []
exports:
  - def:differential-geometry-curvature
  - thm:differential-geometry-curvature
---

<!-- markdownlint-disable MD028 -->

## Question

What does curvature measure after a connection defines parallel transport?

## Learning Targets

- Use Riemann tensor as a load-bearing idea in examples and checks.
- Use Ricci curvature as a load-bearing idea in examples and checks.
- Use sectional curvature as a load-bearing idea in examples and checks.
- Connect coordinate computations to geometric meaning.
- Diagnose one boundary case where the chapter tool does not apply.

## Prerequisites

Use the book prerequisites: calculus, linear algebra, and topology. The prose is clean-room synthesis from the indexed source lane and does not use restricted source caches.

## Motivation

Curvature measures the failure of covariant derivatives to commute and the failure of parallel transport around small loops to return vectors unchanged. The Riemann tensor is full data; sectional and Ricci curvature are contractions or summaries.

## Core Definitions

> [!def] Curvature Core Object {#def:differential-geometry-curvature}
> R(X,Y)Z=nabla_Xnabla_YZ-nabla_Ynabla_XZ-nabla_[X,Y]Z. Sectional curvature is g(R(u,v)v,u) divided by the squared area of u,v. Ricci curvature is a trace of R in an orthonormal frame.

> [!thm] Curvature Working Test {#thm:differential-geometry-curvature}
> Curvature is tensorial. Use convenient frames or coordinates at a point, but final values are coordinate-independent. Nonzero connection coefficients alone do not imply nonzero curvature.

## Working Method

1. Choose the connection.
2. Compute R from the definition or coordinate formula.
3. Use tensoriality to simplify at a point.
4. For sectional curvature, choose a tangent 2-plane.
5. For Ricci, trace over an orthonormal frame.

## Worked Example

> [!ex] Unit Sphere Sectional Curvature {#ex:differential-geometry-curvature}
> Problem: Compute the sectional curvature of the unit 2-sphere.
> Setup: At a point choose an orthonormal tangent pair e1,e2.
> Steps:
> 1. For the unit sphere, R(e1,e2)e2=e1 under this convention.
> 2. The numerator g(R(e1,e2)e2,e1) is 1.
> 3. The denominator is the squared area of the e1,e2 parallelogram, also 1.
> 4. Thus K(e1,e2)=1.
> Answer: The unit sphere has constant sectional curvature 1; radius a gives curvature 1/a^2.
> Check: Curvature sign depends on convention, so state the R convention.

## Second Example

The Euclidean plane in polar coordinates has nonzero Christoffel symbols, but its curvature components cancel to zero. This is the clean test separating coordinate acceleration from intrinsic curvature.

## Teaching Details

Curvature appears only after a connection exists. The operator R(X,Y)Z compares two orders of covariant differentiation and corrects by the bracket [X,Y]. This correction is what makes the result tensorial rather than a coordinate accident.

The unit sphere example gives a model value. For an orthonormal tangent pair, the numerator of sectional curvature is the component of R(e1,e2)e2 in the e1 direction. On the unit sphere that value is 1, and the denominator is also 1. Scaling the sphere by radius a scales curvature to 1/a^2.

Ricci curvature is a trace, not a new kind of local bending. In dimension two it is equivalent to Gaussian curvature through Ric=K g. In higher dimensions, it averages sectional curvatures through a direction and therefore loses information about individual planes.

Routing check: do not infer curvature from nonzero Christoffel symbols. First compute the curvature tensor or use a theorem identifying the model space.

## Nonexamples And Failure Modes

Curvature is not the same as bending in a drawing. Christoffel symbols are not tensors. Contracting to Ricci loses information in dimensions at least three.

## Study Routine

A reliable way to study this chapter is to keep three columns on the page. In the first column, write the geometric object and the base point or domain. In the second column, write the coordinate expression or algebraic test. In the third column, write the invariant conclusion. For this chapter the three recurring entries are `Riemann tensor`, `Ricci curvature`, and `sectional curvature`. The point of the table is to stop formulas from floating away from the geometry they represent.

When reading a proof, underline the exact hypothesis that permits the main theorem or construction. If the proof uses `Riemann tensor`, identify where it is introduced. If it uses `Ricci curvature`, identify the computation that verifies it. If it uses `sectional curvature`, state whether it is a definition, a theorem output, or a continuation structure. This habit catches most false applications.

When solving exercises, finish with a one-sentence diagnostic: what would break if the main hypothesis were removed? This diagnostic is often more valuable than the computation itself, because it tells the learner why the chapter exists.

## Exercises

1. Explain why R is linear over functions in each slot.
2. Interpret the denominator of sectional curvature as squared area.
3. State sectional curvature of Euclidean and hyperbolic space.
4. Show Ric=K g in dimension two.
5. Explain why coordinates can simplify curvature at one point but not erase it on a neighborhood.

## Source Notes

Source lane: `differential-geometry-source-notes section-curvature`. This chapter uses the lane for topic boundaries only and gives independent worked mathematics.

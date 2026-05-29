---
title: Connections And Geodesics
status: drafted
sources:
  - differential-geometry-source-notes section-connections-and-geodesics
kg_deps: []
exports:
  - def:differential-geometry-connections-and-geodesics
  - thm:differential-geometry-connections-and-geodesics
---

<!-- markdownlint-disable MD028 -->

## Question

How can vector fields be differentiated when tangent spaces at nearby points differ?

## Learning Targets

- Use Levi-Civita connection as a load-bearing idea in examples and checks.
- Use geodesics as a load-bearing idea in examples and checks.
- Use parallel transport as a load-bearing idea in examples and checks.
- Connect coordinate computations to geometric meaning.
- Diagnose one boundary case where the chapter tool does not apply.

## Prerequisites

Use the book prerequisites: calculus, linear algebra, and topology. The prose is clean-room synthesis from the indexed source lane and does not use restricted source caches.

## Motivation

A connection supplies a rule for differentiating vector fields along vector fields. A Riemannian metric selects the Levi-Civita connection, characterized by zero torsion and metric compatibility. Geodesics are curves whose velocity transports parallel along itself.

## Core Definitions

> [!def] Connections And Geodesics Core Object {#def:differential-geometry-connections-and-geodesics}
> A connection nabla assigns nabla_XY, linear in X and satisfying the Leibniz rule in Y. The Levi-Civita connection is the unique torsion-free, metric-compatible connection of a Riemannian metric. A geodesic satisfies nabla_{gamma'}gamma'=0.

> [!thm] Connections And Geodesics Working Test {#thm:differential-geometry-connections-and-geodesics}
> In coordinates, Christoffel symbols encode nabla. A curve x^k(t) is geodesic when x^k''+Gamma^k_{ij}x^i'x^j'=0 for all k.

## Working Method

1. Start from g_ij and g^{ij}.
2. Compute Gamma^k_{ij} from metric derivatives.
3. Insert the symbols into the geodesic equation.
4. For parallel transport solve nabla_{gamma'}V=0.
5. Do not read curvature from symbols alone.

## Worked Example

> [!ex] Polar Christoffel Symbols {#ex:differential-geometry-connections-and-geodesics}
> Problem: Compute the Levi-Civita symbols for the Euclidean plane in polar coordinates.
> Setup: Use g=dr^2+r^2 dtheta^2.
> Steps:
> 1. The inverse metric is diag(1,1/r^2).
> 2. Only partial_r g_{theta theta}=2r is nonzero.
> 3. Compute Gamma^r_{theta theta}=-r.
> 4. Compute Gamma^theta_{r theta}=Gamma^theta_{theta r}=1/r.
> Answer: The symbols are nonzero in polar coordinates even though the Euclidean plane is flat.
> Check: Nonzero Christoffel symbols do not imply curvature.

## Second Example

The polar geodesic equations are r''-r(theta')^2=0 and theta''+2(r'/r)theta'=0. Straight radial lines satisfy these equations away from r=0; circles r=R generally do not.

## Teaching Details

The polar Christoffel symbols are a good stress test because the underlying geometry is flat while the coordinate basis changes. The symbol Gamma^r_{theta theta}=-r records the inward acceleration of the angular coordinate curve. The symbols Gamma^theta_{r theta}=Gamma^theta_{theta r}=1/r record the changing scale of the theta direction.

The geodesic equation then separates coordinate acceleration from geometric straightness. A radial line with constant theta and r''=0 is a geodesic away from the polar singularity. A coordinate circle has r constant and theta changing, so the radial equation becomes -r(theta')^2=0, which fails unless the curve is stationary.

Parallel transport is the same comparison problem in first-order form. Along a curve, solve nabla_{gamma'}V=0. In Cartesian Euclidean coordinates this means constant components, but in polar coordinates the basis itself turns, so parallel components satisfy a nontrivial system.

Routing check: use a connection when comparing tangent vectors at different points. Use the Levi-Civita connection when a Riemannian metric is meant to determine that comparison.

## Nonexamples And Failure Modes

A connection is extra structure unless supplied by a metric. Coordinate basis vectors can change even in flat space. Parallel components in one coordinate system need not be constant in another.

## Study Routine

A reliable way to study this chapter is to keep three columns on the page. In the first column, write the geometric object and the base point or domain. In the second column, write the coordinate expression or algebraic test. In the third column, write the invariant conclusion. For this chapter the three recurring entries are `Levi-Civita connection`, `geodesics`, and `parallel transport`. The point of the table is to stop formulas from floating away from the geometry they represent.

When reading a proof, underline the exact hypothesis that permits the main theorem or construction. If the proof uses `Levi-Civita connection`, identify where it is introduced. If it uses `geodesics`, identify the computation that verifies it. If it uses `parallel transport`, state whether it is a definition, a theorem output, or a continuation structure. This habit catches most false applications.

When solving exercises, finish with a one-sentence diagnostic: what would break if the main hypothesis were removed? This diagnostic is often more valuable than the computation itself, because it tells the learner why the chapter exists.

## Exercises

1. Derive the polar geodesic equations.
2. Show Cartesian straight lines are Euclidean geodesics.
3. Compute Gamma for dx^2+e^{2x}dy^2.
4. State metric compatibility.
5. Explain why Christoffel symbols are not tensors.

## Source Notes

Source lane: `differential-geometry-source-notes section-connections-and-geodesics`. This chapter uses the lane for topic boundaries only and gives independent worked mathematics.

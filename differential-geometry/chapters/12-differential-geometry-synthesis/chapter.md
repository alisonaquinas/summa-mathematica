---
title: Differential Geometry Synthesis
status: drafted
sources:
  - differential-geometry-source-notes section-differential-geometry-synthesis
kg_deps: []
exports:
  - def:differential-geometry-differential-geometry-synthesis
  - thm:differential-geometry-differential-geometry-synthesis
---

<!-- markdownlint-disable MD028 -->

## Question

How should a learner choose between charts, tangents, forms, metrics, connections, and curvature?

## Learning Targets

- Use coordinate-free routing as a load-bearing idea in examples and checks.
- Use forms-curvature bridge as a load-bearing idea in examples and checks.
- Use continuation map as a load-bearing idea in examples and checks.
- Connect coordinate computations to geometric meaning.
- Diagnose one boundary case where the chapter tool does not apply.

## Prerequisites

Use the book prerequisites: calculus, linear algebra, and topology. The prose is clean-room synthesis from the indexed source lane and does not use restricted source caches.

## Motivation

Differential geometry is a stack of structures. Smooth structure gives calculus. Tangent and cotangent bundles give linearization. Forms give pullback and integration. Metrics give measurement. Connections give covariant differentiation. Curvature measures the obstruction left by the connection.

## Core Definitions

> [!def] Differential Geometry Synthesis Core Object {#def:differential-geometry-differential-geometry-synthesis}
> A differential-geometric route is a sequence of structures chosen by the question: smooth structure for differentiability, bundles for linearization, forms for integration, metrics for measurement, connections for transport, and curvature for second-order obstruction.

> [!thm] Differential Geometry Synthesis Working Test {#thm:differential-geometry-differential-geometry-synthesis}
> Use the weakest structure that answers the question honestly. Length needs a metric; geodesics need a connection; integrals over chains need forms and orientation; local smoothness may need only charts and rank tests.

## Working Method

1. Name the question before choosing tools.
2. List the structures already available.
3. Add only the structure the claim needs.
4. Compute in coordinates when useful.
5. State the invariant object represented by the computation.

## Worked Example

> [!ex] One Sphere, Many Structures {#ex:differential-geometry-differential-geometry-synthesis}
> Problem: Route common questions about S^2 to the right machinery.
> Setup: View S^2 as a smooth submanifold of R^3 with the induced metric.
> Steps:
> 1. Smoothness uses the regular value theorem for ||x||^2=1.
> 2. The tangent plane at p is p-perp.
> 3. Area uses a metric volume form or pulled-back 2-form.
> 4. Great circles and curvature use the Levi-Civita connection.
> Answer: The same object requires different structures depending on the question.
> Check: Coordinate-free language is not enough unless coordinate checks remain available.

## Second Example

Connection forms create the forms-curvature bridge. Locally, a connection can be written as a matrix-valued or Lie-algebra-valued 1-form. Curvature is a 2-form, schematically d omega plus a quadratic bracket term.

## Teaching Details

The synthesis chapter is a routing chapter. The same sphere can be a topological space, a smooth manifold, a regular level set, a Riemannian manifold, an oriented integration domain, and a constant-curvature model. The object has not changed; the question has.

A disciplined solution names the minimum structure needed. Smoothness of a map uses charts. Tangent planes use differentials. Area uses a metric volume form or a pulled-back 2-form. Geodesics use a connection, usually Levi-Civita. Curvature uses that connection again at second order.

The forms-curvature bridge is the main continuation point. In bundle language, a connection can be represented locally by a 1-form, and curvature becomes a 2-form. Thus exterior calculus and curvature theory are not separate endings; they meet in connections on vector bundles and principal bundles.

Routing check: if deleting a claimed structure does not affect the solution, the structure was not load-bearing. If deleting it makes the statement meaningless, name it explicitly before computing.

## Nonexamples And Failure Modes

Using too much structure hides assumptions. Using too little makes claims false. You cannot discuss distance from charts alone, or parallel transport without a connection, or de Rham periods without forms and cycles.

## Study Routine

A reliable way to study this chapter is to keep three columns on the page. In the first column, write the geometric object and the base point or domain. In the second column, write the coordinate expression or algebraic test. In the third column, write the invariant conclusion. For this chapter the three recurring entries are `coordinate-free routing`, `forms-curvature bridge`, and `continuation map`. The point of the table is to stop formulas from floating away from the geometry they represent.

When reading a proof, underline the exact hypothesis that permits the main theorem or construction. If the proof uses `coordinate-free routing`, identify where it is introduced. If it uses `forms-curvature bridge`, identify the computation that verifies it. If it uses `continuation map`, state whether it is a definition, a theorem output, or a continuation structure. This habit catches most false applications.

When solving exercises, finish with a one-sentence diagnostic: what would break if the main hypothesis were removed? This diagnostic is often more valuable than the computation itself, because it tells the learner why the chapter exists.

## Exercises

1. Route a smoothness question using no metric.
2. Explain why distance requires more than charts.
3. Route flux through a parametrized surface to forms.
4. Route loop holonomy to connections and curvature.
5. Build a dependency chain from manifold to curvature form.

## Source Notes

Source lane: `differential-geometry-source-notes section-differential-geometry-synthesis`. This chapter uses the lane for topic boundaries only and gives independent worked mathematics.

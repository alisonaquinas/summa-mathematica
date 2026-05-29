---
title: Smooth Manifolds
status: drafted
sources:
  - differential-geometry-source-notes section-smooth-manifolds
kg_deps: []
exports:
  - def:differential-geometry-smooth-manifolds
  - thm:differential-geometry-smooth-manifolds
---

<!-- markdownlint-disable MD028 -->

## Question

How do charts make calculus possible on spaces that are not open subsets of R^n?

## Learning Targets

- Use charts as a load-bearing idea in examples and checks.
- Use atlases as a load-bearing idea in examples and checks.
- Use smooth maps as a load-bearing idea in examples and checks.
- Connect coordinate computations to geometric meaning.
- Diagnose one boundary case where the chapter tool does not apply.

## Prerequisites

Use the book prerequisites: calculus, linear algebra, and topology. The prose is clean-room synthesis from the indexed source lane and does not use restricted source caches.

## Motivation

A manifold is local Euclidean calculus plus compatible coordinate changes. The compatibility is not decoration: it is what makes derivatives, smooth maps, tangent vectors, and later forms independent of the chosen coordinate dictionary.

## Core Definitions

> [!def] Smooth Manifolds Core Object {#def:differential-geometry-smooth-manifolds}
> A smooth n-manifold is a Hausdorff, second-countable space with charts to open subsets of R^n whose transition maps are smooth. A smooth map is one whose coordinate representations are smooth.

> [!thm] Smooth Manifolds Working Test {#thm:differential-geometry-smooth-manifolds}
> To prove a smooth manifold structure, cover by chart domains, check open coordinate images, and compute smooth transition maps. To prove smoothness of a map, check it in charts.

## Working Method

1. Identify the underlying topology and candidate chart domains.
2. Verify coordinate images are open Euclidean sets.
3. Compute transition maps on every overlap.
4. Check maps by composing with source and target charts.
5. Test a nonexample where coverage, openness, or smoothness fails.

## Worked Example

> [!ex] The Circle By Stereographic Charts {#ex:differential-geometry-smooth-manifolds}
> Problem: Give S^1 a smooth structure without one global angle coordinate.
> Setup: Use north and south stereographic chart domains on S^1.
> Steps:
> 1. The two domains S^1 without N and S^1 without S cover the circle.
> 2. Each projection is a bijection onto R.
> 3. On the overlap, the transition is t -> 1/t up to convention.
> 4. That transition is smooth wherever it is defined.
> Answer: The two charts form a smooth atlas, and maps into S^1 are smooth when all chart expressions are smooth.
> Check: A single angle coordinate misses a cut point, so it is not one global chart.

## Second Example

The graph y=abs(x) is locally a topological curve, but at the origin its usual parametrization has a corner. It is not a smooth embedded submanifold with the inherited structure because no smooth coordinate straightens the corner while preserving the ambient smooth structure.

## Teaching Details

The circle computation is a model for every later chart argument. First identify what the chart forgets: stereographic projection forgets the pole used for projection, so a second chart is required. Then identify what must agree on the overlap: two different real coordinates describe the same point of S^1, and their conversion is a smooth function on the overlap. The learner should write this conversion explicitly rather than saying the pictures are smooth.

A useful coordinate habit is to mark domains beside formulas. The map t -> 1/t is smooth on R without 0, not on all of R. That domain qualification is exactly why the overlap matters. Smoothness is always local, but not domain-free.

Geometrically, the atlas lets us do calculus on S^1 without choosing a permanent cut. A smooth map into S^1 is tested by looking at its chart coordinates near each point. A smooth map out of S^1 is tested by precomposing with chart inverses. Both tests reduce manifold calculus to ordinary Euclidean calculus while preserving the global shape.

Routing check: if a problem only asks whether a subset is open or connected, this chapter may be too much. If it asks whether derivatives make sense on a curved space, chart compatibility is load-bearing.

## Nonexamples And Failure Modes

A picture is not a chart. A bijection is not a chart without continuity, open image, and smooth compatible transitions. Local Euclidean behavior also does not imply one global coordinate.

## Study Routine

A reliable way to study this chapter is to keep three columns on the page. In the first column, write the geometric object and the base point or domain. In the second column, write the coordinate expression or algebraic test. In the third column, write the invariant conclusion. For this chapter the three recurring entries are `charts`, `atlases`, and `smooth maps`. The point of the table is to stop formulas from floating away from the geometry they represent.

When reading a proof, underline the exact hypothesis that permits the main theorem or construction. If the proof uses `charts`, identify where it is introduced. If it uses `atlases`, identify the computation that verifies it. If it uses `smooth maps`, state whether it is a definition, a theorem output, or a continuation structure. This habit catches most false applications.

When solving exercises, finish with a one-sentence diagnostic: what would break if the main hypothesis were removed? This diagnostic is often more valuable than the computation itself, because it tells the learner why the chapter exists.

## Exercises

1. Show R^n with the identity chart is a smooth manifold.
2. Build two slope charts on the projective line and compute the transition.
3. Explain why S^1 cannot have one global interval chart.
4. Check smoothness of F:S^1->R, F(x,y)=x, using stereographic charts.
5. Give one subset of R^2 that is locally not a one-manifold.

## Source Notes

Source lane: `differential-geometry-source-notes section-smooth-manifolds`. This chapter uses the lane for topic boundaries only and gives independent worked mathematics.

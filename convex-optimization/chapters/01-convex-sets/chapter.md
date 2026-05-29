---
title: Convex Sets
status: drafted
sources:
  - convex-optimization-source-notes section-convex-sets
kg_deps: []
exports:
  - def:convex-optimization-convex-sets
  - thm:convex-optimization-convex-sets
---

<!-- markdownlint-disable MD028 -->

## Question

How do convex combinations, cones, and separation turn geometric pictures into
certificates that can be checked by algebra?

## Learning Targets

- Test convexity from definitions, linear images, and intersections.
- Distinguish convex sets from cones and affine sets.
- Use a separating hyperplane as a certificate, not a drawing.
- Recognize when geometry should route forward to duality, KKT, or conic form.

## Prerequisites

This chapter assumes linear algebra, vector norms, affine subspaces, and basic
calculus at the level listed in `book.json`. It uses the local source index as a
boundary map and gives clean-room exposition; no restricted source prose is
copied or reconstructed.

## Motivation

Convex optimization begins with a geometric promise: if two feasible decisions
are allowed, then every mixture between them is allowed. That promise is strong.
It makes local certificates meaningful, turns infeasibility into separation, and
allows algorithms to move by averaging instead of by searching disconnected
regions.

A learner should not treat convexity as a visual property. The reliable test is
algebraic: choose two points in the set, choose a mixing weight between 0 and 1,
and prove that the mixture remains in the set.

## Core Definitions

> [!def] Convex Sets Core Object {#def:convex-optimization-convex-sets}
> A convex set in a real vector space is a set `C` such that for every `x, y in C`
> and every `theta` with `0 <= theta <= 1`, the point
> `theta x + (1 - theta)y` also lies in `C`.

> [!def] Cone {#def:convex-optimization-cone}
> A cone is a set `K` closed under nonnegative scaling: if `x in K` and
> `alpha >= 0`, then `alpha x in K`. A convex cone is also closed under
> addition, equivalently under nonnegative linear combinations.

> [!def] Separating Hyperplane Certificate {#def:convex-optimization-separation}
> A separating hyperplane certificate for a point `z` outside a convex set `C`
> is a nonzero vector `a` and scalar `b` such that `a dot x <= b` for every
> `x in C` while `a dot z > b`.

> [!thm] Convex Sets Working Test {#thm:convex-optimization-convex-sets}
> To prove that a set is convex, carry an arbitrary convex combination through
> the defining inequalities or equalities. To prove that a point is excluded
> from a closed convex set, seek a linear inequality that all feasible points
> satisfy and the point violates.

## Standard Workflow

1. Name the ambient vector space.
2. Write the set using equalities, inequalities, images, or hulls.
3. Test arbitrary convex combinations, not sample points.
4. If the set is a cone, check nonnegative scaling and addition.
5. For exclusion or infeasibility, look for a separating linear inequality.

## Worked Route: a feasible triangle and an excluded point

Let

```text
C = { (x1, x2) : x1 >= 0, x2 >= 0, x1 + x2 <= 1 }.
```

Take `u, v in C` and `0 <= theta <= 1`. The mixture
`w = theta u + (1 - theta)v` has nonnegative coordinates because each
coordinate is a convex combination of nonnegative numbers. Also

```text
w1 + w2
  = theta(u1 + u2) + (1 - theta)(v1 + v2)
  <= theta + (1 - theta)
  = 1.
```

Therefore `w in C`, so `C` is convex. The point `z = (0.8, 0.4)` is not in `C`.
The certificate is the inequality `x1 + x2 <= 1`: every feasible point satisfies
it, while `z1 + z2 = 1.2`.

## Cones And Positive Combinations

The nonnegative orthant `R_+^n` is a convex cone: nonnegative scaling preserves
nonnegative coordinates, and sums of nonnegative vectors remain nonnegative.
The unit ball is convex but not a cone, because scaling a point in the ball by
`alpha = 3` can leave the ball.

The affine line `{x : Ax = b}` is convex. It is a cone only when `b = 0`.
That distinction matters later: dual cones and conic programs use homogeneous
constraints, while affine constraints carry offsets.

## Boundary Cases And Nonexamples

The circle `{x in R^2 : ||x||_2 = 1}` is not convex. The points `(1,0)` and
`(-1,0)` lie on the circle, but their midpoint `(0,0)` does not. The disk
`{x : ||x||_2 <= 1}` is convex. The equality changed a boundary into a surface
with missing chords.

The union of two convex sets need not be convex. Two disjoint intervals are the
one-dimensional warning sign. Intersections of convex sets are always convex;
unions need an extra hypothesis.

## Route Selection

| Task | Route | Main check |
|---|---|---|
| Feasible region from linear inequalities | Convex set test | Convex combinations preserve each inequality |
| Homogeneous feasible region | Cone test | Nonnegative scaling and addition both hold |
| Excluding a point | Separation | Produce one violated valid inequality |
| Objective behavior | Convex functions | Move to epigraphs and Jensen inequalities |
| Optimality certificate | Duality or KKT | A supporting inequality becomes a multiplier |

> [!ex] Convex hull computation {#ex:convex-optimization-convex-sets-hull}
> **Problem.** Decide whether `(1,1)` lies in the convex hull of `(0,0)`,
> `(2,0)`, and `(0,2)`.
> **Setup.** A point is in the hull if it is a convex combination of the listed
> points.
> **Steps.**
> 1. Write `(1,1) = a(0,0) + b(2,0) + c(0,2)`.
> 2. Match coordinates: `2b = 1` and `2c = 1`.
> 3. Compute `b = c = 1/2`, so `a + b + c = 1` gives `a = 0`.
> 4. Check nonnegativity of all weights.
> **Answer.** Yes. The point is `0(0,0) + (1/2)(2,0) + (1/2)(0,2)`.
> **Check.** The answer is on the edge `x1 + x2 = 2`; no negative weight was
> used.

> [!ex] Cone nonexample {#ex:convex-optimization-convex-sets-cone-nonexample}
> **Problem.** Decide whether the line segment from `(1,0)` to `(0,1)` is a
> cone.
> **Setup.** The segment is convex, but cone status requires nonnegative
> scaling.
> **Steps.**
> 1. Note that `(1,0)` lies in the segment.
> 2. Scale it by `2` to get `(2,0)`.
> 3. Test membership in the segment equation `x1 + x2 = 1`.
> 4. Since `2 + 0 != 1`, the scaled point is outside.
> **Answer.** The segment is not a cone.
> **Check.** Convexity alone does not imply homogeneity.

## Exercises

1. Prove that an intersection of any family of convex sets is convex.
2. Give a separating inequality for `(2,2)` and the unit square `[0,1]^2`.
3. Decide whether `{x : Ax <= b, Cx = d}` is convex, and state which facts you
   used.

## Source Notes

- Primary index: `convex-optimization-source-notes section-convex-sets`.
- Source posture: clean-room synthesis from standard convex analysis and the
  repository source boundary; no restricted cache prose or examples used.

---
title: Convex Functions
status: drafted
sources:
  - convex-optimization-source-notes section-convex-functions
kg_deps: []
exports:
  - def:convex-optimization-convex-functions
  - thm:convex-optimization-convex-functions
---

<!-- markdownlint-disable MD028 -->

## Question

How do epigraphs, subgradients, and conjugates make a function usable in a
convex optimization model?

## Learning Targets

- Verify convexity by Jensen's inequality, epigraphs, or second derivatives.
- Use subgradients as global lower-bound certificates.
- Compute simple conjugates and interpret them as support functions.
- Route nonsmooth objectives toward subgradient or proximal methods.

## Prerequisites

This chapter assumes the convex-set language from Chapter 1, plus calculus and
linear algebra. The exposition is clean-room and uses the local source index
only as a boundary map.

## Motivation

A convex function is not just bowl-shaped. Its defining feature is that every
chord lies above the graph. Equivalently, the region above its graph is a convex
set. This shifts function questions into geometry: slopes become supporting
hyperplanes, and conjugates record all affine lower bounds at once.

## Core Definitions

> [!def] Convex Functions Core Object {#def:convex-optimization-convex-functions}
> A function `f : C -> R` on a convex set `C` is convex if
> `f(theta x + (1 - theta)y) <= theta f(x) + (1 - theta)f(y)` for all
> `x, y in C` and `0 <= theta <= 1`.

> [!def] Epigraph {#def:convex-optimization-epigraph}
> The epigraph of `f` is `epi f = { (x,t) : f(x) <= t }`. A function is convex
> exactly when its epigraph is a convex set.

> [!def] Subgradient {#def:convex-optimization-subgradient}
> A vector `g` is a subgradient of a convex function `f` at `x` if
> `f(y) >= f(x) + g dot (y - x)` for every `y` in the domain.

> [!def] Conjugate {#def:convex-optimization-conjugate}
> The Fenchel conjugate is `f*(s) = sup_x (s dot x - f(x))`. It records the best
> affine slope `s` can achieve against the function.

> [!thm] Convex Functions Working Test {#thm:convex-optimization-convex-functions}
> For differentiable convex `f`, the gradient inequality
> `f(y) >= f(x) + grad f(x) dot (y - x)` is both a first-order test and a global
> lower bound. For nonsmooth `f`, replace the gradient by any subgradient.

## Standard Workflow

1. Check that the domain is convex.
2. Pick a convexity test: Jensen, epigraph, Hessian, or composition rule.
3. If optimizing, find a subgradient or gradient lower bound.
4. If dualizing, compute or identify the conjugate.
5. Check boundary points where differentiability or domain closure may fail.

## Worked Route: absolute value and its conjugate

The function `f(x) = |x|` is convex on `R`. At `x = 0`, every `g in [-1,1]` is a
subgradient because `|y| >= g y` for all real `y`. At `x > 0`, the only
subgradient is `1`; at `x < 0`, the only subgradient is `-1`.

Now compute the conjugate:

```text
f*(s) = sup_x (s x - |x|).
```

If `|s| <= 1`, then `s x - |x| <= 0` for all `x`, and equality occurs at
`x = 0`; hence `f*(s) = 0`. If `s > 1`, take `x -> infinity`; then
`s x - x -> infinity`. If `s < -1`, take `x -> -infinity`; then
`s x + x -> infinity`. Thus

```text
f*(s) = 0 when |s| <= 1, and +infinity otherwise.
```

This is the indicator of the interval `[-1,1]`. The conjugate has turned a
nonsmooth penalty into a constraint on slopes.

## Smooth And Nonsmooth Tests

For twice differentiable `f`, convexity on a convex domain follows from a
positive semidefinite Hessian. For `f(x) = x^2 + 3x`, the Hessian is `2`, so
the function is convex. The minimum occurs where `2x + 3 = 0`, so
`x* = -3/2`.

For `f(x) = max(x, 0)`, no derivative exists at `0`, but the subdifferential is
`[0,1]`. That interval is not a defect; it is the set of all valid supporting
slopes at the kink.

## Boundary Cases And Nonexamples

The function `f(x) = -log x` is convex on `(0, infinity)`, but the domain is
open. Existence of a minimizer over an open feasible set is not automatic.
Convexity controls shape; compactness or coercivity controls attainment.

The function `x^3` is neither convex nor concave on all of `R`, even though it
is smooth. A derivative test must check the sign of the second derivative on
the whole domain, not at one point.

## Route Selection

| Task | Route | Main check |
|---|---|---|
| Prove a function is convex | Jensen, epigraph, Hessian | Domain is convex |
| Handle a kink | Subgradient | Global lower-bound inequality |
| Build a dual problem | Conjugate | Supremum is finite on the right slope set |
| Separate graph from lower bound | Epigraph support | Supporting hyperplane exists |
| Run an algorithm | First-order methods | Smoothness, Lipschitz, or nonsmooth bounds |

> [!ex] Epigraph test for a maximum {#ex:convex-optimization-convex-functions-epigraph}
> **Problem.** Prove that `f(x) = max(2x + 1, -x)` is convex.
> **Setup.** The epigraph is the intersection of two halfspaces in `(x,t)`.
> **Steps.**
> 1. Write `t >= max(2x + 1, -x)`.
> 2. Replace it by `t >= 2x + 1` and `t >= -x`.
> 3. Each inequality describes a halfspace.
> 4. Intersections of convex sets are convex.
> **Answer.** The epigraph is convex, so `f` is convex.
> **Check.** This route works for finite maxima of affine functions.

> [!ex] Subgradient optimality {#ex:convex-optimization-convex-functions-subgradient}
> **Problem.** Minimize `|x| + x/2` over `R`.
> **Setup.** A point minimizes a convex function when `0` belongs to its
> subdifferential.
> **Steps.**
> 1. For `x > 0`, the derivative is `1 + 1/2 > 0`.
> 2. For `x < 0`, the derivative is `-1 + 1/2 < 0`.
> 3. At `x = 0`, the subdifferential is `[-1,1] + 1/2`.
> 4. Since `0 in [-1/2, 3/2]`, the optimality condition holds.
> **Answer.** The minimizer is `x* = 0`.
> **Check.** The kink is essential; ordinary derivative zero is unavailable.

## Exercises

1. Compute the subdifferential of `max(x, 2 - x)` at its kink.
2. Use the Hessian test to prove that `exp(ax + b)` is convex in one variable.
3. Compute the conjugate of `f(x) = x^2/2`.

## Source Notes

- Primary index: `convex-optimization-source-notes section-convex-functions`.
- Source posture: clean-room synthesis from standard convex analysis and the
  repository source boundary; no restricted cache prose or examples used.

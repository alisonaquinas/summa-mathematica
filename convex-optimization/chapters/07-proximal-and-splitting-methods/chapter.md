---
title: Proximal And Splitting Methods
status: drafted
sources:
  - convex-optimization-source-notes section-proximal-and-splitting-methods
kg_deps: []
exports:
  - def:convex-optimization-proximal-and-splitting-methods
  - thm:convex-optimization-proximal-and-splitting-methods
---

<!-- markdownlint-disable MD028 -->

## Question

How do prox operators, projected gradient, and splitting methods exploit
structure that plain gradient descent ignores?

## Learning Targets

- Compute prox operators for simple penalties and constraints.
- Interpret projection as the prox of an indicator function.
- Apply proximal gradient to smooth-plus-nonsmooth objectives.
- Recognize ADMM as a splitting route for separable objectives with coupling.

## Prerequisites

This chapter assumes convex functions, subgradients, projections, and basic
first-order methods. The exposition is clean-room and source-boundary aware.

## Motivation

Many useful convex objectives are composite: one part is smooth and another is
nonsmooth but simple. Taking a subgradient of the whole expression ignores that
structure. Proximal methods keep the smooth part in a gradient step and solve
the simple nonsmooth part exactly.

## Core Definitions

> [!def] Proximal And Splitting Methods Core Object {#def:convex-optimization-proximal-and-splitting-methods}
> A proximal or splitting method decomposes a convex problem into pieces whose
> gradient, projection, prox, or constrained subproblem can be computed more
> cheaply than solving the full problem at once.

> [!def] Prox Operator {#def:convex-optimization-prox-operator}
> The prox operator of a convex function `h` at parameter `alpha > 0` is
> `prox_{alpha h}(v) = argmin_x h(x) + (1/(2 alpha)) ||x - v||^2`.

> [!def] Projected Gradient {#def:convex-optimization-projected-gradient}
> Projected gradient for minimizing smooth `f` over a convex set `C` uses
> `x_{k+1} = projection_C(x_k - alpha grad f(x_k))`.

> [!thm] Proximal And Splitting Methods Working Test {#thm:convex-optimization-proximal-and-splitting-methods}
> Use proximal gradient when the objective has the form `f + h`, where `f` is
> smooth convex and `h` is convex with a tractable prox. Use projection when
> `h` is the indicator of a simple convex set.

## Standard Workflow

1. Split the objective into smooth and nonsmooth pieces.
2. Check whether the nonsmooth piece has a known prox.
3. If constraints are simple, express them as an indicator function.
4. Choose step sizes from the smooth gradient's Lipschitz constant.
5. Use residuals or objective decrease appropriate to the splitting method.

## Worked Route: soft-thresholding

Compute `prox_{alpha |.|}(v)` in one dimension:

```text
minimize_x alpha |x| + (1/2)(x - v)^2.
```

If `x > 0`, stationarity gives `alpha + x - v = 0`, so `x = v - alpha`, valid
when `v > alpha`. If `x < 0`, stationarity gives `-alpha + x - v = 0`, so
`x = v + alpha`, valid when `v < -alpha`. At `x = 0`, the subgradient condition
is `0 in alpha[-1,1] - v`, valid when `|v| <= alpha`.

Thus

```text
prox_{alpha |.|}(v) = sign(v) max(|v| - alpha, 0).
```

With `v = 3` and `alpha = 1`, the prox is `2`. With `v = 0.4`, it is `0`.

## Projection As Prox

Let `I_C(x)` be `0` for `x in C` and `+infinity` otherwise. Then

```text
prox_{I_C}(v) = argmin_{x in C} (1/2)||x - v||^2,
```

which is the Euclidean projection. This is why projected gradient is a proximal
method in disguise.

## ADMM Preview

ADMM is useful when a problem can be written as minimizing `f(x) + h(z)`
subject to a coupling equation such as `Ax + Bz = c`. It alternates between
subproblems in `x` and `z` and then updates a multiplier-like variable. The
preview rule is simple: use ADMM only when the split makes the subproblems
easier than the original problem.

## Boundary Cases And Nonexamples

A prox formula is tied to a norm and parameter convention. Changing
`(1/(2 alpha))||x - v||^2` to another scaling changes the threshold.

Splitting can be slower than a direct method when the split subproblems are not
actually simple. Decomposition is not an automatic improvement.

## Route Selection

| Structure | Route | Main check |
|---|---|---|
| Smooth plus `l1` penalty | Proximal gradient | Soft-thresholding prox |
| Smooth objective over box | Projected gradient | Box projection is clipping |
| Equality-coupled separable terms | ADMM preview | Subproblems simple after split |
| General nonsmooth objective | Subgradient method | No tractable prox available |
| Cone or SDP constraints | Conic solver or projection | Projection may be expensive |

> [!ex] Box projection {#ex:convex-optimization-proximal-box-projection}
> **Problem.** Project `v = (-1, 0.3, 4)` onto the box `[0,1]^3`.
> **Setup.** Projection onto a box clips each coordinate independently.
> **Steps.**
> 1. Clip `-1` upward to `0`.
> 2. Keep `0.3` because it is already in `[0,1]`.
> 3. Clip `4` downward to `1`.
> 4. Assemble the projected vector.
> **Answer.** The projection is `(0, 0.3, 1)`.
> **Check.** Each coordinate solves a one-dimensional nearest-point problem.

> [!ex] Soft-threshold step {#ex:convex-optimization-proximal-soft-threshold}
> **Problem.** Compute `prox_{0.5 |.|}(1.2)`.
> **Setup.** Use `sign(v) max(|v| - alpha, 0)`.
> **Steps.**
> 1. Here `v = 1.2` and `alpha = 0.5`.
> 2. Compute `|v| - alpha = 0.7`.
> 3. Keep the positive sign.
> 4. Return `0.7`.
> **Answer.** The prox value is `0.7`.
> **Check.** The penalty shrinks the value toward zero but does not cross it.

## Exercises

1. Compute `prox_{2 |.|}(-3)`.
2. Write projected gradient for minimizing `(x - 5)^2` over `[0,2]` and run one
   step from `x0 = 1` with `alpha = 1/4`.
3. Explain why an `l1`-regularized least-squares problem routes to proximal
   gradient rather than plain gradient descent.

## Source Notes

- Primary index:
  `convex-optimization-source-notes section-proximal-and-splitting-methods`.
- Source posture: clean-room synthesis from standard proximal methods and the
  repository source boundary; no restricted cache prose or examples used.

---
title: Gradient And Subgradient Methods
status: drafted
sources:
  - convex-optimization-source-notes section-gradient-and-subgradient-methods
kg_deps: []
exports:
  - def:convex-optimization-gradient-and-subgradient-methods
  - thm:convex-optimization-gradient-and-subgradient-methods
---

<!-- markdownlint-disable MD028 -->

## Question

How do descent, step sizes, and rates determine whether a first-order method is
solving the right convex problem?

## Learning Targets

- Apply gradient descent to smooth convex functions.
- Choose step sizes from Lipschitz-gradient information or diminishing rules.
- Use subgradients when the objective is convex but nonsmooth.
- Interpret rate statements through assumptions, not slogans.

## Prerequisites

This chapter assumes convex functions, norms, gradients, and KKT intuition. The
presentation is clean-room and source-boundary aware.

## Motivation

First-order methods are attractive because they ask for cheap local
information. The price is that each guarantee depends on a precise regularity
class. Smooth convex, strongly convex, and nonsmooth convex objectives have
different step-size rules and different rates.

## Core Definitions

> [!def] Gradient And Subgradient Methods Core Object {#def:convex-optimization-gradient-and-subgradient-methods}
> A first-order method updates an iterate using a gradient or subgradient and a
> step-size rule. Its correctness depends on convexity, smoothness or
> subgradient bounds, and the geometry used for projection.

> [!def] Descent Step {#def:convex-optimization-descent-step}
> A gradient step has the form `x_{k+1} = x_k - alpha_k grad f(x_k)`. It is a
> descent step when it provably lowers the objective under the chosen smoothness
> and step-size assumptions.

> [!def] Subgradient Step {#def:convex-optimization-subgradient-step}
> A subgradient step uses `x_{k+1} = x_k - alpha_k g_k` with
> `g_k in partial f(x_k)`. It may not decrease the objective at every step, but
> averaged or best-iterate values can converge under suitable step rules.

> [!thm] Gradient And Subgradient Methods Working Test {#thm:convex-optimization-gradient-and-subgradient-methods}
> Use fixed steps such as `alpha <= 1/L` for `L`-smooth convex objectives. Use
> diminishing or horizon-dependent steps for bounded-subgradient nonsmooth
> objectives. Do not transfer rates between these regimes without checking
> assumptions.

## Standard Workflow

1. Classify the objective: smooth, strongly convex, nonsmooth, constrained.
2. Identify a gradient Lipschitz constant or a subgradient norm bound.
3. Pick the step rule that matches the class.
4. Run the update and track objective values or residuals.
5. Report the rate with its hypotheses.

## Worked Route: gradient descent on a quadratic

Let `f(x) = (x - 4)^2`. Then `grad f(x) = 2(x - 4)`, and the gradient is
`L = 2` Lipschitz. With `alpha = 1/2`, gradient descent gives

```text
x_{k+1} = x_k - (1/2) 2(x_k - 4) = 4.
```

Starting from any `x_0`, the method reaches the minimizer in one step because
the step is exactly tuned to this scalar quadratic. With `alpha = 1/4`, the
update is

```text
x_{k+1} = x_k - (1/2)(x_k - 4) = (x_k + 4)/2.
```

Starting at `x_0 = 0`, the iterates are `2, 3, 3.5, 3.75`, approaching `4`.

## Subgradient Contrast

For `f(x) = |x|`, choose `g_k = sign(x_k)` when `x_k != 0`. With a constant
step, the method can bounce across zero. With diminishing steps, it can settle
in the sense that the best objective value improves. Nonsmooth methods often
need output rules such as best iterate or weighted average.

## Boundary Cases And Nonexamples

A negative gradient direction is not automatically safe with a large step. For
`f(x) = x^2`, starting at `x = 1` with `alpha = 2` gives
`x_1 = 1 - 4 = -3`, and the objective rises from `1` to `9`.

For nonsmooth functions, asking for monotone descent at every iteration is the
wrong diagnostic. Use the theorem that matches subgradient assumptions.

## Route Selection

| Problem class | Method route | Step-size diagnostic |
|---|---|---|
| Smooth convex | Gradient descent | Need `L` or line search |
| Smooth strongly convex | Gradient descent with stronger rate | Need curvature lower bound |
| Nonsmooth convex | Subgradient method | Need bounded subgradients and output rule |
| Constrained convex set | Projected gradient | Projection must be computable |
| Composite smooth plus simple nonsmooth | Proximal gradient | Prox operator must be simple |

> [!ex] Step-size failure {#ex:convex-optimization-gradient-step-failure}
> **Problem.** Show that gradient descent can increase `f(x) = x^2`.
> **Setup.** Start at `x0 = 1` with step size `alpha = 2`.
> **Steps.**
> 1. Compute `grad f(1) = 2`.
> 2. Update `x1 = 1 - 2*2 = -3`.
> 3. Evaluate `f(1) = 1`.
> 4. Evaluate `f(-3) = 9`.
> **Answer.** The objective increased because the step was too large.
> **Check.** Smoothness gives a safe step scale; it does not bless every step.

> [!ex] Subgradient iterate {#ex:convex-optimization-subgradient-iterate}
> **Problem.** Run one subgradient step for `f(x) = |x|` from `x0 = 3` with
> `alpha = 1`.
> **Setup.** At positive `x`, a subgradient is `1`.
> **Steps.**
> 1. Choose `g0 = 1`.
> 2. Compute `x1 = 3 - 1*1 = 2`.
> 3. Compare `f(3) = 3` and `f(2) = 2`.
> 4. Note that this decrease is not guaranteed for every nonsmooth step.
> **Answer.** The first iterate is `x1 = 2`.
> **Check.** The update used a valid subgradient, not an ordinary derivative at
> a kink.

## Exercises

1. Run three gradient descent steps on `f(x) = (x - 1)^2` from `x0 = 5` with
   `alpha = 1/4`.
2. Explain why `alpha = 1/L` is a smoothness-based rule, not a universal rule.
3. For `f(x) = max(x, 0)`, list valid subgradients at `x = 0` and take one
   subgradient step.

## Source Notes

- Primary index:
  `convex-optimization-source-notes section-gradient-and-subgradient-methods`.
- Source posture: clean-room synthesis from standard first-order methods and
  the repository source boundary; no restricted cache prose or examples used.

---
title: Duality
status: drafted
sources:
  - convex-optimization-source-notes section-duality
kg_deps: []
exports:
  - def:convex-optimization-duality
  - thm:convex-optimization-duality
---

<!-- markdownlint-disable MD028 -->

## Question

How does the Lagrangian convert constraints into lower bounds, and when does
the best lower bound equal the primal optimum?

## Learning Targets

- Build a Lagrangian with correct multiplier signs.
- Prove weak duality from one line of inequalities.
- Derive simple dual problems by minimizing the Lagrangian over primal variables.
- Recognize Slater-type conditions as routes to strong duality.

## Prerequisites

This chapter assumes standard convex problem form, affine algebra, and
subgradient ideas. It is clean-room exposition tied to the local source map.

## Motivation

Duality is a certificate language. The primal problem asks for the best
feasible decision. The dual problem asks for the best lower bound that can be
proved by combining constraints. When the two values match, the optimization
problem has both an answer and a certificate explaining why no better answer is
possible.

## Core Definitions

> [!def] Duality Core Object {#def:convex-optimization-duality}
> For a problem minimizing `f0(x)` subject to `fi(x) <= 0` and `Ax = b`, the
> Lagrangian is `L(x, lambda, nu) = f0(x) + sum_i lambda_i fi(x) + nu dot (Ax -
> b)`, with `lambda_i >= 0`.

> [!def] Dual Function {#def:convex-optimization-dual-function}
> The dual function is `g(lambda, nu) = inf_x L(x, lambda, nu)`. For every
> `lambda >= 0`, it gives a lower bound on the primal optimum.

> [!def] Strong Duality {#def:convex-optimization-strong-duality}
> Strong duality holds when the best dual lower bound equals the primal optimum.
> Constraint qualifications, such as strict feasibility in many convex problems,
> are common ways to justify this equality.

> [!thm] Duality Working Test {#thm:convex-optimization-duality}
> If `lambda >= 0`, then `g(lambda, nu) <= p*`, where `p*` is the primal optimal
> value. Equality requires additional hypotheses; weak duality does not.

## Standard Workflow

1. Put the primal in minimization form with `fi(x) <= 0`.
2. Attach nonnegative multipliers to inequalities and free multipliers to
   equalities.
3. Minimize the Lagrangian over primal variables.
4. Keep only multiplier values for which the infimum is finite.
5. Maximize the resulting dual function.

## Worked Route: a one-variable constrained quadratic

Consider

```text
minimize    x^2
subject to  x >= 1.
```

Write the constraint as `1 - x <= 0`. The Lagrangian is

```text
L(x, lambda) = x^2 + lambda(1 - x), with lambda >= 0.
```

For fixed `lambda`, minimize over `x`: the derivative is
`2x - lambda`, so `x = lambda/2`. Substitute:

```text
g(lambda) = (lambda/2)^2 + lambda(1 - lambda/2)
          = lambda - lambda^2/4.
```

The dual problem is maximize `lambda - lambda^2/4` subject to `lambda >= 0`.
The maximizer solves `1 - lambda/2 = 0`, so `lambda* = 2` and dual value `1`.
The primal minimizer is `x* = 1` with value `1`. The values match.

## Weak Duality In One Line

If `x` is primal feasible and `lambda >= 0`, then each `lambda_i fi(x) <= 0`
and `nu dot (Ax - b) = 0`. Therefore

```text
L(x, lambda, nu) <= f0(x).
```

Taking the infimum over all `x` on the left gives `g(lambda, nu) <= f0(x)` for
every feasible `x`, hence `g(lambda, nu) <= p*`.

## Boundary Cases And Nonexamples

The sign of an inequality multiplier is not cosmetic. If a constraint is
written as `x - 1 >= 0`, the multiplier rule changes after converting to
`1 - x <= 0`. Using a nonnegative multiplier with the wrong sign can produce an
upper bound while calling it a lower bound.

Strong duality can fail outside the hypotheses. A duality gap is not a
contradiction of weak duality; it means the best certificate in the chosen dual
family is not tight.

## Route Selection

| Need | Route | Main check |
|---|---|---|
| Lower bound certificate | Lagrangian dual | Multiplier signs correct |
| Equality of bounds | Strong duality | Constraint qualification or problem theorem |
| Sensitivity to constraint changes | KKT and multipliers | Active constraints identified |
| Cone constraints | Conic duality | Dual cone membership |
| Algorithm stopping certificate | Primal-dual gap | Feasibility and bound both computed |

> [!ex] Weak duality certificate {#ex:convex-optimization-duality-weak}
> **Problem.** Give a lower bound for `minimize x^2` subject to `x >= 1` using
> `lambda = 1`.
> **Setup.** Use `L(x, lambda) = x^2 + lambda(1 - x)`.
> **Steps.**
> 1. Set `lambda = 1`.
> 2. Minimize `x^2 + 1 - x` over all real `x`.
> 3. The minimizer is `x = 1/2`.
> 4. The value is `1/4 + 1 - 1/2 = 3/4`.
> **Answer.** The certificate proves the primal value is at least `3/4`.
> **Check.** The bound is valid but not tight; `lambda = 2` gives value `1`.

> [!ex] Multiplier sign diagnostic {#ex:convex-optimization-duality-sign}
> **Problem.** Explain why `lambda(x - 1)` with `lambda >= 0` is the wrong
> Lagrangian penalty for the constraint `x >= 1` in minimization lower bounds.
> **Setup.** Feasible points have `x - 1 >= 0`.
> **Steps.**
> 1. Adding `lambda(x - 1)` increases the objective on feasible points.
> 2. A lower-bound proof needs the Lagrangian to be no larger than the primal
> objective on feasible points.
> 3. Convert the constraint to `1 - x <= 0`.
> 4. Use `lambda(1 - x)` with `lambda >= 0`.
> **Answer.** The sign must make the penalty nonpositive on feasible points.
> **Check.** This is the most common dual construction error.

## Exercises

1. Derive the dual of `minimize (x - 2)^2` subject to `x <= 0`.
2. Prove weak duality for one equality constraint and one inequality constraint.
3. Give an example of a feasible multiplier that gives a valid but non-tight
   lower bound.

## Source Notes

- Primary index: `convex-optimization-source-notes section-duality`.
- Source posture: clean-room synthesis from standard convex duality and the
  repository source boundary; no restricted cache prose or examples used.

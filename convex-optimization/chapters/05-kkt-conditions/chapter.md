---
title: KKT Conditions
status: drafted
sources:
  - convex-optimization-source-notes section-kkt-conditions
kg_deps: []
exports:
  - def:convex-optimization-kkt-conditions
  - thm:convex-optimization-kkt-conditions
---

<!-- markdownlint-disable MD028 -->

## Question

How do Slater condition, complementarity, and sensitivity turn optimality into a
finite system of equations and inequalities?

## Learning Targets

- State the KKT conditions with correct feasibility and sign requirements.
- Use complementarity to identify active constraints.
- Use Slater-style strict feasibility as a strong-duality route.
- Interpret optimal multipliers as local sensitivity values.

## Prerequisites

This chapter assumes the Lagrangian duality route from Chapter 4 and standard
convex problem form. The exposition is clean-room and source-boundary aware.

## Motivation

Duality proves lower bounds. KKT conditions show when the lower bound touches
the primal objective at an actual feasible point. The result is a system:
primal feasibility, dual feasibility, stationarity, and complementarity.

In convex problems under suitable constraint qualifications, solving that
system is enough for global optimality. In nonconvex problems, the same symbols
may be only necessary conditions or may fail entirely.

## Core Definitions

> [!def] KKT Conditions Core Object {#def:convex-optimization-kkt-conditions}
> For differentiable convex minimization with constraints `fi(x) <= 0` and
> `Ax = b`, KKT data are primal variables `x`, inequality multipliers
> `lambda >= 0`, and equality multipliers `nu` satisfying primal feasibility,
> stationarity, and complementarity.

> [!def] Complementarity {#def:convex-optimization-complementarity}
> Complementarity means `lambda_i fi(x) = 0` for each inequality. A positive
> multiplier can occur only on an active constraint, and a strictly inactive
> constraint must have multiplier zero.

> [!def] Slater Condition {#def:convex-optimization-slater}
> A common Slater condition requires a point satisfying affine equalities and
> making all nonlinear convex inequalities strict. It is a route to strong
> duality and KKT sufficiency in many convex problems.

> [!thm] KKT Conditions Working Test {#thm:convex-optimization-kkt-conditions}
> In a convex problem with appropriate regularity, any primal-dual point
> satisfying KKT conditions is globally optimal. Conversely, under common
> constraint qualifications, primal optima have KKT multipliers.

## Standard Workflow

1. Write constraints as `fi(x) <= 0` and `Ax = b`.
2. Form the Lagrangian with correct multiplier signs.
3. Write primal feasibility and dual feasibility.
4. Write stationarity by differentiating with respect to primal variables.
5. Use complementarity to test active-set cases.

## Worked Route: lower-bounded quadratic

Minimize `x^2` subject to `x >= 1`. Use `f1(x) = 1 - x <= 0`.

The Lagrangian is `L(x, lambda) = x^2 + lambda(1 - x)`. KKT conditions are:

```text
primal feasibility: 1 - x <= 0
dual feasibility:   lambda >= 0
stationarity:       2x - lambda = 0
complementarity:    lambda(1 - x) = 0
```

If the constraint is inactive, then `x > 1`, so complementarity gives
`lambda = 0`, and stationarity gives `x = 0`, impossible. Therefore the
constraint is active: `x = 1`. Stationarity gives `lambda = 2`, which is dual
feasible. Hence `x* = 1` is optimal.

## Sensitivity Interpretation

Change the constraint to `x >= a`, or `a - x <= 0`. For `a > 0`, the optimum is
`p*(a) = a^2`. The derivative with respect to `a` is `2a`. At `a = 1`, this is
`2`, matching the optimal multiplier. This is the sensitivity meaning: the
multiplier measures the first-order cost of tightening the constraint.

## Boundary Cases And Nonexamples

Complementarity is not the same as feasibility. A point can satisfy
`lambda fi(x) = 0` while violating `fi(x) <= 0`; all KKT parts must be checked.

Slater condition is not needed for every linear program because linear programs
have their own duality theory, but strict feasibility is still a useful
diagnostic. Do not assert Slater when equality constraints or domain boundaries
make strict inequalities impossible.

## Route Selection

| Need | Route | Main check |
|---|---|---|
| Certify a candidate | KKT sufficiency | Convexity plus regularity |
| Identify active constraints | Complementarity | `lambda_i fi(x) = 0` |
| Explain parameter cost | Sensitivity | Multiplier sign and parameter direction |
| Prove strong duality | Slater or conic duality | Strict feasible point exists |
| Solve large problem numerically | First-order or interior-point | KKT residuals become stopping tests |

> [!ex] Active-set KKT solve {#ex:convex-optimization-kkt-active-set}
> **Problem.** Minimize `(x - 3)^2` subject to `x <= 1`.
> **Setup.** Write `f1(x) = x - 1 <= 0`.
> **Steps.**
> 1. Form `L = (x - 3)^2 + lambda(x - 1)`.
> 2. Stationarity gives `2(x - 3) + lambda = 0`.
> 3. The unconstrained minimizer `3` is infeasible, so the constraint is active.
> 4. Set `x = 1`; stationarity gives `lambda = 4`.
> **Answer.** `x* = 1` with multiplier `lambda* = 4`.
> **Check.** Dual feasibility holds because the multiplier is nonnegative.

> [!ex] Complementarity diagnostic {#ex:convex-optimization-kkt-complementarity}
> **Problem.** Can `x = 2`, `lambda = 1` satisfy KKT for `minimize x^2`
> subject to `x >= 1`?
> **Setup.** Use `f1(x) = 1 - x`.
> **Steps.**
> 1. Primal feasibility holds because `1 - 2 <= 0`.
> 2. Dual feasibility holds because `lambda = 1 >= 0`.
> 3. Complementarity gives `lambda(1 - x) = 1(-1) = -1`.
> 4. This is not zero.
> **Answer.** No. The inactive constraint must have multiplier zero.
> **Check.** Feasibility alone is not KKT optimality.

## Exercises

1. Solve the KKT system for `minimize x^2 + y^2` subject to `x + y >= 1`.
2. State a Slater point for `x^2 <= 4`, or explain why one does not exist.
3. For `minimize (x - a)^2` subject to `x <= 0`, compute the multiplier when
   `a > 0` and interpret sensitivity.

## Source Notes

- Primary index: `convex-optimization-source-notes section-kkt-conditions`.
- Source posture: clean-room synthesis from standard KKT theory and the
  repository source boundary; no restricted cache prose or examples used.

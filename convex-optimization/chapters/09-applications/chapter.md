---
title: Applications
status: drafted
sources:
  - convex-optimization-source-notes section-applications
kg_deps: []
exports:
  - def:convex-optimization-applications
  - thm:convex-optimization-applications
---

<!-- markdownlint-disable MD028 -->

## Question

How do least squares, statistical estimation, and geometric programming become
convex optimization models rather than disconnected formulas?

## Learning Targets

- Recognize least squares as convex quadratic optimization.
- Interpret common estimation losses as convex negative log-likelihood or
  surrogate objectives.
- Route positive multiplicative models through geometric-programming
  transformations.
- Choose a model form before choosing an algorithm.

## Prerequisites

This chapter assumes convex problem form, duality, and first-order methods. It
uses clean-room examples and the local source index as a boundary map.

## Motivation

Applications are where modeling mistakes become expensive. A formula that looks
convex in one coordinate system may not be convex in another. A statistical
loss may be convex because of its likelihood structure, while a physical design
constraint may need a log transformation before convexity is visible.

## Core Definitions

> [!def] Applications Core Object {#def:convex-optimization-applications}
> A convex optimization application is a domain problem whose variables,
> objective, constraints, and transformations have been chosen so the resulting
> model satisfies the convex problem tests.

> [!def] Least Squares Model {#def:convex-optimization-least-squares}
> Least squares minimizes `||Ax - b||_2^2`. It is a convex quadratic problem
> because its Hessian is `2 A^T A`, which is positive semidefinite.

> [!def] Geometric Program Route {#def:convex-optimization-geometric-program}
> A geometric program with positive variables can often be transformed by
> `y_i = log x_i`, turning monomials into affine functions and posynomials into
> log-sum-exp expressions.

> [!thm] Applications Working Test {#thm:convex-optimization-applications}
> An application belongs in convex optimization only after its modeling
> variables and transformations expose a convex objective, a convex feasible
> set, and an algorithm route compatible with the problem structure.

## Standard Workflow

1. Name the physical, statistical, or design variables.
2. Decide whether variables must be constrained, transformed, or lifted.
3. Prove the objective and constraints are convex in those variables.
4. Choose an algorithm route from the exposed structure.
5. Interpret the optimizer back in the original application language.

## Worked Route: two-point least squares

Fit a constant `c` to observations `2` and `5` by minimizing

```text
f(c) = (c - 2)^2 + (c - 5)^2.
```

Differentiate:

```text
f'(c) = 2(c - 2) + 2(c - 5) = 4c - 14.
```

Thus `c* = 14/4 = 3.5`. The second derivative is `4 > 0`, so this is the unique
global minimizer. The model says the best constant under squared error is the
sample mean.

## Statistical Estimation Route

Least absolute deviations minimize `sum_i |a_i dot x - b_i|`. This is convex
but nonsmooth, so the algorithm route differs from least squares. Logistic
regression uses a smooth convex loss for binary labels under standard linear
score modeling. The modeling check is not "statistics implies convexity"; it is
the actual loss and parameterization.

## Geometric Programming Route

For positive `x`, a monomial such as `3 x1^2 x2^{-1}` becomes
`log 3 + 2 y1 - y2` under `y = log x`. A sum of monomials becomes a
log-sum-exp expression after taking logs. This gives a convex route for
specific positive design problems, but only when the algebraic form matches the
geometric-programming grammar.

## Boundary Cases And Nonexamples

Least squares with an added cardinality constraint, such as "use at most three
nonzero coefficients," is no longer a plain convex problem. Replacing
cardinality by an `l1` penalty or constraint is a modeling relaxation, not an
equivalent transformation in general.

Taking logs of variables requires positivity and equivalence of constraints.
Applying a log transformation to expressions with signs or zeros can change the
problem.

## Route Selection

| Application surface | Convex model route | Algorithm route |
|---|---|---|
| Linear fitting with squared loss | Least squares | Linear solve, gradient, or Newton |
| Sparse estimation relaxation | Least squares plus `l1` | Proximal gradient |
| Robust residuals | Absolute or Huber loss | Subgradient or proximal method |
| Positive multiplicative design | Geometric program | Log-domain convex solver |
| Covariance or matrix design | SDP | Cone or interior-point method |

> [!ex] Least-squares normal equation {#ex:convex-optimization-applications-least-squares}
> **Problem.** Fit `y = ax` to data `(1,2)` and `(2,3)` by least squares.
> **Setup.** Minimize `(a - 2)^2 + (2a - 3)^2`.
> **Steps.**
> 1. Expand derivative: `2(a - 2) + 4(2a - 3)`.
> 2. Set it to zero: `2a - 4 + 8a - 12 = 0`.
> 3. Solve `10a = 16`.
> 4. Compute `a = 1.6`.
> **Answer.** The least-squares slope is `1.6`.
> **Check.** The second derivative is `10 > 0`, so the optimum is global.

> [!ex] Geometric-program grammar {#ex:convex-optimization-applications-gp}
> **Problem.** Check whether `x + 1/x <= 3` with `x > 0` fits a geometric
> programming route.
> **Setup.** Both `x` and `1/x` are monomials in one positive variable.
> **Steps.**
> 1. Recognize `x + x^{-1}` as a posynomial.
> 2. The right side `3` is a positive constant monomial.
> 3. Divide by `3` to get a posynomial `<= 1`.
> 4. Apply `y = log x` for the log-domain route.
> **Answer.** Yes, it fits the geometric-programming grammar.
> **Check.** The positivity condition `x > 0` is essential.

## Exercises

1. Fit a constant to observations `1, 4, 7` by least squares.
2. Explain why least absolute deviations routes to nonsmooth methods.
3. Transform the monomial `5 x1 x2^3` under `y_i = log x_i`.

## Source Notes

- Primary index: `convex-optimization-source-notes section-applications`.
- Source posture: clean-room synthesis from standard convex modeling examples
  and the repository source boundary; no restricted cache prose or examples
  used.

---
title: Newton And Interior Point Methods
status: drafted
sources:
  - convex-optimization-source-notes section-newton-and-interior-point-methods
kg_deps: []
exports:
  - def:convex-optimization-newton-and-interior-point-methods
  - thm:convex-optimization-newton-and-interior-point-methods
---

<!-- markdownlint-disable MD028 -->

## Question

How do Newton steps, barrier methods, and the central path solve constrained
convex problems by following curvature instead of only gradients?

## Learning Targets

- Derive Newton steps from a quadratic local model.
- Use logarithmic barriers for inequality constraints.
- Interpret the central path and barrier parameter.
- Distinguish fast local convergence from global method design.

## Prerequisites

This chapter assumes gradients, Hessians, KKT conditions, and convex problem
form. The exposition is clean-room and source-boundary aware.

## Motivation

First-order methods use slope. Newton and interior-point methods also use
curvature and constraints. They can be much faster near the solution, but each
step is more expensive and demands stronger structure: differentiability,
positive curvature on the search space, and feasible interior points for
barrier routes.

## Core Definitions

> [!def] Newton And Interior Point Methods Core Object {#def:convex-optimization-newton-and-interior-point-methods}
> Newton and interior-point methods solve smooth convex optimality systems by
> building local quadratic or barrier models whose minimizers define search
> directions.

> [!def] Newton Step {#def:convex-optimization-newton-step}
> For twice differentiable `f`, the Newton step `p` at `x` solves
> `H p = -grad f(x)`, where `H = grad^2 f(x)`, when the Hessian is invertible
> on the relevant space.

> [!def] Log Barrier {#def:convex-optimization-log-barrier}
> For inequalities `fi(x) < 0`, a logarithmic barrier adds
> `-(1/t) sum_i log(-fi(x))` to the objective, keeping iterates in the strict
> interior while the parameter `t` increases.

> [!thm] Newton And Interior Point Methods Working Test {#thm:convex-optimization-newton-and-interior-point-methods}
> Use Newton-type steps when a reliable Hessian model is available. Use barrier
> methods for inequality-constrained convex problems with a nonempty strict
> interior and tractable Newton systems.

## Standard Workflow

1. Check smoothness and domain interior.
2. Build the local quadratic or barrier objective.
3. Solve the Newton linear system for a search direction.
4. Use line search or damping to preserve feasibility and descent.
5. Track residuals, Newton decrement, or primal-dual gap.

## Worked Route: Newton on a scalar barrier problem

Solve `minimize x` subject to `x >= 1`. The solution is on the boundary, so use
the barrier formulation for `1 - x < 0`:

```text
phi_t(x) = t x - log(x - 1), with x > 1.
```

The derivative and second derivative are

```text
phi_t'(x) = t - 1/(x - 1),
phi_t''(x) = 1/(x - 1)^2.
```

The central-path point solves `phi_t'(x) = 0`, so `x_t = 1 + 1/t`. As
`t -> infinity`, `x_t -> 1`, the constrained optimum.

Take `t = 2` and start at `x = 2`. Then

```text
phi_t'(2) = 2 - 1 = 1,
phi_t''(2) = 1,
Newton step p = -1.
```

The full step would land at `x = 1`, outside the strict barrier domain, so a
damped step is required. This is why line search is part of the method rather
than an implementation detail.

## KKT And Linear Systems

For equality-constrained Newton steps, one solves a saddle-point system:

```text
[ H  A^T ][p] = -[grad f(x)]
[ A   0  ][w]    [Ax - b   ].
```

This system enforces the linearized equality constraint while finding the
curvature-aware descent direction.

## Boundary Cases And Nonexamples

Newton's method can fail when the Hessian is singular or indefinite. Convexity
helps, but flat directions still require care.

A barrier method needs a strictly feasible starting point or a separate Phase I
route. If the feasible set has empty interior in the chosen coordinates,
barrier language must be reformulated, often by eliminating affine equalities.

## Route Selection

| Need | Route | Main check |
|---|---|---|
| Fast local solve of smooth unconstrained problem | Newton | Hessian system reliable |
| Equality-constrained smooth problem | KKT Newton system | Linearized feasibility |
| Inequality-constrained problem with interior | Barrier method | Strict feasible point |
| Large nonsmooth composite problem | Proximal method | Hessian route unavailable |
| Cone or SDP solver theory | Primal-dual interior point | Cone barrier and duality |

> [!ex] Newton step calculation {#ex:convex-optimization-newton-step}
> **Problem.** Take one Newton step for `f(x) = x^2 + 4x + 7` from `x0 = 0`.
> **Setup.** Use `p = -f'(x)/f''(x)`.
> **Steps.**
> 1. Compute `f'(x) = 2x + 4`.
> 2. Compute `f''(x) = 2`.
> 3. At `x0 = 0`, the step is `p = -4/2 = -2`.
> 4. Update `x1 = -2`.
> **Answer.** Newton reaches the minimizer `-2` in one step.
> **Check.** This exactness is special to quadratics.

> [!ex] Barrier central path {#ex:convex-optimization-barrier-central-path}
> **Problem.** Find the barrier minimizer of `t x - log(x - 1)`.
> **Setup.** Work on the strict domain `x > 1`.
> **Steps.**
> 1. Differentiate to get `t - 1/(x - 1)`.
> 2. Set it equal to zero.
> 3. Solve `x - 1 = 1/t`.
> 4. Check that `x = 1 + 1/t` lies in the strict domain.
> **Answer.** The central-path point is `x_t = 1 + 1/t`.
> **Check.** Increasing `t` moves the point toward the boundary optimum.

## Exercises

1. Take one Newton step for `f(x) = exp(x) - x` from `x0 = 0`.
2. Explain why a full Newton step can violate a logarithmic barrier domain.
3. Write the equality-constrained Newton system for minimizing `x1^2 + x2^2`
   subject to `x1 + x2 = 1`.

## Source Notes

- Primary index:
  `convex-optimization-source-notes section-newton-and-interior-point-methods`.
- Source posture: clean-room synthesis from standard Newton and interior-point
  methods and the repository source boundary; no restricted cache prose or
  examples used.

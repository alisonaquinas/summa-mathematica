---
title: Convex Optimization Synthesis
status: drafted
sources:
  - convex-optimization-source-notes section-convex-optimization-synthesis
kg_deps: []
exports:
  - def:convex-optimization-convex-optimization-synthesis
  - thm:convex-optimization-convex-optimization-synthesis
---

<!-- markdownlint-disable MD028 -->

## Question

How should a learner route a new optimization problem through model, solve,
certify, and interpret steps without misusing convexity?

## Learning Targets

- Use a model-solve-certify workflow for unfamiliar problems.
- Choose among geometry, duality, KKT, first-order, proximal, conic, and online
  routes.
- Diagnose when a claimed convex formulation is missing hypotheses.
- Build continuation maps to adjacent topics.

## Prerequisites

This synthesis chapter assumes the preceding convex optimization chapters and
the listed prerequisites in `book.json`. It is clean-room and uses the local
source index as a boundary map.

## Motivation

The main skill in convex optimization is not memorizing a solver menu. It is
recognizing structure, preserving equivalence when modeling, choosing a method
whose assumptions fit, and producing a certificate that can be checked. The
same problem can have several valid routes; the right route depends on the
question being asked.

## Core Definitions

> [!def] Convex Optimization Synthesis Core Object {#def:convex-optimization-convex-optimization-synthesis}
> The synthesis object is a routed convex optimization solution: a model with
> verified convex structure, a method matched to that structure, a certificate
> of optimality or progress, and an interpretation in the original variables.

> [!def] Model-Solve-Certify Workflow {#def:convex-optimization-model-solve-certify}
> The workflow is: model the decision problem, prove convexity and existence
> conditions, choose a method, compute or iterate, certify by KKT, duality, gap,
> or residuals, then interpret the result.

> [!def] Duality Diagnostic {#def:convex-optimization-duality-diagnostic}
> A duality diagnostic checks whether multipliers, dual feasibility, and a
> primal-dual gap provide a valid certificate for the claimed optimum.

> [!thm] Convex Optimization Synthesis Working Test {#thm:convex-optimization-convex-optimization-synthesis}
> A solution is complete only when the chosen route's hypotheses are visible and
> the final answer includes a checkable certificate: geometric separation,
> KKT conditions, primal-dual gap, residual bound, or regret guarantee.

## Standard Workflow

1. Model the variables, domain, objective, and constraints.
2. Prove convexity or state why the problem routes elsewhere.
3. Select the weakest method that uses the available structure.
4. Compute a solution, iterate, or derive a certificate.
5. Interpret the answer and name the caveat that would break the route.

## Worked Route: choose the method before computing

Consider

```text
minimize    (1/2)||Ax - b||_2^2 + lambda ||x||_1
subject to  0 <= x_i <= 1 for all i.
```

The squared loss is smooth convex. The `l1` penalty is convex and nonsmooth.
The box is a simple convex set. This should not route to plain gradient descent
because `||x||_1` is nonsmooth. It should not route first to a generic interior
point method unless the problem is small and high accuracy is required. A
natural route is proximal gradient with a box-aware prox, or splitting if the
box and `l1` terms are easier to handle separately.

The certificate depends on the solve route. For a high-accuracy final answer,
write KKT conditions: primal feasibility in the box, subgradient stationarity
with `A^T(Ax - b)`, `l1` subgradients, and normal-cone terms for the box. For
an iterative approximate answer, report objective value, fixed-point residual,
or primal-dual gap from a suitable splitting formulation.

## Cones And SDP Route

Some models are clearer as cone programs:

```text
minimize    c dot x
subject to  Ax = b,
            x in K.
```

When `K` is the nonnegative orthant, this is linear programming. When `K` is a
second-order cone, norm constraints become conic. When `K` is the positive
semidefinite cone, matrix inequalities become semidefinite programs. The
certificate route changes from scalar multipliers to dual cone membership.

For example, the constraint

```text
[ a  b ]
[ b  c ] is positive semidefinite
```

means `a >= 0`, `c >= 0`, and `ac - b^2 >= 0` for a two-by-two symmetric
matrix. In higher dimensions, eigenvalue or Cholesky-style checks replace that
scalar determinant picture.

## Route Selection Table

| Structure seen | Preferred route | Certificate |
|---|---|---|
| Polyhedron and linear objective | Linear/conic programming | Dual variables and gap |
| Smooth convex objective | Gradient or Newton | Gradient norm, KKT, or decrement |
| Nonsmooth simple penalty | Proximal method | Fixed-point residual or KKT subgradient |
| Strictly feasible nonlinear constraints | KKT and interior point | KKT residual and duality gap |
| Positive multiplicative model | Geometric programming transform | Convex log-domain KKT |
| Sequential losses | Online convex optimization | Regret bound |
| Random sample gradients | Stochastic optimization | Expected error or confidence bound |

## Boundary Cases And Nonexamples

A numerical answer without a feasibility check is not a convex optimization
solution. A convexity proof without an algorithm or certificate may be a valid
modeling answer, but it is not a completed solve.

Relaxations must be labeled. Replacing cardinality with `l1` is useful, but it
changes the problem unless an additional theorem proves equivalence for that
case.

## Continuation Map

- To learn more geometry, continue to conic duality and semidefinite
  optimization.
- To learn more algorithms, continue to accelerated first-order methods,
  primal-dual splitting, and stochastic variance reduction.
- To learn more modeling, continue to disciplined convex programming and
  domain-specific convex relaxations.
- To learn more guarantees, continue to monotone operator theory, regret
  analysis, and statistical learning theory.

> [!ex] Route selection for sparse fitting {#ex:convex-optimization-synthesis-route}
> **Problem.** Route `minimize ||Ax - b||_2^2 + lambda ||x||_1`.
> **Setup.** The objective is smooth least squares plus nonsmooth `l1`.
> **Steps.**
> 1. Verify the least-squares term is convex and smooth.
> 2. Verify the `l1` term is convex and has a soft-threshold prox.
> 3. Choose proximal gradient or a splitting method.
> 4. Certify with a subgradient KKT condition or fixed-point residual.
> **Answer.** The natural route is proximal gradient or splitting, not plain
> gradient descent.
> **Check.** The route uses the nonsmooth structure instead of ignoring it.

> [!ex] SDP certificate check {#ex:convex-optimization-synthesis-sdp}
> **Problem.** Check whether `[[2,1],[1,2]]` is positive semidefinite.
> **Setup.** For a two-by-two symmetric matrix, use diagonal entries and
> determinant.
> **Steps.**
> 1. The diagonal entries are both `2`, so they are nonnegative.
> 2. The determinant is `2*2 - 1*1 = 3`.
> 3. The determinant is positive.
> 4. Conclude the matrix lies in the PSD cone.
> **Answer.** The matrix is positive semidefinite.
> **Check.** Symmetry is part of the SDP data; without it, PSD is not defined in
> the same way.

## Exercises

1. Route a box-constrained smooth quadratic to a method and certificate.
2. Explain why a semidefinite constraint is a cone constraint.
3. Give one problem where regret is the correct metric and one where KKT
   residual is the correct metric.

## Source Notes

- Primary index:
  `convex-optimization-source-notes section-convex-optimization-synthesis`.
- Source posture: clean-room synthesis from standard convex optimization
  routing and the repository source boundary; no restricted cache prose or
  examples used.

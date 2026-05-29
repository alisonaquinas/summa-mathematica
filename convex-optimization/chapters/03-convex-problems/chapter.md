---
title: Convex Problems
status: drafted
sources:
  - convex-optimization-source-notes section-convex-problems
kg_deps: []
exports:
  - def:convex-optimization-convex-problems
  - thm:convex-optimization-convex-problems
---

<!-- markdownlint-disable MD028 -->

## Question

How do standard forms, modeling choices, and existence checks turn an applied
question into a valid convex optimization problem?

## Learning Targets

- Put optimization problems into objective-plus-constraints form.
- Check convex minimization signs and affine equality restrictions.
- Distinguish modeling transformations from algebraic rearrangements.
- State practical existence conditions before claiming an optimum.

## Prerequisites

This chapter uses the convex-set and convex-function tools from Chapters 1 and
2. It assumes basic linear algebra and calculus. The exposition is clean-room
and source-boundary aware.

## Motivation

A convex problem is not any problem containing a convex function. The signs and
constraint types matter. Minimizing a convex objective over a convex feasible
set is the canonical route. Maximizing a convex objective is usually not a
convex optimization problem unless it is transformed into an equivalent
concave maximization or linear special case.

## Core Definitions

> [!def] Convex Problems Core Object {#def:convex-optimization-convex-problems}
> A convex optimization problem has the form minimize `f0(x)` subject to
> `fi(x) <= 0` for convex `fi`, and `Ax = b` for affine equality constraints.
> The feasible set is convex and the objective is convex on its domain.

> [!def] Standard Form {#def:convex-optimization-standard-form}
> Standard convex minimization form separates the objective, convex inequality
> constraints, affine equalities, variables, and domains so each convexity
> assumption can be checked independently.

> [!def] Attainment Check {#def:convex-optimization-attainment}
> An attainment check asks whether the infimum is achieved. Common sufficient
> routes include compact feasible sets with continuous objective, coercive
> objectives over closed feasible sets, or problem-specific lower-level
> compactness.

> [!thm] Convex Problems Working Test {#thm:convex-optimization-convex-problems}
> A proposed model is a convex problem only after every inequality has the form
> convex `<= 0`, every equality is affine, the domain is convex, and the
> objective is convex for minimization.

## Standard Workflow

1. Name the decision variables and their domains.
2. Write the objective and constraints before simplifying.
3. Check signs: convex inequalities belong on the `<= 0` side.
4. Verify equality constraints are affine.
5. Check feasibility and attainment separately from convexity.

## Worked Route: projecting onto a box with a budget

Consider

```text
minimize    (x1 - 3)^2 + (x2 - 1)^2
subject to  0 <= x1 <= 2,
            0 <= x2 <= 2,
            x1 + x2 <= 2.
```

The objective is convex because it is a sum of squares. The constraints are
linear inequalities, so the feasible set is a closed bounded polygon. Hence a
minimizer exists. The unconstrained minimizer `(3,1)` violates `x1 <= 2` and
`x1 + x2 <= 2`.

Geometrically this is projection of `(3,1)` onto the triangle from Chapter 1.
The active edge closest to `(3,1)` is `x1 + x2 = 2` with `0 <= x1, x2 <= 2`.
Project `(3,1)` onto the line `x1 + x2 = 2`:

```text
(3,1) - alpha(1,1), with 4 - 2 alpha = 2, so alpha = 1.
```

The candidate is `(2,0)`, which satisfies the box constraints. Therefore the
optimal point is `(2,0)`.

## Modeling Transformations

A safe modeling transformation preserves the feasible decisions and objective
values. Introducing an auxiliary variable can expose convexity:

```text
minimize max(2x + 1, -x)
```

becomes

```text
minimize t
subject to 2x + 1 <= t,
           -x <= t.
```

The new feasible pairs project exactly to the original choices with `t` at
least the maximum. This epigraph transformation is a modeling step, not a
heuristic.

## Boundary Cases And Nonexamples

The constraint `x1 x2 <= 1` is not convex on all of `R^2`; a product constraint
requires domain and transformation checks. On positive variables, a logarithmic
change can sometimes route it to geometric programming, but the original
constraint is not automatically convex.

An open feasible set can have a finite infimum but no minimizer. Minimizing
`x` over `x > 0` has infimum `0` and no optimal point.

## Route Selection

| Surface form | Convex route | Warning |
|---|---|---|
| Convex objective, affine constraints | Standard form | Still check attainment |
| Maximum of convex terms | Epigraph form | Introduce `t` with enough inequalities |
| Norm objective | Cone or second-order cone form | Track norm domain and sign |
| Product or ratio | Transformation route | Needs positivity and equivalence |
| Matrix inequality | Semidefinite form | Symmetry and PSD cone are part of data |

> [!ex] Epigraph modeling {#ex:convex-optimization-convex-problems-epigraph}
> **Problem.** Convert `minimize max(x^2, 2 - x)` into standard convex form.
> **Setup.** Introduce an upper-bound variable `t`.
> **Steps.**
> 1. Replace the objective by `minimize t`.
> 2. Add `x^2 <= t`.
> 3. Add `2 - x <= t`.
> 4. Check each inequality is convex left side minus affine right side `<= 0`.
> **Answer.** Minimize `t` subject to `x^2 - t <= 0` and `2 - x - t <= 0`.
> **Check.** At optimum, `t` equals the maximum; otherwise it could be lowered.

> [!ex] Existence failure {#ex:convex-optimization-convex-problems-existence}
> **Problem.** Does `minimize x` subject to `x > 0` have a minimizer?
> **Setup.** The feasible set is convex but not closed.
> **Steps.**
> 1. For every feasible `x`, the point `x/2` is feasible.
> 2. The objective value at `x/2` is smaller.
> 3. The infimum is approached by `x -> 0`.
> 4. Since `0` is infeasible, the infimum is not attained.
> **Answer.** No minimizer exists.
> **Check.** Convexity does not imply existence.

## Exercises

1. Put `minimize |Ax - b|_infinity` into epigraph form.
2. Decide whether `minimize -log x` subject to `x >= 1` is a convex problem and
   whether a minimizer exists.
3. Give one nonconvex equality constraint and explain why affine equality is
   the allowed convex route.

## Source Notes

- Primary index: `convex-optimization-source-notes section-convex-problems`.
- Source posture: clean-room synthesis from standard convex optimization and
  the repository source boundary; no restricted cache prose or examples used.

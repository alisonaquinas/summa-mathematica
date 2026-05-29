---
title: Optimization Transfer
status: drafted
sources:
  - computational-imaging-source-notes section-optimization-transfer
kg_deps: []
exports:
  - def:computational-imaging-optimization-transfer
  - thm:computational-imaging-optimization-transfer
---

<!-- markdownlint-disable MD028 -->

## Question

How can a difficult reconstruction objective be replaced by easier subproblems
without changing the intended objective?

## Learning Targets

- Define surrogate functions and majorize-minimize updates.
- Use separable quadratic surrogates for imaging objectives.
- Explain monotonic decrease and its limits.
- Distinguish exact gradients, surrogate curvature, and heuristic step sizes.
- Build an iterative reconstruction workflow with stopping diagnostics.

## Prerequisites

This chapter assumes regularized objectives, gradients, convexity, and adjoint
operators. Its source ID is
`computational-imaging-source-notes section-optimization-transfer`.

## Opening Problem

The objective

```text
Psi(x) = L(Ax) + beta R(x)
```

may involve millions of voxels, a nonquadratic likelihood, a nonquadratic
penalty, and a system matrix too large to form. Direct Newton steps are not
available. Optimization transfer builds a simpler objective at the current
iterate, minimizes that simpler objective, and repeats.

## Core Definitions

> [!def] Optimization Transfer {#def:computational-imaging-optimization-transfer}
> A surrogate `Q(x | x^n)` for objective `Psi(x)` at current iterate `x^n`
> satisfies
>
> ```text
> Q(x^n | x^n) = Psi(x^n),
> Q(x | x^n) >= Psi(x)  for all admissible x.
> ```
>
> A majorize-minimize update chooses
>
> ```text
> x^{n+1} in argmin_x Q(x | x^n).
> ```

> [!thm] Monotonicity Test {#thm:computational-imaging-optimization-transfer}
> If the surrogate touches and majorizes the objective and the update does not
> increase the surrogate, then the original objective does not increase:
> `Psi(x^{n+1}) <= Psi(x^n)`.

## Why Surrogates Help

Imaging objectives are often sums over measurements and neighboring pixels.
Surrogates can make them easier by:

- replacing a nonquadratic likelihood with a local quadratic upper bound;
- separating coupled voxel terms into voxelwise updates;
- replacing a difficult Hessian by diagonal or block-diagonal curvature;
- preserving nonnegativity through multiplicative or projected updates;
- allowing ordered-subset approximations for speed, with extra care.

The surrogate is an algorithmic contract. If it is not actually an upper bound,
monotonicity is not guaranteed.

## Proof Of The Monotonicity Test

By construction,

```text
Psi(x^{n+1}) <= Q(x^{n+1} | x^n).
```

If the update minimizes or decreases the surrogate,

```text
Q(x^{n+1} | x^n) <= Q(x^n | x^n).
```

Because the surrogate touches the objective at the current iterate,

```text
Q(x^n | x^n) = Psi(x^n).
```

Combining the inequalities gives the result.

## Worked Example: Quadratic Surrogate Step

Suppose

```text
Psi(x) = 1/2 ||A x - y||_2^2 + beta R(x),
```

and `R` is differentiable. At iterate `x^n`, use a diagonal positive matrix `D`
that dominates the local curvature of the data term and penalty. The surrogate
is

```text
Q(x | x^n) =
  Psi(x^n) + grad Psi(x^n)^T (x - x^n)
  + 1/2 (x - x^n)^T D (x - x^n).
```

Minimizing this quadratic gives

```text
x^{n+1} = x^n - D^{-1} grad Psi(x^n).
```

This looks like gradient descent, but the step is justified by a curvature
bound. If `D` is too small, the function may increase. If `D` is too large, the
update is safe but slow.

## Iterative Reconstruction Workflow

1. Define the exact objective, including data term, penalty, and constraints.
2. Derive or choose a surrogate with a stated curvature bound.
3. Implement `A` and `A^*`; verify adjointness.
4. Initialize with FBP, zeros plus offset, uniform activity, or another feasible
   image.
5. Iterate updates while monitoring objective value, data fit, image change, and
   task metrics.
6. Stop by validation, target resolution/noise, or stable objective behavior,
   not by visual sharpness alone.

## Ordered Subsets

Ordered-subsets methods use only part of the data in each sub-iteration. They
can accelerate early progress, especially in tomography, but a subset step is
usually not the same as a true full-objective surrogate step. Limit cycles and
noise amplification are possible. Practical algorithms reduce relaxation,
switch to full gradients, or use convergent subset variants when final
convergence matters.

## Common Failure Modes

- Proving monotonicity for one objective and implementing another.
- Using unmatched projector/backprojector routines, corrupting the gradient.
- Treating ordered-subset speed as a convergence proof.
- Stopping when the image looks sharp even though the objective is still moving.
- Ignoring constraints after deriving an unconstrained update.

## Exercises

1. Prove the monotonicity test from the surrogate inequalities.
2. For a quadratic objective with Hessian `H`, state a condition on `D` so that
   the diagonal surrogate majorizes the objective.
3. Explain why `A^T(Ax-y)` is wrong if the implemented backprojector is not the
   adjoint of the implemented projector.
4. Give one reason ordered subsets can be fast and one reason they can fail to
   converge cleanly.
5. Write stopping criteria for a penalized CT reconstruction.

## Source Notes

Primary source lane: `docs/computational-imaging-source-notes.md`, especially
the optimization-transfer and iterative reconstruction lanes. No restricted
source prose is copied.

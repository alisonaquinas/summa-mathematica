---
title: Regularization
status: drafted
sources:
  - computational-imaging-source-notes section-regularization
kg_deps: []
exports:
  - def:computational-imaging-regularization
  - thm:computational-imaging-regularization
---

<!-- markdownlint-disable MD028 -->

## Question

How do we choose among the many images that fit noisy or incomplete imaging data?

## Learning Targets

- Write regularized reconstructions as data term plus penalty.
- Compare quadratic, edge-preserving, total-variation, and prior-based penalties.
- Explain bias-variance and resolution-noise tradeoffs.
- Derive the normal equations for quadratic regularization.
- Recognize when a penalty encodes a modeling assumption rather than a theorem.

## Prerequisites

This chapter assumes linear inverse problems, statistical data terms, gradients,
and convexity basics. Its source ID is
`computational-imaging-source-notes section-regularization`.

## Opening Problem

Sparse-view CT can have infinitely many images whose projections match the
measured rays. Deblurring can have many high-frequency images that fit noisy
data. Regularization supplies the missing selection rule:

```text
choose the image that fits the data and has acceptable structure.
```

The word acceptable must be encoded mathematically.

## Core Definitions

> [!def] Imaging Regularization {#def:computational-imaging-regularization}
> A regularized imaging estimate solves
>
> ```text
> minimize_x  Phi(Ax, y) + beta R(x),
> ```
>
> possibly with constraints such as `x >= 0`. The data term `Phi` comes from the
> measurement model. The penalty `R` encodes preferred image structure. The
> parameter `beta >= 0` controls the tradeoff.

> [!thm] Regularization Interpretation Test {#thm:computational-imaging-regularization}
> A penalty is justified only relative to an image class and a task. Increasing
> regularization can reduce noise while increasing bias, lowering resolution, or
> removing real features.

## Quadratic Penalties

A standard quadratic penalty is

```text
R(x) = 1/2 ||C x||_2^2,
```

where `C` is often a finite-difference operator. With Gaussian data term

```text
Phi = 1/2 ||W^{1/2}(A x - y)||_2^2,
```

the objective has normal equations

```text
(A^T W A + beta C^T C) x = A^T W y.
```

Quadratic penalties are computationally convenient and smooth. They also blur
edges because large jumps are penalized more than small ones in a purely
parabolic way.

## Edge-Preserving Penalties

An edge-preserving penalty often has the form

```text
R(x) = sum_neighbors psi(x_j - x_k),
```

where `psi(t)` grows roughly quadratically near zero but less aggressively for
large `|t|`. Examples include Huber-like and hyperbola-like potentials. Total
variation uses `psi(t) = |t|` in a discrete gradient model.

The intended effect is simple: suppress small noisy oscillations while not
punishing strong edges as severely as a quadratic penalty would. The cost is
harder optimization and possible staircasing or texture loss.

## Priors And MAP Language

If

```text
p(x) proportional to exp(-beta R(x)),
```

then minimizing

```text
-log p(y | x) + beta R(x)
```

is a maximum a posteriori estimate. This is useful language, but it should not
be abused. A MAP estimate is one image, not a full uncertainty summary. Also,
the chosen prior may be a practical regularizer rather than a faithful
population model.

## Worked Example: Tikhonov Deblurring

Let `A` be a blur matrix, `y` noisy data, and use zeroth-order Tikhonov
regularization:

```text
minimize_x  1/2 ||A x - y||_2^2 + beta/2 ||x||_2^2.
```

The gradient is

```text
A^T(Ax - y) + beta x.
```

Setting it to zero gives

```text
(A^T A + beta I) x = A^T y.
```

If `A` has small singular values, unregularized inversion divides by tiny
numbers and amplifies noise. Tikhonov changes the singular-value filter from
`1 / sigma` to

```text
sigma / (sigma^2 + beta).
```

Thus high-noise directions associated with small `sigma` are damped.

## Choosing Beta

There is no universally correct `beta`. Common strategies include:

- discrepancy principles when the noise level is known;
- cross-validation or held-out projections;
- task-based tuning for detection or quantification;
- matching spatial resolution across algorithms before comparing noise;
- Bayesian hierarchical modeling when uncertainty in `beta` is part of the
  problem.

Visual sharpness alone is a weak criterion because it often rewards noise.

## Common Failure Modes

- Using a smoothness penalty on an image whose important features are sparse
  edges or small lesions.
- Comparing two methods at unequal data fit.
- Calling every penalty a prior without stating the implied probability model.
- Increasing `beta` to hide a wrong system matrix.
- Forgetting that nonnegativity is a constraint, not a smoothness prior.

## Exercises

1. Derive the normal equations for quadratic regularization with weighted data.
2. Compare the effect of `||D x||_2^2` and `||D x||_1` on a one-dimensional step.
3. Explain why an edge-preserving penalty can be nonquadratic but still convex.
4. Give one task where oversmoothing is more harmful than visible noise.
5. State the MAP interpretation of a penalty `R(x)`.

## Source Notes

Primary source lane: `docs/computational-imaging-source-notes.md`, especially
the regularization, optimization, and resolution/noise lanes. No restricted
source prose is copied.

## Notebook Figures

![Tikhonov deblurring: data fit vs smoothness](../../figures/src/notebook-07-regularization-01.png)

*Figure 1. Generated by `computational-imaging/notebooks/built/07-regularization.ipynb` to visualize the chapter's computational companion.*

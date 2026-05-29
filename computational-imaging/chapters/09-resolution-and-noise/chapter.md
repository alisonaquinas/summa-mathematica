---
title: Resolution And Noise
status: drafted
sources:
  - computational-imaging-source-notes section-resolution-and-noise
kg_deps: []
exports:
  - def:computational-imaging-resolution-and-noise
  - thm:computational-imaging-resolution-and-noise
---

<!-- markdownlint-disable MD028 -->

## Question

How should reconstruction quality be measured when sharper images can also be
noisier or more biased?

## Learning Targets

- Define local impulse response and point-spread behavior for a reconstruction
  operator.
- Propagate measurement covariance through a linearized reconstruction.
- Explain the resolution-noise tradeoff caused by regularization.
- Use task-based quality metrics for detection or estimation.
- Avoid comparing images at unequal resolution.

## Prerequisites

This chapter assumes linear operators, covariance matrices, regularization, and
basic detection language. Its source ID is
`computational-imaging-source-notes section-resolution-and-noise`.

## Opening Problem

Algorithm A produces a smooth low-noise image. Algorithm B produces sharper
edges but visible noise. Which is better?

There is no single answer. If the task is detecting a tiny low-contrast lesion,
noise texture and local contrast matter. If the task is estimating a large
region mean, variance may dominate. Computational imaging evaluates
reconstruction quality relative to an operator and a task.

## Core Definitions

> [!def] Resolution And Noise Analysis {#def:computational-imaging-resolution-and-noise}
> For an estimator `x_hat(y)`, local resolution describes how a small impulse or
> perturbation in the true object changes the mean reconstructed image. Noise
> describes the covariance of `x_hat(y)` induced by measurement randomness.
> Task-based quality evaluates the resulting image distribution for a specified
> detection or estimation task.

> [!thm] Fair Comparison Test {#thm:computational-imaging-resolution-and-noise}
> Two reconstruction methods should not be compared by noise alone unless their
> resolution, bias, and task are also controlled. Regularization can improve one
> quality measure by degrading another.

## Linear Estimator Case

For a linear estimator

```text
x_hat = B y,
y = A x + e,
E[e] = 0,
Cov(e) = C_y,
```

the mean is

```text
E[x_hat] = B A x.
```

The matrix `B A` is the resolution operator. Column `j` shows how an impulse in
object coefficient `j` appears after reconstruction. For shift-invariant
systems this becomes a point-spread function. For tomographic and penalized
systems, resolution can vary spatially.

The covariance is

```text
Cov(x_hat) = B C_y B^T.
```

Even if measurement noise is independent, reconstructed pixels usually are not.

## Penalized Least Squares Approximation

For

```text
minimize_x  1/2 ||W^{1/2}(A x - y)||_2^2 + beta/2 ||C x||_2^2,
```

the linear estimator is

```text
B = (A^T W A + beta C^T C)^{-1} A^T W.
```

Thus

```text
resolution = B A,
covariance = B Cov(y) B^T.
```

Increasing `beta` usually makes `B A` more blurred and reduces covariance. The
exact effect depends on `A`, `W`, `C`, and location.

## Worked Example: One-Dimensional Smoothing

Let an estimator average neighboring pixels:

```text
x_hat_j = 1/4 y_{j-1} + 1/2 y_j + 1/4 y_{j+1}.
```

For an impulse at pixel `j`, the reconstructed impulse response is

```text
[1/4, 1/2, 1/4]
```

centered at `j`. If the measurement noise is independent with variance
`sigma^2`, then

```text
Var(x_hat_j) =
  (1/4)^2 sigma^2 + (1/2)^2 sigma^2 + (1/4)^2 sigma^2
  = 3 sigma^2 / 8.
```

Smoothing reduced variance from `sigma^2` to `3 sigma^2 / 8`, but it also spread
an impulse over three pixels.

## Task-Based Quality

A task-based metric starts with a question such as:

- Is a lesion present?
- What is the mean activity in a region?
- Is a boundary displaced?
- Can two nearby objects be separated?

For a simple binary detection task with signal difference `s` and image
covariance `K`, an idealized detectability index has the form

```text
d'^2 = s^T K^{-1} s
```

when the mean difference is `s` and covariance is shared. Real observer models
may restrict channels or include anatomical variability. The point remains:
quality is attached to a task, not only to pixel noise.

## Common Failure Modes

- Comparing a high-resolution noisy reconstruction with a low-resolution smooth
  one as if they estimate the same image.
- Reporting standard deviation from one region while ignoring spatial
  covariance.
- Assuming a global point-spread function for a shift-varying system.
- Optimizing for visual texture when the clinical or scientific task is
  quantitative.
- Treating bias as harmless because variance is low.

## Exercises

1. For `x_hat = B y`, derive `E[x_hat]` and `Cov(x_hat)`.
2. Compute the variance of the smoothing estimator
   `x_hat_j = (y_{j-1}+y_j+y_{j+1})/3`.
3. Explain why point-spread functions can vary across a CT image.
4. Give one detection task and one estimation task for reconstructed images.
5. State why matching resolution is necessary before comparing image noise.

## Source Notes

Primary source lane: `docs/computational-imaging-source-notes.md`, especially
the spatial-resolution, mean/variance, and task-quality lanes. No restricted
source prose is copied.

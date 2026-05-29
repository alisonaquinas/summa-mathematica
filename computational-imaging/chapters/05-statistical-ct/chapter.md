---
title: Statistical CT
status: drafted
sources:
  - computational-imaging-source-notes section-statistical-ct
kg_deps: []
exports:
  - def:computational-imaging-statistical-ct
  - thm:computational-imaging-statistical-ct
---

<!-- markdownlint-disable MD028 -->

## Question

How do photon statistics change CT reconstruction from solving line integrals to
estimating attenuation from noisy counts?

## Learning Targets

- Model transmission CT counts with a Poisson law.
- Derive the log data and the weighted least-squares approximation.
- Explain why low-count rays need different weights from high-count rays.
- Write a penalized statistical CT objective.
- Separate maximum likelihood, MAP, and quadratic approximations.

## Prerequisites

This chapter assumes CT forward models, basic likelihood, and matrix calculus.
Its source ID is `computational-imaging-source-notes section-statistical-ct`.

## Opening Problem

Two rays have the same log measurement error. One ray received `100000` photons;
the other received `25`. Should they receive the same least-squares weight?

No. The high-count ray has much smaller relative counting noise. Statistical CT
uses the data-generation model to assign the data term.

## Core Definitions

> [!def] Statistical CT Model {#def:computational-imaging-statistical-ct}
> In a transmission CT model, incident photons `I_i` are attenuated according to
>
> ```text
> lambda_i(x) = I_i exp(-[A x]_i) + r_i,
> ```
>
> where `x` is attenuation, `A` maps attenuation to line integrals, and `r_i`
> represents background such as scatter or electronic offsets. The measured
> count `Y_i` is modeled as Poisson with mean `lambda_i(x)`.

> [!thm] Statistical Objective Test {#thm:computational-imaging-statistical-ct}
> A CT data-fidelity term is statistically aligned with the measurement only if
> its residual and weights come from the count model or from a justified
> approximation to that model.

## Likelihood

For independent Poisson counts,

```text
P(Y_i = y_i | x) =
  exp(-lambda_i(x)) lambda_i(x)^{y_i} / y_i!.
```

Ignoring constants independent of `x`, the negative log-likelihood is

```text
L(x) = sum_i lambda_i(x) - y_i log(lambda_i(x)).
```

This is nonlinear in `x` because the attenuation appears inside an exponential.
It is also naturally constrained by `x >= 0` for attenuation.

## Log Transform And Weighted Least Squares

When background is negligible and counts are not too small, define

```text
l_i = -log(Y_i / I_i).
```

For high counts, `l_i` is approximately `[A x]_i` plus noise. A delta-method
calculation gives variance roughly `1 / Y_i`, so the weight is proportional to
`Y_i`. This leads to

```text
Phi(x) = 1/2 ||W^{1/2}(A x - l)||_2^2,
W_ii approx Y_i.
```

This approximation is useful because it gives a quadratic data term. It can be
bad when counts are zero, background is important, or beam-hardening and scatter
dominate the model error.

## Penalized Reconstruction

Statistical CT usually solves

```text
minimize_x  L(x) + beta R(x)
subject to x >= 0,
```

or the weighted least-squares version

```text
minimize_x  1/2 ||W^{1/2}(A x - l)||_2^2 + beta R(x).
```

Here `R` encodes prior structure such as smoothness or edge preservation.
Increasing `beta` reduces variance but increases bias and resolution loss.

## Worked Example: Two Rays, One Pixel

Suppose one unknown attenuation `x` is measured by two rays of equal path length
one. Incident counts are `I = [1000, 1000]` and measured counts are
`Y = [800, 200]`. The log data are

```text
l_1 = -log(0.8)  approx 0.223,
l_2 = -log(0.2)  approx 1.609.
```

The weighted least-squares estimate with weights `W = diag(800, 200)` is

```text
x_hat = (800 l_1 + 200 l_2) / (800 + 200)
      approx 0.500.
```

The unweighted average is about `0.916`. The difference is not arbitrary: the
high-count measurement is less noisy under the approximate model, so it has more
influence.

## Reconstruction Workflow

1. Start with raw counts and incident-flux calibration.
2. Decide whether to model counts directly or use log-transformed data.
3. Include background, blank scans, and invalid counts explicitly.
4. Build `A` from the acquisition geometry.
5. Choose `R(x)` and `beta` based on the desired bias-variance tradeoff.
6. Use an optimizer that respects nonnegativity and the selected data term.

## Common Failure Modes

- Taking logs of zero counts without a stated correction.
- Using equal weights after a log transform.
- Treating scatter or beam hardening as random noise when it is model bias.
- Comparing algorithms at different regularization strengths without matching
  resolution or noise.
- Reporting visual quality without checking the data fit under the count model.

## Exercises

1. Derive the negative log-likelihood for independent Poisson CT counts.
2. Use the delta method to explain why log-count variance is approximately
   inverse to the observed count.
3. Compute the weighted average estimate for one pixel with
   `Y = [900, 100]`, `I = [1000, 1000]`.
4. State when weighted least squares is preferable to direct Poisson likelihood.
5. Give one modeling error that increasing `beta` cannot fix.

## Source Notes

Primary source lane: `docs/computational-imaging-source-notes.md`, especially
the statistical image reconstruction and transmission CT lanes. No restricted
source prose is copied.

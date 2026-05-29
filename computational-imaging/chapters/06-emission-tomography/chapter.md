---
title: Emission Tomography
status: drafted
sources:
  - computational-imaging-source-notes section-emission-tomography
kg_deps: []
exports:
  - def:computational-imaging-emission-tomography
  - thm:computational-imaging-emission-tomography
---

<!-- markdownlint-disable MD028 -->

## Question

How do PET and SPECT reconstruction differ from transmission CT when the object
emits the measured photons?

## Learning Targets

- Write the emission tomography Poisson model.
- Interpret the system matrix as detection probability or sensitivity.
- Derive the multiplicative EM update for a nonnegative activity image.
- Add penalization without losing the role of the likelihood.
- Explain why attenuation, scatter, randoms, and normalization belong in the
  forward model.

## Prerequisites

This chapter assumes imaging models, Poisson likelihood, and adjoint operators.
Its source ID is `computational-imaging-source-notes section-emission-tomography`.

## Opening Problem

In transmission CT, large attenuation means fewer detected photons along a ray.
In emission tomography, the unknown object is the photon source itself. A bright
voxel should increase expected counts in detector bins that can see it. The sign
of the physics has changed, so the reconstruction model must change too.

## Core Definitions

> [!def] Emission Tomography Model {#def:computational-imaging-emission-tomography}
> Let `x_j >= 0` be activity in voxel `j`. The expected count in detector bin
> `i` is
>
> ```text
> lambda_i(x) = sum_j a_ij x_j + r_i = [A x]_i + r_i,
> ```
>
> where `a_ij` is the probability or sensitivity contribution from voxel `j` to
> bin `i`, and `r_i` is known or estimated background. The measured count
> `Y_i` is modeled as Poisson with mean `lambda_i(x)`.

> [!thm] EM Update Test {#thm:computational-imaging-emission-tomography}
> The classical emission EM update is appropriate only for a nonnegative
> Poisson linear-emission model with a matched forward projector, backprojector,
> and sensitivity image.

## Likelihood And Gradient

Ignoring constants independent of `x`, the negative log-likelihood is

```text
L(x) = sum_i ([A x]_i + r_i) - y_i log([A x]_i + r_i).
```

The gradient for positive means is

```text
grad L(x) =
  A^T 1 - A^T (y / (A x + r)),
```

where division is componentwise. The term `A^T 1` is the sensitivity image. A
voxel with low sensitivity has little chance of producing recorded counts; the
algorithm must account for that before interpreting low activity.

## EM Update

For `r = 0`, the maximum-likelihood EM update is

```text
x_j^{new} =
  x_j^{old} / s_j
  * sum_i a_ij y_i / [A x^{old}]_i,
s_j = sum_i a_ij.
```

In vector notation,

```text
x^{new} = x^{old} * A^T(y / (A x^{old})) / (A^T 1),
```

with componentwise multiplication and division.

The update preserves nonnegativity when started from a positive image. It also
tends to increase likelihood, but unregularized iterations can amplify noise if
run too long.

## Penalized Likelihood

A penalized emission reconstruction solves

```text
minimize_x  L(x) + beta R(x)
subject to x >= 0.
```

The penalty may be quadratic, edge-preserving, anatomical, or learned. Once
`R(x)` is added, the pure EM multiplicative update no longer directly applies.
One uses surrogate functions, ordered subsets with caution, proximal methods, or
other monotone/controlled optimization strategies.

## Worked Example: Two Voxels, Two Bins

Let

```text
A = [1  0.5
     0.2 1],
y = [12, 8]^T,
x^0 = [5, 5]^T,
r = 0.
```

Forward projection gives

```text
A x^0 = [7.5, 6]^T.
```

The ratio image in data space is

```text
y / (A x^0) = [1.6, 1.3333]^T.
```

Backprojecting the ratio gives

```text
A^T ratio = [1(1.6)+0.2(1.3333),
             0.5(1.6)+1(1.3333)]
          = [1.8667, 2.1333].
```

The sensitivity is

```text
A^T 1 = [1.2, 1.5].
```

Thus

```text
x^1 = [5, 5] * [1.8667/1.2, 2.1333/1.5]
     approx [7.7778, 7.1111].
```

The update increases both voxels because the measured counts are larger than
the predicted counts.

## Modeling Corrections

Emission systems require correction terms that are easy to hide incorrectly:

- Attenuation changes the probability that emitted photons reach detectors.
- Scatter moves photons into wrong bins.
- Random coincidences add background in PET.
- Detector normalization changes sensitivity across bins.
- Motion changes the relationship between activity and detection geometry.

These effects belong in `A`, `r`, or the acquisition model before they belong in
postprocessing.

## Exercises

1. Derive the gradient of the emission negative log-likelihood.
2. Compute one EM update for a one-voxel system with `a = [1, 2]`,
   `y = [3, 8]`, and `x^0 = 2`.
3. Explain why EM preserves nonnegativity.
4. Give one reason unregularized EM should not be iterated blindly until the
   image looks sharp.
5. State how a known random background `r_i` changes the likelihood.

## Source Notes

Primary source lane: `docs/computational-imaging-source-notes.md`, especially
the emission tomography and statistical reconstruction lanes. No restricted
source prose is copied.

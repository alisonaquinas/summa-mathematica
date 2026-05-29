---
title: Imaging Models
status: drafted
sources:
  - computational-imaging-source-notes section-imaging-models
kg_deps: []
exports:
  - def:computational-imaging-imaging-models
  - thm:computational-imaging-imaging-models
---

<!-- markdownlint-disable MD028 -->

## Question

How does an imaging problem become a mathematical inverse problem rather than a
picture-processing task?

## Learning Targets

- Write a forward model as an operator equation before choosing a reconstruction
  method.
- Build a finite system matrix from pixels, rays, samples, or basis functions.
- Match Gaussian, Poisson, and approximate weighted least-squares noise models to
  the data actually measured.
- Separate modeling error from reconstruction error.
- Use the model to choose a workflow for deblurring, tomography, Fourier
  sampling, or emission imaging.

## Prerequisites

The chapter assumes linear algebra, discrete signals, basic probability, and the
Fourier-transform conventions from the prerequisite books. The local source lane
is `computational-imaging-source-notes section-imaging-models`; this chapter uses
that lane as boundary evidence and gives a clean-room synthesis.

## Opening Problem

A detector records the five numbers

```text
y = [6.9, 8.1, 4.0, 1.8, 0.7].
```

One student says to sharpen the vector. A second says to solve a least-squares
problem. A third says to first ask what generated the measurements. Only the
third response is an imaging response. Without a forward model, there is no
mathematical distinction between blur, missing angles, attenuation, detector
gain, photon noise, or a wrong object class.

## Core Definitions

> [!def] Imaging Model {#def:computational-imaging-imaging-models}
> An imaging model consists of an unknown object `x`, a measurement vector `y`,
> a forward operator `A`, and a noise law for the discrepancy between `Ax` and
> `y`. In a discretized model this is written
>
> ```text
> y = A x + e
> ```
>
> for additive noise, or `y_i ~ p_i(. ; [Ax]_i)` when the detector statistics
> are not additive Gaussian. The system matrix entry `a_ij` measures how much
> object coefficient `x_j` contributes to measurement `y_i`.

The definition is deliberately operator-first. The same image array can stand
for attenuation in CT, activity in emission tomography, spin density in MR, or a
reflectance map in restoration. The symbol `x` is not enough. The physics enters
through `A`; the statistics enter through the data term.

> [!thm] Modeling Test {#thm:computational-imaging-imaging-models}
> A reconstruction claim is well posed only after it specifies the object space,
> measurement space, forward operator, noise model, and admissible constraints or
> penalties. Changing any one of these changes the estimator.

## The Forward Operator

A forward model predicts measurements from an object. Common examples are:

- Deblurring: `A = H`, where `H` is convolution by a point-spread function.
- Parallel-beam CT: `[Ax]_{i,k}` approximates the line integral of attenuation
  over ray `i` at angle `theta_k`.
- MR sampling: `[Ax]_m = sum_j x_j exp(-2 pi i k_m dot r_j)` for sampled
  spatial frequency `k_m`.
- Emission tomography: `[Ax]_i` is the expected count at detector bin `i` after
  sensitivity, attenuation, scatter, and blur corrections.

A nonexample is an image-quality slogan such as "recover the true edges." That
is a goal, not a forward model. To become a model it must say which measurements
would be observed from a proposed object.

## System Matrices

Discretization replaces an infinite-dimensional operator by a finite matrix.
For a pixel basis `phi_j`, write

```text
f(r) approx sum_j x_j phi_j(r).
```

For a line-integral scanner, the matrix entry is approximately the intersection
length of ray `i` with pixel `j`. For a blur model, row `i` stores shifted kernel
weights. For Fourier samples, row `m` stores complex exponentials evaluated at
pixel centers.

The matrix need not be formed explicitly. Many large reconstructions need only
two routines:

```text
forward(x)      returns A x
backproject(z)  returns A^* z
```

The adjoint is not optional. Gradient methods, normal equations, EM
sensitivity terms, and resolution calculations all use the same backprojection
logic.

## Noise Models

The noise model determines the data fidelity term.

For additive white Gaussian noise with variance `sigma^2`,

```text
Phi(x) = (1 / (2 sigma^2)) ||A x - y||_2^2.
```

For independent Gaussian measurements with covariance `C`,

```text
Phi(x) = 1/2 (A x - y)^T C^{-1} (A x - y).
```

For transmission CT photon counts, the raw counts are closer to Poisson than to
Gaussian. After logarithms one often uses a weighted least-squares approximation,
where high-count rays receive larger weights than low-count rays. For emission
tomography, the Poisson mean is usually modeled directly as `Ax + r`, with
background/random contribution `r`.

## Worked Example: Three-Pixel Deblur

Let the object be `x = [x_1, x_2, x_3]^T` and let the detector blur adjacent
pixels:

```text
A = [0.75 0.25 0.00
     0.25 0.50 0.25
     0.00 0.25 0.75],
y = [3, 4, 5]^T.
```

With Gaussian noise, the unregularized estimate solves

```text
A^T A x = A^T y.
```

Here `A` is symmetric, so `A^T A = A^2`. A tempting sharp guess is
`x = [2, 4, 6]^T`, but it fails the forward check:

```text
0.75(2) + 0.25(4) = 2.5
```

The first predicted measurement would be `2.5`, not `3`. Solving the linear
system instead gives

```text
x = [2.6667, 4.0000, 5.3333]^T.
```

The model did useful work. It forced the distinction between a plausible sharp
image and the object whose blurred prediction matches the measurements.

## Reconstruction Workflow

1. Choose the object representation: pixels, voxels, basis functions, or a
   continuous model used only for analysis.
2. Define `A` by measurement physics, not by the desired algorithm.
3. Implement both `A x` and `A^* z`; test adjointness with
   `<A x, z> = <x, A^* z>`.
4. Choose the noise law and derive the data term.
5. Add constraints or regularization only after the data model is clear.
6. Validate with simulated data where the ground truth is known.

## Common Failure Modes

- Treating a display image as the measured data.
- Using unweighted least squares for photon-limited measurements without checking
  the count regime.
- Calling a transpose routine a backprojector without testing the adjoint.
- Changing pixel size but not updating ray lengths, Fourier phases, or noise
  weights.
- Judging the model only by visual sharpness instead of data fit and uncertainty.

## Exercises

1. For a two-pixel blur with kernel `[1/4, 1/2, 1/4]` and zero boundary
   extension, write the `2 x 2` system matrix.
2. Give one reason a Poisson model is natural for photon counts and one reason a
   Gaussian approximation may still be used after preprocessing.
3. State an adjointness test for a CT projector/backprojector pair.
4. Build a forward model for missing Fourier samples using a mask `M` and a
   discrete Fourier transform `F`.
5. Explain why "make the image smoother" is not a forward model.

## Source Notes

Primary source lane: `docs/computational-imaging-source-notes.md`, especially
the statistical image reconstruction and modality-specific reconstruction lanes.
No restricted source prose is copied.

---
title: MR And Fourier Sample Reconstruction
status: drafted
sources:
  - computational-imaging-source-notes section-mr-and-fourier-sample-reconstruction
kg_deps: []
exports:
  - def:computational-imaging-mr-and-fourier-sample-reconstruction
  - thm:computational-imaging-mr-and-fourier-sample-reconstruction
---

<!-- markdownlint-disable MD028 -->

## Question

How do images get reconstructed when the scanner measures Fourier samples rather
than line integrals?

## Learning Targets

- Model MR-style k-space samples with a Fourier forward operator.
- Distinguish Cartesian FFT reconstruction from nonuniform Fourier inversion.
- Write a regularized reconstruction for undersampled k-space.
- Connect deblurring and restoration to the same inverse-problem template.
- Identify when learned reconstruction is replacing a prior, an optimizer, or a
  postprocessor.

## Prerequisites

This chapter assumes discrete Fourier transforms, imaging models, and
regularization. Its source ID is
`computational-imaging-source-notes section-mr-and-fourier-sample-reconstruction`.

## Opening Problem

MR data are often displayed as an image only after inverse Fourier
reconstruction. The raw samples live in k-space. If the samples are missing,
nonuniform, noisy, or coil-dependent, a plain inverse FFT may not be the right
inverse problem.

## Core Definitions

> [!def] Fourier-Sample Imaging Model {#def:computational-imaging-mr-and-fourier-sample-reconstruction}
> A Fourier-sample reconstruction model has measurements
>
> ```text
> y_m = sum_j x_j exp(-2 pi i k_m dot r_j) + e_m,
> ```
>
> or, in operator notation, `y = M F x + e` for Cartesian samples selected by
> mask `M`. Nonuniform samples replace `M F` by a nonuniform Fourier operator.

> [!thm] Fourier Reconstruction Route Test {#thm:computational-imaging-mr-and-fourier-sample-reconstruction}
> Use direct inverse FFT only when the data are sufficiently sampled on the
> required Cartesian grid and preprocessing has handled coil, phase, and density
> effects. Otherwise use a forward operator that matches the actual samples.

## Cartesian K-Space

For fully sampled Cartesian k-space, the image can be reconstructed by inverse
FFT after normalization and standard corrections:

```text
x_hat = F^{-1} y.
```

If a sampling mask `M` removes phase-encode lines, the model is

```text
y = M F x + e.
```

The zero-filled inverse FFT

```text
x_zf = F^{-1} M^T y
```

is a backprojection, not a complete reconstruction. It shows aliasing and blur
from missing Fourier information.

## Nonuniform Samples

Radial, spiral, and other trajectories measure k-space at non-Cartesian
locations. The forward operator is

```text
[A x]_m = sum_j x_j exp(-2 pi i k_m dot r_j).
```

Reconstruction options include gridding followed by FFT, nonuniform FFT methods,
or iterative least squares:

```text
minimize_x  1/2 ||A x - y||_2^2 + beta R(x).
```

Density compensation appears because nonuniform trajectories do not sample
Fourier space evenly. It is a quadrature/modeling issue, not a display choice.

## Image Restoration

Deblurring and denoising fit the same template. A shift-invariant blur has

```text
y = H x + e,
```

where `H` is convolution. If periodic boundary conditions are appropriate, `H`
diagonalizes in the Fourier domain:

```text
F y = diag(F h) F x + F e.
```

Small values of `F h` make direct inverse filtering unstable. Regularized
deconvolution uses

```text
minimize_x  1/2 ||H x - y||_2^2 + beta R(x).
```

Thus MR undersampling, Fourier-sample inversion, and deblurring share a forward
operator plus regularizer structure.

## Worked Example: Missing Every Other Fourier Sample

In one dimension, suppose `M` keeps only even Fourier indices. The zero-filled
inverse FFT cannot distinguish an image from a shifted alias that agrees on
those sampled frequencies. The backprojected image contains overlapping copies.

Regularized reconstruction adds information. With a sparse-gradient prior,

```text
minimize_x  1/2 ||M F x - y||_2^2 + beta ||D x||_1,
```

the selected image is the one that fits measured k-space and has small total
variation. This can work well for piecewise-smooth objects. It can fail for
texture or features not represented by the penalty.

## Learned Reconstruction

Learned reconstruction methods can enter three places:

- learned postprocessing after an analytic or iterative reconstruction;
- learned priors or denoisers inside an iterative scheme;
- learned end-to-end maps from measurements to images.

The forward model should still be stated. A network trained on zero-filled MR
images is not automatically valid for a different sampling mask, coil setup,
noise level, anatomy, or artifact distribution. Data consistency terms are one
way to keep measured k-space from being overwritten.

## Exercises

1. Write the matrix row for a Fourier sample at frequency `k_m`.
2. Explain why zero-filled inverse FFT is a backprojection for masked k-space.
3. State one reason density compensation is needed for nonuniform samples.
4. Derive the Tikhonov solution for a convolution blur diagonalized by the DFT.
5. Give one failure mode of a learned reconstruction trained on a fixed sampling
   pattern.

## Source Notes

Primary source lane: `docs/computational-imaging-source-notes.md`, especially
the MR, Fourier-sample, image-restoration, and learned-reconstruction boundary
notes. No restricted source prose is copied.

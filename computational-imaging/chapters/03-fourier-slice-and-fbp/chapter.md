---
title: Fourier Slice And FBP
status: drafted
sources:
  - computational-imaging-source-notes section-fourier-slice-and-fbp
kg_deps: []
exports:
  - def:computational-imaging-fourier-slice-and-fbp
  - thm:computational-imaging-fourier-slice-and-fbp
---

<!-- markdownlint-disable MD028 -->

## Question

Why does CT reconstruction filter the projection data before backprojecting
them?

## Learning Targets

- State the Fourier slice theorem in a CT reconstruction convention.
- Explain the ramp filter as a correction for polar Fourier sampling density.
- Write the filtered backprojection reconstruction workflow.
- Identify sampling limits: angular spacing, detector spacing, and interpolation.
- Distinguish analytic FBP from iterative statistical reconstruction.

## Prerequisites

The chapter assumes the Radon-transform notation from the previous chapter and
basic one- and two-dimensional Fourier transforms. Its source ID is
`computational-imaging-source-notes section-fourier-slice-and-fbp`.

## Opening Problem

Backprojection alone smears every projection value back across the image along
the ray that produced it. If we backproject all angles, the object appears, but
blurred. The missing step is not cosmetic sharpening. It is the frequency-domain
weight required by the Radon transform geometry.

## Core Definitions

> [!def] Fourier Slice And Filtered Backprojection {#def:computational-imaging-fourier-slice-and-fbp}
> Let `p_theta(s) = (R f)(theta, s)`. The one-dimensional Fourier transform of
> `p_theta` in `s` equals the two-dimensional Fourier transform of `f` restricted
> to the radial line through angle `theta`:
>
> ```text
> F_s[p_theta](omega) = F_2[f](omega cos(theta), omega sin(theta)).
> ```
>
> Filtered backprojection first filters each projection by multiplier `|omega|`
> and then backprojects the filtered projections over angle.

> [!thm] FBP Applicability Test {#thm:computational-imaging-fourier-slice-and-fbp}
> Classical filtered backprojection is the correct analytic route when the data
> approximate full parallel-beam line integrals over enough angles and detector
> samples. Sparse, noisy, truncated, nonlinear, or strongly nonuniform data need
> modified filters, rebinning, or iterative reconstruction.

## Why The Ramp Filter Appears

The inverse Fourier formula in two dimensions is

```text
f(r) = integral F_2[f](xi) exp(2 pi i r dot xi) d xi.
```

Use polar frequency coordinates

```text
xi = omega n_theta.
```

The area element contributes a Jacobian factor proportional to `|omega|`. The
Fourier slice theorem supplies the values of `F_2[f]` on radial lines, but the
inverse integral still needs the polar weight. That weight is the ramp filter.

Without the ramp, low frequencies are overrepresented by backprojection. The
image is recognizable but blurred.

## Filtered Backprojection Workflow

For sampled projections `p[k, m]`, with angle index `k` and detector index `m`:

1. For each angle, take a one-dimensional FFT in the detector coordinate.
2. Multiply by a frequency response such as `|omega| W(omega)`, where `W` is an
   optional window controlling high-frequency noise.
3. Inverse FFT to obtain filtered projections `q[k, m]`.
4. For each image pixel `r_j`, compute detector coordinate
   `s = r_j dot n_{theta_k}`.
5. Interpolate `q[k, s]` from detector samples and sum over angles.

In continuous notation,

```text
f(r) = integral_0^pi q_theta(r dot n_theta) d theta,
q_theta = h * p_theta,
F[h](omega) = |omega|.
```

The constants depend on Fourier convention and angular quadrature. The operator
structure does not.

## Worked Example: One Frequency Component

Let

```text
f(x, y) = cos(2 pi alpha x).
```

Its Fourier transform is concentrated at `(alpha, 0)` and `(-alpha, 0)`. The
Fourier slice theorem predicts that projections at `theta = 0` see frequency
`alpha` in detector coordinate `s`, while projections near `theta = pi/2` see
near-zero detector frequency for this component. Thus a vertical stripe pattern
is not equally visible in all projection angles.

FBP recombines these directional frequency measurements. If the angular grid is
too sparse near the relevant directions, the recovered stripe aliases or streaks.

## Sampling And Windows

Three sampling decisions control the quality of FBP:

- Detector spacing limits recoverable radial frequency.
- Angular spacing limits directional frequency coverage.
- Interpolation from detector samples to `r dot n_theta` introduces numerical
  blur if too crude.

The ideal ramp filter amplifies high frequencies, including high-frequency
noise. Practical filters often multiply `|omega|` by a low-pass window. This
reduces noise and ringing at the cost of spatial resolution.

## Boundary Cases

FBP is not a universal inverse-problem solver.

- With missing angles, the unsampled Fourier wedge cannot be recovered by the
  theorem alone.
- With very low photon counts, the log-transformed line integrals have
  nonuniform noise.
- With fan-beam or cone-beam data, geometry must be handled before using a
  parallel-beam formula.
- With object constraints such as nonnegativity or sparsity, iterative methods
  may use information that FBP does not encode.

## Exercises

1. State the Fourier slice theorem for angle `theta = 0` and interpret it in
   words.
2. Explain why plain backprojection overweights low frequencies.
3. Write pseudocode for FBP using `project_fft`, `ramp_filter`, and
   `backproject`.
4. Describe the effect of replacing the ramp by a ramp times a low-pass window.
5. Give one data defect that cannot be repaired by changing only the FBP display
   window.

## Source Notes

Primary source lane: `docs/computational-imaging-source-notes.md`, especially
the analytical tomography and sampling portions. No restricted source prose is
copied.

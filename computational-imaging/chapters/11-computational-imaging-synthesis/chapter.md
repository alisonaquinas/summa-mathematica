---
title: Computational Imaging Synthesis
status: drafted
sources:
  - computational-imaging-source-notes section-computational-imaging-synthesis
kg_deps: []
exports:
  - def:computational-imaging-computational-imaging-synthesis
  - thm:computational-imaging-computational-imaging-synthesis
---

<!-- markdownlint-disable MD028 -->

## Question

How should a new computational-imaging problem be routed from physics to a
working reconstruction workflow?

## Learning Targets

- Route a problem through geometry, statistics, regularization, optimization,
  and quality analysis.
- Choose handoffs among CT, emission tomography, MR/Fourier sampling, deblurring,
  compressive sensing, Bayesian modeling, and learned reconstruction.
- Write a complete reconstruction specification before implementing algorithms.
- Identify which claims require simulation, phantom studies, or uncertainty
  analysis.
- Build a continuation map into adjacent books.

## Prerequisites

This chapter synthesizes the previous computational-imaging chapters and assumes
their notation. Its source ID is
`computational-imaging-source-notes section-computational-imaging-synthesis`.

## Opening Problem

A lab proposes a low-dose, sparse-angle scanner with a neural network
reconstruction. The proposal says the network "removes streak artifacts." That
is not yet a reconstruction specification. The missing questions are:

- What rays or Fourier samples are measured?
- What is the noise law?
- What constraints or priors select among compatible images?
- Does the algorithm enforce data consistency?
- What task defines success?

Computational imaging begins when those questions are made explicit.

## Core Definitions

> [!def] Computational Imaging Route {#def:computational-imaging-computational-imaging-synthesis}
> A complete computational-imaging route specifies the object model, acquisition
> geometry, forward operator, noise model, reconstruction objective or estimator,
> optimization method, and quality metric. The route is valid only for the
> assumptions under which these pieces match.

> [!thm] Handoff Test {#thm:computational-imaging-computational-imaging-synthesis}
> When a problem changes its load-bearing structure, route it to the chapter or
> neighboring book that owns that structure: geometry for ray/Fourier sampling,
> statistics for likelihood and uncertainty, optimization for algorithms,
> machine learning for training behavior, and computer vision for scene-level
> interpretation.

## The Reconstruction Specification

A minimal specification should answer:

1. Object: What does `x` represent, and what constraints apply?
2. Forward model: What is `A`, and how are `A x` and `A^* z` computed?
3. Data: What are the measured values before preprocessing?
4. Statistics: What is the likelihood or noise approximation?
5. Regularization: What penalty, prior, denoiser, or learned model selects an
   image?
6. Solver: What algorithm is used, and what objective does it decrease?
7. Validation: What phantoms, simulated data, real data, and task metrics are
   used?

If any line is missing, the result may still be useful engineering, but it is
not yet a transparent mathematical reconstruction.

## Modality Handoffs

CT route:

```text
attenuation -> line integrals/counts -> Radon or fan/cone geometry
-> FBP, WLS, or penalized likelihood -> resolution/noise analysis
```

Emission route:

```text
activity -> detector-bin Poisson means -> EM or penalized likelihood
-> sensitivity/background correction -> task-based quantification
```

MR/Fourier route:

```text
spin-density-like image -> k-space samples -> FFT, NUFFT, or regularized inverse
-> data consistency and coil/trajectory corrections
```

Restoration route:

```text
image -> blur/noise operator -> deconvolution or variational recovery
-> boundary-condition and resolution checks
```

## Compressive Sensing And Variational Imaging

Compressive sensing enters when the sampling operator is incomplete but the
object is assumed sparse or compressible in a transform. A common route is

```text
minimize_x  1/2 ||A x - y||_2^2 + beta ||Psi x||_1,
```

or the constrained form

```text
minimize_x ||Psi x||_1 subject to ||A x - y||_2 <= epsilon.
```

Variational imaging is the broader calculus-of-variations language for choosing
an image by minimizing data fit plus image energy, such as total variation,
Huberized gradients, or higher-order smoothness. In both cases, the penalty is a
modeling claim about images. The claim should be checked against the task.

## Bayesian And Learned Reconstruction

Bayesian reconstruction asks for a posterior distribution:

```text
p(x | y) proportional to p(y | x) p(x).
```

MAP reconstruction gives one optimizer. Posterior sampling or approximation
gives uncertainty information, when computationally feasible.

Learned reconstruction uses training data to replace or augment parts of this
route. It may learn a prior, an unrolled optimizer, a denoiser, or a direct map.
The scientific risk is hallucination or domain shift: output may look plausible
while violating measurements or failing on new acquisition conditions. Data
consistency and out-of-distribution validation are therefore part of the
workflow, not optional polish.

## Worked Route: Sparse-Angle Low-Dose CT

1. Geometry: fan-beam rays with only a subset of angles.
2. Data: raw photon counts with low-count Poisson variation.
3. Forward model: `lambda_i(x) = I_i exp(-[A x]_i) + r_i`.
4. Objective:

   ```text
   minimize_x L(x) + beta TV(x),  x >= 0.
   ```

5. Solver: a monotone or controlled first-order/proximal method using matched
   projector and backprojector.
6. Comparison: FBP is a baseline but not the assumed data model.
7. Quality: compare lesion detectability or quantitative bias at matched
   resolution/noise, not only visual streak reduction.

This route exposes where a learned method could enter: as a TV replacement, a
proximal denoiser, an unrolled solver, or postprocessing. Each choice has a
different validation burden.

## Continuation Map

- Harmonic analysis: abstract Fourier/Radon theory and transform estimates.
- Signal processing: sampling, filtering, stochastic signals, and detection
  outside imaging geometry.
- Numerical analysis: discretization, iterative solvers, conditioning, and
  convergence proofs.
- Probability/statistics: likelihood theory, Bayesian inference, and uncertainty
  modeling independent of scanner geometry.
- Machine learning: training objectives, generalization, learned priors, and
  domain shift.
- Computer vision: segmentation, registration, SLAM, and semantic scene
  interpretation after reconstruction.

## Exercises

1. Write a complete reconstruction specification for deblurring a noisy
   microscope image.
2. Route a PET reconstruction problem through object, operator, likelihood,
   regularization, solver, and quality metric.
3. Explain where compressive sensing enters an undersampled MR problem.
4. State the difference between MAP estimation and posterior uncertainty.
5. Give one data-consistency test for a learned reconstruction.

## Source Notes

Primary source lane: `docs/computational-imaging-source-notes.md`, especially
the durable topic lanes and neighboring-family routing notes. No restricted
source prose is copied.

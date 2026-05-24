---
title: Filtering
status: tested
sources:
  - computer-vision-repo-derived ch.2
kg_deps:
  def:computer-vision-filtering: []
  thm:computer-vision-filtering-test:
    - def:computer-vision-filtering
exports:
  - def:computer-vision-filtering
  - thm:computer-vision-filtering-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use filtering as a real computer-vision tool rather than a vocabulary list?

## Objections

One objection says practical vision systems only need code and data. Another says modern learned models make classical models optional. A third says visual inspection is enough when outputs look plausible.

## On The Contrary

A vision result is trustworthy only when image evidence, model assumptions, and task metrics agree.

## Main Answer

> [!def] Computer Vision Filtering {#def:computer-vision-filtering}
> For image `I`, convolution computes `J[y,x]=sum_i sum_j h[i,j] I[y-i,x-j]`. Correlation uses `I[y+i,x+j]`. Symmetric smoothing kernels hide the difference; derivative kernels change sign.

> [!thm] Computer Vision Filtering Test {#thm:computer-vision-filtering-test}
> A solution for filtering is complete when it states the output, assumptions, computation, and a task-specific verification check.
> [!proof]
> The output determines what evidence counts. The assumptions determine which equations or algorithms are legal. The computation gives a candidate result. The metric, residual, or diagnostic check decides whether the result answers the intended vision task.

Load-bearing ideas:

- convolution
- kernel normalization
- boundary handling
- Gaussian smoothing
- median filtering
- bilateral filtering
- frequency intuition
- image pyramids

For image `I`, convolution computes `J[y,x]=sum_i sum_j h[i,j] I[y-i,x-j]`. Correlation uses `I[y+i,x+j]`. Symmetric smoothing kernels hide the difference; derivative kernels change sign.

Linear filters need kernel weights and boundary convention. Zero padding darkens borders, replication extends edge values, reflection avoids artificial dark steps, and valid convolution shrinks output. Gaussian filters are separable; median and bilateral filters are nonlinear.

For patch `[[10,10,10],[10,90,10],[10,10,10]]` and box kernel `1/9`, the center output is `(8*10+90)/9=18.89`. The impulse is suppressed but also spread into neighbors.

Report kernel normalization, boundary mode, scale `sigma`, and whether the target is denoising, sharpening, edge preservation, or multiscale search.

A dark halo after blur often comes from zero padding, not from scene content. A blurred corner after denoising means the smoothing scale is too large for the downstream feature task.

Figure note: Show a 3 by 3 patch, kernel weights, center arithmetic, and a Gaussian pyramid with each level half width and height.

> [!example] Routine construction {#ex:02-filtering-routine}
> **Problem.** Compute one filtered pixel.
>
> **Setup.** Patch center is 90, all neighbors 10, kernel is `1/9`.
>
> **Steps.**
>
> 1. Sum values.
> 2. Multiply by `1/9`.
> 3. Interpret smoothing.
>
> **Answer.** Output is `170/9=18.89`.
>
> **Check.** Weights sum to 1, so constant regions stay constant.

> [!example] Diagnostic check {#ex:02-filtering-diagnostic}
> **Problem.** Diagnose dark borders.
>
> **Setup.** A 5 by 5 average uses zero padding on a bright image.
>
> **Steps.**
>
> 1. Inspect boundary samples.
> 2. Find artificial zeros.
> 3. Use reflection or valid output.
>
> **Answer.** The border is a padding artifact.
>
> **Check.** Boundary mode explains the artifact.

## Working Method

1. State the target output and coordinate, label, or state space.
2. Name assumptions that make the selected model legal.
3. Compute with units, thresholds, residuals, and confidence visible.
4. Compare against a task metric and at least one failure case.
5. Report uncertainty, rejected evidence, or boundary conditions.

## Practice

1. **routine.** Apply `[1,2,1]/4` to row `[4,8,12]` at the center. Solution: `(4+16+12)/4=8`.
2. **conceptual.** When prefer median over Gaussian filtering? Solution: Median rejects sparse impulse noise; Gaussian handles small additive noise with blur.
3. **derivation.** Why is separable 5 by 5 Gaussian filtering cheaper than full 2D convolution? Solution: Full uses 25 multiplies per pixel; two 1D passes use 10.
4. **synthesis.** Design preprocessing for noisy edge detection. Solution: Use modest Gaussian or bilateral denoising, state sigma and boundary mode, then compute gradients.
5. **error-diagnosis.** A bilateral filter leaves grain in a textured wall. What failed? Solution: Range sigma or spatial support is too small for within-region averaging.

## Common Failure Mode

The common failure is choosing an algorithm before naming image evidence and output contract. The repair is to write a one-sentence task statement: input data, assumed model, computed output, and acceptance metric.

## Replies

To the first objection: implementation is necessary, but model checks explain when code output means anything. To the second: learned models still use image formation, geometry, data splits, losses, and metrics. To the third: plausible pictures can hide wrong coordinates, labels, identities, scale, or uncertainty.

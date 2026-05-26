---
title: Filtering
status: tested
sources:
  - computer-vision-repo-derived ch.2
kg_deps:
  def:computer-vision-filtering: []
  def:filtering-workflow:
    - def:computer-vision-filtering
  thm:computer-vision-filtering-test:
    - def:computer-vision-filtering
    - def:filtering-workflow
exports:
  - def:computer-vision-filtering
  - def:filtering-workflow
  - thm:computer-vision-filtering-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How can a learner actually use filtering on image data, with computations and checks visible?

## Objections

One objection says a computer-vision chapter should mostly name the standard algorithms because real systems use libraries. Another says deep models make classical derivations optional. A third says a plausible visual output is enough evidence that the method worked.

## On The Contrary

A vision result is trustworthy only when the image evidence, model assumptions, computation, and task metric all point to the same conclusion.

## Main Answer

> [!def] Computer Vision Filtering {#def:computer-vision-filtering}
> Filtering replaces each pixel by a function of nearby pixels. Linear filtering uses convolution or correlation with a kernel; nonlinear filtering such as median or bilateral filtering depends on order or intensity similarity.

> [!def] Filtering Workflow {#def:filtering-workflow}
> A filtering workflow names the kernel, normalization, boundary rule, noise model, and preserved signal before claiming an image has been improved.

> [!thm] Computer Vision Filtering Test {#thm:computer-vision-filtering-test}
> A filter choice is justified when the noise or scale target matches the operator and the result is checked against edge preservation, smoothing strength, and boundary artifacts.
> [!proof]
> The output determines what evidence counts. The assumptions determine which equations or algorithms are legal. The computation gives a candidate result. The metric, residual, or diagnostic check decides whether the result answers the intended vision task.

Source-backed teaching targets:

- convolution and correlation
- kernel normalization
- Gaussian and median filtering
- bilateral filtering
- frequency intuition
- pyramids

### Data Artifact

Patch artifact:

| Patch | Values | Center result |
| --- | --- | --- |
| average filter | `[[10,10,10],[10,90,10],[10,10,10]]` | `170/9=18.9` |
| median filter | same patch | `10` |
| vertical edge | `[[0,0,80],[0,0,80],[0,0,80]]` | average blurs edge to `26.7` |

The numbers show why a median removes an impulse while an average spreads it, and why a plain average damages sharp edges.

### Worked Procedure

Filtering workflow:
1. Identify whether the corruption is impulse noise, Gaussian-like noise, texture, or scale mismatch.
2. Pick the operator and kernel size from that model.
3. State boundary handling: crop, zero, reflect, or replicate.
4. Compute at least one patch by hand to verify normalization.
5. Inspect edge behavior and low-frequency/high-frequency effect.

These steps are deliberately small enough to audit by hand. A library call can replace arithmetic during implementation, but it cannot replace the model statement or the residual check.

### Source-Spine Notes

The chapter is aligned to Szeliski Ch. 3; Solem PCV filtering companion. Restricted external sources are used as boundary references only; the teachable prose and examples here are clean-room, repo-owned synthesis. The practical requirement is that a learner can execute the core idea without needing the external book open beside them.

> [!example] Median Impulse {#ex:02-filtering-median-impulse}
> **Problem.** Compare mean and median on an impulse patch.
>
> **Setup.** Use `[[10,10,10],[10,90,10],[10,10,10]]`.
>
> **Steps.**
>
> 1. Sum the nine values for the mean.
> 2. Sort the nine values for the median.
> 3. Interpret which output matches the surrounding region.
>
> **Answer.** The mean is `18.9`; the median is `10`.
>
> **Check.** Median is better for isolated impulse noise.

> [!example] Separable Gaussian {#ex:02-filtering-separable-gaussian}
> **Problem.** Estimate separable Gaussian cost.
>
> **Setup.** A `7 x 7` kernel is applied to each pixel.
>
> **Steps.**
>
> 1. Count 49 multiply-adds for direct convolution.
> 2. Use two one-dimensional passes of length 7.
> 3. Compare 14 operations to 49.
>
> **Answer.** Separable filtering reduces work from 49 to 14 per pixel.
>
> **Check.** The kernel must actually be separable.

> [!example] Boundary Check {#ex:02-filtering-boundary-check}
> **Problem.** Diagnose a dark border after blur.
>
> **Setup.** Zero padding was used on a bright image.
>
> **Steps.**
>
> 1. Check padding rule.
> 2. Compute a corner average with zeros.
> 3. Switch to reflect padding if border intensity is artificial.
>
> **Answer.** The dark border is a boundary artifact.
>
> **Check.** The scene did not contain black pixels outside the image.

## Working Method

1. State the desired output and coordinate, label, state, or metric space.
2. Name the assumptions that make the chosen model legal.
3. Compute one representative artifact by hand: a table, residual, mask, cost, or trace.
4. Compare the result with the declared task metric.
5. Report one failure mode and the evidence that would reveal it.

## Practice

1. **routine.** Average the center of patch `[[1,2,1],[2,6,2],[1,2,1]]` with a normalized box filter. Solution: The sum is 18, so the normalized average is 2.
2. **conceptual.** Why does a Gaussian blur remove high-frequency noise? Solution: Local averaging damps rapid alternation more than slowly varying structure; in frequency terms it is low-pass.
3. **derivation.** Explain why a two-pass separable `5 x 5` Gaussian costs 10 samples, not 25. Solution: Apply a length-5 horizontal kernel and then a length-5 vertical kernel.
4. **synthesis.** Choose a denoising method for salt-and-pepper noise on document text. Solution: Use median filtering or a small rank filter, then check that strokes remain connected.
5. **error-diagnosis.** A bilateral filter leaves speckles in a flat wall. What parameter is too conservative? Solution: The range or spatial scale may be too small, so similar noisy values are not averaged enough.

## Common Failure Mode

The common failure is naming a filter without a noise model. Repair it by pairing the artifact to a noise assumption and one preserved-feature check.

## Replies

To the first objection: libraries are useful after the model and checks are named; otherwise their output is hard to audit. To the second: learned systems still rely on visual data assumptions, losses, metrics, and failure analysis. To the third: plausible pictures can hide wrong coordinates, labels, identities, scale, or uncertainty.

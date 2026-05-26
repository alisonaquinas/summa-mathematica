---
title: Edges And Corners
status: tested
sources:
  - computer-vision-repo-derived ch.3
kg_deps:
  def:computer-vision-edges-and-corners: []
  def:edges-and-corners-workflow:
    - def:computer-vision-edges-and-corners
  thm:computer-vision-edges-and-corners-test:
    - def:computer-vision-edges-and-corners
    - def:edges-and-corners-workflow
exports:
  - def:computer-vision-edges-and-corners
  - def:edges-and-corners-workflow
  - thm:computer-vision-edges-and-corners-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How can a learner actually use edges and corners on image data, with computations and checks visible?

## Objections

One objection says a computer-vision chapter should mostly name the standard algorithms because real systems use libraries. Another says deep models make classical derivations optional. A third says a plausible visual output is enough evidence that the method worked.

## On The Contrary

A vision result is trustworthy only when the image evidence, model assumptions, computation, and task metric all point to the same conclusion.

## Main Answer

> [!def] Computer Vision Edges And Corners {#def:computer-vision-edges-and-corners}
> Edges are high-gradient image events; corners are local neighborhoods with strong intensity change in two directions. Edge and corner detectors convert local derivative evidence into sparse geometric cues.

> [!def] Edges And Corners Workflow {#def:edges-and-corners-workflow}
> An edge/corner workflow states the derivative scale, suppression rule, threshold rule, repeatability target, and failure mode before using features downstream.

> [!thm] Computer Vision Edges And Corners Test {#thm:computer-vision-edges-and-corners-test}
> A detector output is defensible when gradient evidence, scale, non-maximum suppression or tensor eigenvalues, and threshold decisions are all visible.
> [!proof]
> The output determines what evidence counts. The assumptions determine which equations or algorithms are legal. The computation gives a candidate result. The metric, residual, or diagnostic check decides whether the result answers the intended vision task.

Source-backed teaching targets:

- finite differences
- Canny
- non-maximum suppression
- hysteresis
- structure tensor
- Harris response
- scale

### Data Artifact

Canny trace artifact:

| Pixel | Magnitude | Direction bin | Local comparison | Decision |
| --- | ---: | --- | --- | --- |
| A | 12 | horizontal | neighbor magnitudes 8 and 5 | keep as local max |
| B | 9 | horizontal | neighbor magnitudes 14 and 3 | suppress |
| C | 5 | horizontal | connected to strong A and above low threshold | keep by hysteresis |

This table turns the usual Canny list into decisions a learner can audit.

### Worked Procedure

Corner workflow:
1. Smooth before differentiating if noise is present.
2. Compute `I_x` and `I_y` over a patch.
3. Accumulate the structure tensor entries `sum I_x^2`, `sum I_x I_y`, `sum I_y^2`.
4. Inspect eigenvalues or Harris response.
5. Reject low-response and non-repeatable points.

These steps are deliberately small enough to audit by hand. A library call can replace arithmetic during implementation, but it cannot replace the model statement or the residual check.

### Source-Spine Notes

The chapter is aligned to Szeliski Ch. 7; feature extraction skill lane. Restricted external sources are used as boundary references only; the teachable prose and examples here are clean-room, repo-owned synthesis. The practical requirement is that a learner can execute the core idea without needing the external book open beside them.

> [!example] Nms Trace {#ex:03-edges-and-corners-nms-trace}
> **Problem.** Apply non-maximum suppression.
>
> **Setup.** Magnitude at B is 9, but one directional neighbor is 14.
>
> **Steps.**
>
> 1. Compare only along the gradient direction.
> 2. Suppress if a directional neighbor is larger.
> 3. Keep local maxima for thresholding.
>
> **Answer.** B is suppressed.
>
> **Check.** Suppression uses direction, not all eight neighbors indiscriminately.

> [!example] Harris Eigenvalues {#ex:03-edges-and-corners-harris-eigenvalues}
> **Problem.** Classify a structure tensor.
>
> **Setup.** A patch has eigenvalues `lambda1=80`, `lambda2=70`.
>
> **Steps.**
>
> 1. Both eigenvalues are large.
> 2. Change is strong in two directions.
> 3. Classify as a corner-like region.
>
> **Answer.** The patch is a corner candidate.
>
> **Check.** An edge has one large and one small eigenvalue.

> [!example] Scale Failure {#ex:03-edges-and-corners-scale-failure}
> **Problem.** Diagnose missing large rounded corners.
>
> **Setup.** A detector uses a tiny derivative scale on a blurred rounded object.
>
> **Steps.**
>
> 1. Compare feature size with derivative scale.
> 2. Increase scale or use scale-space selection.
> 3. Check repeatability across views.
>
> **Answer.** The detector scale is mismatched.
>
> **Check.** The feature is not absent from the scene; it is absent at that scale.

## Working Method

1. State the desired output and coordinate, label, state, or metric space.
2. Name the assumptions that make the chosen model legal.
3. Compute one representative artifact by hand: a table, residual, mask, cost, or trace.
4. Compare the result with the declared task metric.
5. Report one failure mode and the evidence that would reveal it.

## Practice

1. **routine.** For gradients `(I_x,I_y)=(3,4)`, compute magnitude. Solution: The magnitude is 5.
2. **conceptual.** Why does hysteresis use high and low thresholds? Solution: High thresholds seed reliable edges; low thresholds keep connected weak edge pixels without admitting isolated noise.
3. **derivation.** A tensor has eigenvalues `(50,2)`. Is it an edge or corner? Solution: It is edge-like because variation is strong in only one direction.
4. **synthesis.** Plan feature detection for panorama stitching. Solution: Use scale-aware corner/blob detection, descriptors, ratio matching, RANSAC, and repeatability checks.
5. **error-diagnosis.** Edge map is full of texture. What should change? Solution: Increase smoothing, adjust thresholds, or use task-specific region evidence.

## Common Failure Mode

The common failure is accepting every high gradient as a useful edge. Repair it with suppression, threshold connectivity, and downstream repeatability checks.

## Replies

To the first objection: libraries are useful after the model and checks are named; otherwise their output is hard to audit. To the second: learned systems still rely on visual data assumptions, losses, metrics, and failure analysis. To the third: plausible pictures can hide wrong coordinates, labels, identities, scale, or uncertainty.

---
title: Edges And Corners
status: tested
sources:
  - computer-vision-repo-derived ch.3
kg_deps:
  def:computer-vision-edges-and-corners: []
  thm:computer-vision-edges-and-corners-test:
    - def:computer-vision-edges-and-corners
exports:
  - def:computer-vision-edges-and-corners
  - thm:computer-vision-edges-and-corners-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use edges and corners as a real computer-vision tool rather than a vocabulary list?

## Objections

One objection says practical vision systems only need code and data. Another says modern learned models make classical models optional. A third says visual inspection is enough when outputs look plausible.

## On The Contrary

A vision result is trustworthy only when image evidence, model assumptions, and task metrics agree.

## Main Answer

> [!def] Computer Vision Edges And Corners {#def:computer-vision-edges-and-corners}
> Finite differences estimate gradients. A horizontal stencil `[-1,0,1]/2` on row `[20,20,80]` gives `(80-20)/2=30`. Magnitude is `sqrt(I_x^2+I_y^2)` and orientation is `atan2(I_y,I_x)`.

> [!thm] Computer Vision Edges And Corners Test {#thm:computer-vision-edges-and-corners-test}
> A solution for edges and corners is complete when it states the output, assumptions, computation, and a task-specific verification check.
> [!proof]
> The output determines what evidence counts. The assumptions determine which equations or algorithms are legal. The computation gives a candidate result. The metric, residual, or diagnostic check decides whether the result answers the intended vision task.

Load-bearing ideas:

- finite differences
- gradient magnitude
- Canny pipeline
- non-maximum suppression
- hysteresis
- structure tensor
- Harris response
- scale selection

Finite differences estimate gradients. A horizontal stencil `[-1,0,1]/2` on row `[20,20,80]` gives `(80-20)/2=30`. Magnitude is `sqrt(I_x^2+I_y^2)` and orientation is `atan2(I_y,I_x)`.

Canny-style edge detection smooths, computes gradients, thins by non-maximum suppression, and connects weak edge pixels to strong ones by hysteresis. Corners use the structure tensor `M=[[sum I_x^2,sum I_x I_y],[sum I_x I_y,sum I_y^2]]`; Harris response is `R=det(M)-k trace(M)^2`.

Eigenvalues `(20,1)` are edge-like, `(18,16)` corner-like, and `(0.5,0.2)` flat/weak. A checkerboard has two-direction variation; a road stripe mostly has one-direction variation.

Report smoothing scale, derivative stencil, threshold values, response score, and repeatability under blur or viewpoint change.

Noise can create large derivative values without stable tensor eigenvalues. Excess smoothing can remove the corner the detector should preserve.

Figure note: Draw gradient arrows across an edge and tensor ellipses for flat, edge, and corner patches.

> [!example] Routine construction {#ex:03-edges-and-corners-routine}
> **Problem.** Compute a step-edge derivative.
>
> **Setup.** Use `[-1,0,1]/2` on row `[20,20,80]`.
>
> **Steps.**
>
> 1. Multiply left by `-1/2`.
> 2. Multiply right by `1/2`.
> 3. Add.
>
> **Answer.** Gradient is 30.
>
> **Check.** Sign depends on derivative convention.

> [!example] Diagnostic check {#ex:03-edges-and-corners-diagnostic}
> **Problem.** Diagnose noisy corners.
>
> **Setup.** No smoothing and low Harris threshold on a dim image.
>
> **Steps.**
>
> 1. Check scale.
> 2. Inspect eigenvalue stability.
> 3. Increase smoothing or threshold.
>
> **Answer.** Noise caused unstable derivatives.
>
> **Check.** Repeatability distinguishes structure from noise.

## Working Method

1. State the target output and coordinate, label, or state space.
2. Name assumptions that make the selected model legal.
3. Compute with units, thresholds, residuals, and confidence visible.
4. Compare against a task metric and at least one failure case.
5. Report uncertainty, rejected evidence, or boundary conditions.

## Practice

1. **routine.** For `I_x=3`, `I_y=4`, compute gradient magnitude. Solution: Magnitude is 5.
2. **conceptual.** Why does non-maximum suppression thin an edge? Solution: It keeps responses only if locally maximal along the gradient direction.
3. **derivation.** Classify tensor eigenvalues `(20,1)`, `(18,16)`, `(0.5,0.2)`. Solution: Edge, corner, and flat/weak respectively.
4. **synthesis.** Design facade point detection across two views. Solution: Smooth, detect Harris/scale-space points, suppress non-maxima, describe patches, check repeatability.
5. **error-diagnosis.** Canny contours break along a shadow. What matters? Solution: Smoothing and hysteresis thresholds, plus whether the shadow edge is task-relevant.

## Common Failure Mode

The common failure is choosing an algorithm before naming image evidence and output contract. The repair is to write a one-sentence task statement: input data, assumed model, computed output, and acceptance metric.

## Replies

To the first objection: implementation is necessary, but model checks explain when code output means anything. To the second: learned models still use image formation, geometry, data splits, losses, and metrics. To the third: plausible pictures can hide wrong coordinates, labels, identities, scale, or uncertainty.

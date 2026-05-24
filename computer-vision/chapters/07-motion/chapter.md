---
title: Motion
status: tested
sources:
  - computer-vision-repo-derived ch.7
kg_deps:
  def:computer-vision-motion: []
  thm:computer-vision-motion-test:
    - def:computer-vision-motion
exports:
  - def:computer-vision-motion
  - thm:computer-vision-motion-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use motion as a real computer-vision tool rather than a vocabulary list?

## Objections

One objection says practical vision systems only need code and data. Another says modern learned models make classical models optional. A third says visual inspection is enough when outputs look plausible.

## On The Contrary

A vision result is trustworthy only when image evidence, model assumptions, and task metrics agree.

## Main Answer

> [!def] Computer Vision Motion {#def:computer-vision-motion}
> Brightness constancy says `I(x+u,y+v,t+1)=I(x,y,t)`. Linearization gives `I_x u + I_y v + I_t = 0`; one equation cannot determine two unknown flow components.

> [!thm] Computer Vision Motion Test {#thm:computer-vision-motion-test}
> A solution for motion is complete when it states the output, assumptions, computation, and a task-specific verification check.
> [!proof]
> The output determines what evidence counts. The assumptions determine which equations or algorithms are legal. The computation gives a candidate result. The metric, residual, or diagnostic check decides whether the result answers the intended vision task.

Load-bearing ideas:

- brightness constancy
- optical-flow equation
- aperture problem
- Lucas-Kanade
- Horn-Schunck
- parametric motion
- stabilization
- motion segmentation

Brightness constancy says `I(x+u,y+v,t+1)=I(x,y,t)`. Linearization gives `I_x u + I_y v + I_t = 0`; one equation cannot determine two unknown flow components.

Lucas-Kanade stacks patch equations `A [u,v]^T=b`, where rows are `[I_x,I_y]` and `b=-I_t`. Horn-Schunck adds global smoothness. Pyramids support coarse-to-fine large motion.

Pixels `(I_x,I_y,I_t)=(1,0,-1)` and `(0,1,-2)` give equations `u=1`, `v=2`, so flow is `(1,2)` pixels per frame.

Check temporal spacing, brightness assumption, gradient conditioning, residual, confidence, occlusion, and illumination changes.

A single long edge leaves tangential flow unconstrained: the aperture problem. Flicker or shadows violate brightness constancy.

Figure note: Show two frames, flow arrows, and an edge aperture with missing tangential component.

> [!example] Routine construction {#ex:07-motion-routine}
> **Problem.** Solve tiny Lucas-Kanade.
>
> **Setup.** Two equations are `u=1` and `v=2`.
>
> **Steps.**
>
> 1. Stack gradients.
> 2. Solve shared flow.
> 3. Check independent directions.
>
> **Answer.** Flow is `(1,2)`.
>
> **Check.** The patch has two gradient directions.

> [!example] Diagnostic check {#ex:07-motion-diagnostic}
> **Problem.** Diagnose edge-only flow.
>
> **Setup.** A vertical edge shifts diagonally.
>
> **Steps.**
>
> 1. Write flow constraint.
> 2. Find tangential ambiguity.
> 3. Use corners or regularization.
>
> **Answer.** Aperture problem underconstrains one component.
>
> **Check.** Failure is observability.

## Working Method

1. State the target output and coordinate, label, or state space.
2. Name assumptions that make the selected model legal.
3. Compute with units, thresholds, residuals, and confidence visible.
4. Compare against a task metric and at least one failure case.
5. Report uncertainty, rejected evidence, or boundary conditions.

## Practice

1. **routine.** For `I_x=2`, `I_y=0`, `I_t=-6`, what is constrained? Solution: `u=3`; `v` is unconstrained.
2. **conceptual.** Why use coarse-to-fine flow? Solution: Linearization assumes small displacement; pyramids reduce apparent motion.
3. **derivation.** Derive optical-flow equation. Solution: Taylor expand brightness constancy and drop higher-order terms.
4. **synthesis.** Plan video stabilization. Solution: Track features, estimate affine/homography with RANSAC, smooth camera path, warp frames.
5. **error-diagnosis.** Flow points outward on flickering light. What failed? Solution: Brightness constancy failed.

## Common Failure Mode

The common failure is choosing an algorithm before naming image evidence and output contract. The repair is to write a one-sentence task statement: input data, assumed model, computed output, and acceptance metric.

## Replies

To the first objection: implementation is necessary, but model checks explain when code output means anything. To the second: learned models still use image formation, geometry, data splits, losses, and metrics. To the third: plausible pictures can hide wrong coordinates, labels, identities, scale, or uncertainty.

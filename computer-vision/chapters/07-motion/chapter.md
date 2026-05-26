---
title: Motion
status: tested
sources:
  - computer-vision-repo-derived ch.7
kg_deps:
  def:computer-vision-motion: []
  def:motion-workflow:
    - def:computer-vision-motion
  thm:computer-vision-motion-test:
    - def:computer-vision-motion
    - def:motion-workflow
exports:
  - def:computer-vision-motion
  - def:motion-workflow
  - thm:computer-vision-motion-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How can a learner actually use motion on image data, with computations and checks visible?

## Objections

One objection says a computer-vision chapter should mostly name the standard algorithms because real systems use libraries. Another says deep models make classical derivations optional. A third says a plausible visual output is enough evidence that the method worked.

## On The Contrary

A vision result is trustworthy only when the image evidence, model assumptions, computation, and task metric all point to the same conclusion.

## Main Answer

> [!def] Computer Vision Motion {#def:computer-vision-motion}
> Motion estimation infers image displacement, object motion, or camera motion from temporal image evidence. Optical flow uses brightness constancy and local spatial gradients to constrain pixel velocity.

> [!def] Motion Workflow {#def:motion-workflow}
> Lucas-Kanade optical flow stacks many patch equations into a least-squares problem; pyramids, residuals, and conditioning checks decide whether the estimate is trustworthy.

> [!thm] Computer Vision Motion Test {#thm:computer-vision-motion-test}
> A local flow estimate is observable when the patch has gradient variation in two directions and the least-squares residual is small under the brightness-constancy model.
> [!proof]
> The output determines what evidence counts. The assumptions determine which equations or algorithms are legal. The computation gives a candidate result. The metric, residual, or diagnostic check decides whether the result answers the intended vision task.

Source-backed teaching targets:

- brightness constancy
- optical-flow equation
- Lucas-Kanade least squares
- aperture problem
- Horn-Schunck
- pyramids
- parametric motion
- motion segmentation

### Data Artifact

Lucas-Kanade artifact:

| pixel | `I_x` | `I_y` | `I_t` | equation |
| --- | ---: | ---: | ---: | --- |
| 1 | 1 | 0 | -1 | `u=1` |
| 2 | 0 | 1 | -2 | `v=2` |
| 3 | 1 | 1 | -3 | `u+v=3` |
| 4 | 2 | 1 | -4 | `2u+v=4` |

The least-squares solution is `(u,v)=(1,2)` with zero residual on these ideal equations. If all rows were multiples of `(1,0)`, the vertical component would be unobservable.

### Worked Procedure

Motion workflow:
1. Decide whether the output is dense flow, sparse feature tracks, parametric camera motion, or motion segments.
2. Check frame spacing so linearized brightness constancy is plausible.
3. Build `A` from spatial gradients and `b=-I_t` over a patch.
4. Solve least squares, inspect conditioning and residuals.
5. Use pyramids for large motion and robust estimation for outliers or independent movers.

These steps are deliberately small enough to audit by hand. A library call can replace arithmetic during implementation, but it cannot replace the model statement or the residual check.

### Source-Spine Notes

The chapter is aligned to Szeliski Ch. 9; video and motion lane. Restricted external sources are used as boundary references only; the teachable prose and examples here are clean-room, repo-owned synthesis. The practical requirement is that a learner can execute the core idea without needing the external book open beside them.

> [!example] Lucas Kanade Ls {#ex:07-motion-lucas-kanade-ls}
> **Problem.** Solve a four-row Lucas-Kanade system.
>
> **Setup.** Use the equations in the artifact.
>
> **Steps.**
>
> 1. Stack rows `[I_x,I_y]` into `A`.
> 2. Solve `A [u,v]^T=-I_t`.
> 3. Check residuals.
>
> **Answer.** The solution is `(1,2)` pixels per frame with zero residual.
>
> **Check.** Two gradient directions make both components observable.

> [!example] Aperture Conditioning {#ex:07-motion-aperture-conditioning}
> **Problem.** Diagnose edge-only flow.
>
> **Setup.** Rows are `[2,0]`, `[3,0]`, `[4,0]`.
>
> **Steps.**
>
> 1. Notice all rows point in one gradient direction.
> 2. Compute that only `u` is constrained.
> 3. Use corners, regularization, or broader support.
>
> **Answer.** The vertical component is not observable.
>
> **Check.** This is the aperture problem.

> [!example] Stabilization Model {#ex:07-motion-stabilization-model}
> **Problem.** Choose a video stabilization model.
>
> **Setup.** A handheld camera pans across a planar mural.
>
> **Steps.**
>
> 1. Track features.
> 2. Fit a homography or affine model with RANSAC.
> 3. Smooth model parameters over time and warp frames.
>
> **Answer.** A parametric global motion model is appropriate.
>
> **Check.** Independent moving foreground objects should be outliers.

## Working Method

1. State the desired output and coordinate, label, state, or metric space.
2. Name the assumptions that make the chosen model legal.
3. Compute one representative artifact by hand: a table, residual, mask, cost, or trace.
4. Compare the result with the declared task metric.
5. Report one failure mode and the evidence that would reveal it.

## Practice

1. **routine.** For equations `u+v=5` and `u-v=1`, solve flow. Solution: Adding gives `2u=6`, so `u=3` and `v=2`.
2. **conceptual.** Why do pyramids help optical flow? Solution: They reduce apparent displacement at coarse scales so the linear approximation is more plausible.
3. **derivation.** Derive `I_x u + I_y v + I_t=0` from brightness constancy. Solution: Taylor expand `I(x+u,y+v,t+1)` and drop higher-order terms.
4. **synthesis.** Plan motion segmentation for a static camera street scene. Solution: Estimate background motion, compute residual flow or foreground masks, cluster coherent movers, and validate with temporal consistency.
5. **error-diagnosis.** Flow vectors appear on a blinking sign with no motion. What failed? Solution: Brightness constancy failed because intensity changed independently of displacement.

## Common Failure Mode

The common failure is reporting flow without observability. Repair it with the gradient matrix, residual, condition check, and brightness-constancy diagnostic.

## Replies

To the first objection: libraries are useful after the model and checks are named; otherwise their output is hard to audit. To the second: learned systems still rely on visual data assumptions, losses, metrics, and failure analysis. To the third: plausible pictures can hide wrong coordinates, labels, identities, scale, or uncertainty.

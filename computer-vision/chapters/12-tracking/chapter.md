---
title: Tracking
status: tested
sources:
  - computer-vision-repo-derived ch.12
kg_deps:
  def:computer-vision-tracking: []
  def:tracking-workflow:
    - def:computer-vision-tracking
  thm:computer-vision-tracking-test:
    - def:computer-vision-tracking
    - def:tracking-workflow
exports:
  - def:computer-vision-tracking
  - def:tracking-workflow
  - thm:computer-vision-tracking-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How can a learner actually use tracking on image data, with computations and checks visible?

## Objections

One objection says a computer-vision chapter should mostly name the standard algorithms because real systems use libraries. Another says deep models make classical derivations optional. A third says a plausible visual output is enough evidence that the method worked.

## On The Contrary

A vision result is trustworthy only when the image evidence, model assumptions, computation, and task metric all point to the same conclusion.

## Main Answer

> [!def] Computer Vision Tracking {#def:computer-vision-tracking}
> Tracking estimates object state through time. The state may include position, velocity, size, identity, appearance, and uncertainty.

> [!def] Tracking Workflow {#def:tracking-workflow}
> Tracking-by-detection predicts track states, gates impossible observations, solves an association problem, updates state estimates, and reports identity errors and temporal continuity metrics.

> [!thm] Computer Vision Tracking Test {#thm:computer-vision-tracking-test}
> A tracking assignment is defensible when prediction, association cost, gating, update rule, occlusion policy, and ID-switch accounting are all stated.
> [!proof]
> The output determines what evidence counts. The assumptions determine which equations or algorithms are legal. The computation gives a candidate result. The metric, residual, or diagnostic check decides whether the result answers the intended vision task.

Source-backed teaching targets:

- single-object tracking
- multi-object tracking
- Kalman filtering
- particle filtering
- association matrix
- tracking by detection
- identity switches
- MOTA and IDF1

### Data Artifact

Association artifact:

| cost | D1 `(12,11)` | D2 `(48,12)` | D3 `(80,10)` |
| --- | ---: | ---: | ---: |
| T1 predicted `(10,10)` | 2.2 | 38.1 | gated out |
| T2 predicted `(50,10)` | 38.0 | 2.8 | 30.0 |

The minimum assignment is `T1-D1`, `T2-D2`; `D3` starts or remains an unmatched detection depending on track-init policy.

### Worked Procedure

Tracking workflow:
1. Define the state, such as `(x,y,v_x,v_y)` plus box size and identity.
2. Predict the next state and covariance.
3. Build an association cost matrix using center distance, IoU, appearance, or a learned metric.
4. Gate impossible pairings and solve the assignment.
5. Update with a Kalman filter, particle filter, optical-flow track, or template update, then log misses and ID switches.

These steps are deliberately small enough to audit by hand. A library call can replace arithmetic during implementation, but it cannot replace the model statement or the residual check.

### Source-Spine Notes

The chapter is aligned to Szeliski Ch. 9; tracking/video lane. Restricted external sources are used as boundary references only; the teachable prose and examples here are clean-room, repo-owned synthesis. The practical requirement is that a learner can execute the core idea without needing the external book open beside them.

> [!example] Association Matrix {#ex:12-tracking-association-matrix}
> **Problem.** Assign tracks from a cost matrix.
>
> **Setup.** Use the association artifact.
>
> **Steps.**
>
> 1. Reject gated-out pairings.
> 2. Choose the minimum nonconflicting assignment.
> 3. Handle unmatched detections separately.
>
> **Answer.** `T1-D1` and `T2-D2` are assigned; `D3` is unmatched.
>
> **Check.** Assignment is global, not row-by-row if conflicts exist.

> [!example] Kalman Update {#ex:12-tracking-kalman-update}
> **Problem.** Sketch a scalar Kalman update.
>
> **Setup.** Prediction is `x=10`, variance 4; measurement is `z=12`, measurement variance 1.
>
> **Steps.**
>
> 1. Compute gain `K=4/(4+1)=0.8`.
> 2. Update `x=10+0.8*(12-10)`.
> 3. Update uncertainty downward.
>
> **Answer.** Updated position is `11.6`.
>
> **Check.** The measurement is trusted more because its variance is smaller.

> [!example] Particle Contrast {#ex:12-tracking-particle-contrast}
> **Problem.** Choose particle tracking.
>
> **Setup.** Target motion is nonlinear and the posterior may be multimodal after occlusion.
>
> **Steps.**
>
> 1. Represent belief by weighted samples.
> 2. Propagate particles through the motion model.
> 3. Reweight by image evidence.
>
> **Answer.** Particle filtering is more flexible than a single Gaussian state.
>
> **Check.** It costs more and still needs a good observation model.

## Working Method

1. State the desired output and coordinate, label, state, or metric space.
2. Name the assumptions that make the chosen model legal.
3. Compute one representative artifact by hand: a table, residual, mask, cost, or trace.
4. Compare the result with the declared task metric.
5. Report one failure mode and the evidence that would reveal it.

## Practice

1. **routine.** Predict state `(5,7,2,-1)` one frame forward. Solution: The predicted position is `(7,6)` with velocity unchanged.
2. **conceptual.** Why can a tracker keep a missed detection alive briefly? Solution: The motion model and uncertainty provide a predicted state while waiting for new evidence.
3. **derivation.** GT=100, FP=5, misses=10, ID switches=3. Compute MOTA. Solution: `1-(5+10+3)/100=0.82`.
4. **synthesis.** Plan multi-person tracking in a hallway. Solution: Detect people, predict tracks, associate with IoU and appearance, manage occlusion, count ID switches, and report MOTA/IDF1.
5. **error-diagnosis.** Two similar people cross and IDs swap. What evidence is missing? Solution: The association model lacks enough appearance, motion, or re-identification evidence through occlusion.

## Common Failure Mode

The common failure is treating tracking as framewise detection. Repair it with state prediction, association matrices, uncertainty, and identity metrics.

## Replies

To the first objection: libraries are useful after the model and checks are named; otherwise their output is hard to audit. To the second: learned systems still rely on visual data assumptions, losses, metrics, and failure analysis. To the third: plausible pictures can hide wrong coordinates, labels, identities, scale, or uncertainty.

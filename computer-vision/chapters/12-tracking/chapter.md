---
title: Tracking
status: tested
sources:
  - computer-vision-repo-derived ch.12
kg_deps:
  def:computer-vision-tracking: []
  thm:computer-vision-tracking-test:
    - def:computer-vision-tracking
exports:
  - def:computer-vision-tracking
  - thm:computer-vision-tracking-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use tracking as a real computer-vision tool rather than a vocabulary list?

## Objections

One objection says practical vision systems only need code and data. Another says modern learned models make classical models optional. A third says visual inspection is enough when outputs look plausible.

## On The Contrary

A vision result is trustworthy only when image evidence, model assumptions, and task metrics agree.

## Main Answer

> [!def] Computer Vision Tracking {#def:computer-vision-tracking}
> Tracking estimates object state over time. A constant-velocity state can be `s=(x,y,v_x,v_y)`, predicted as `(x+v_x,y+v_y,v_x,v_y)`. Observations come from detections, features, masks, or templates.

> [!thm] Computer Vision Tracking Test {#thm:computer-vision-tracking-test}
> A solution for tracking is complete when it states the output, assumptions, computation, and a task-specific verification check.
> [!proof]
> The output determines what evidence counts. The assumptions determine which equations or algorithms are legal. The computation gives a candidate result. The metric, residual, or diagnostic check decides whether the result answers the intended vision task.

Load-bearing ideas:

- single-object tracking
- multi-object tracking
- Kalman filtering
- particle filtering
- association
- tracking by detection
- identity switches
- MOTA
- IDF1

Tracking estimates object state over time. A constant-velocity state can be `s=(x,y,v_x,v_y)`, predicted as `(x+v_x,y+v_y,v_x,v_y)`. Observations come from detections, features, masks, or templates.

Tracking-by-detection links detections into tracks using motion prediction plus IoU, center distance, and appearance costs. Assignment chooses a minimum-cost matching, often with gating to reject impossible matches.

Tracks `T1=(10,10)`, `T2=(50,10)` and detections `D1=(12,11)`, `D2=(49,12)` clearly assign as `T1-D1`, `T2-D2`; cross distances are much larger.

Report state variables, motion model, observation source, association cost, track age, occlusion policy, ID switches, MOTA, and IDF1.

Occlusion can create missed detections. Keeping tracks alive too briefly fragments identities; too long creates false continuations. Similar-looking targets crossing can cause ID switches.

Figure note: Show three frames with boxes, association arrows, a missed detection, and an ID switch after crossing.

> [!example] Routine construction {#ex:12-tracking-routine}
> **Problem.** Assign detections to tracks.
>
> **Setup.** Tracks are `(10,10)` and `(50,10)`; detections are `(12,11)` and `(49,12)`.
>
> **Steps.**
>
> 1. Compute center distances.
> 2. Compare cross distances.
> 3. Choose minimum cost.
>
> **Answer.** Assign first-to-first and second-to-second.
>
> **Check.** Association cost is stated.

> [!example] Diagnostic check {#ex:12-tracking-diagnostic}
> **Problem.** Diagnose an ID switch.
>
> **Setup.** Two people overlap for three frames and separate with swapped IDs.
>
> **Steps.**
>
> 1. Inspect misses and costs.
> 2. Check appearance features.
> 3. Use re-ID or stricter gating.
>
> **Answer.** Position evidence was ambiguous during occlusion.
>
> **Check.** Issue is identity association.

## Working Method

1. State the target output and coordinate, label, or state space.
2. Name assumptions that make the selected model legal.
3. Compute with units, thresholds, residuals, and confidence visible.
4. Compare against a task metric and at least one failure case.
5. Report uncertainty, rejected evidence, or boundary conditions.

## Practice

1. **routine.** State `(5,7,2,-1)` advances one frame. Predict position. Solution: Position becomes `(7,6)`.
2. **conceptual.** Why can a tracker survive a missed detection? Solution: The motion model predicts likely state for limited time.
3. **derivation.** GT=100, FP=5, misses=10, ID switches=3. Compute MOTA sketch. Solution: `1-(5+10+3)/100=0.82`.
4. **synthesis.** Plan vehicle tracking at an intersection. Solution: Detect vehicles, predict Kalman states, associate by IoU/appearance, handle occlusion, report MOTA/IDF1.
5. **error-diagnosis.** Tracker follows a shadow. What cue failed? Solution: Appearance or motion treated shadow as target; add detector confirmation or robust features.

## Common Failure Mode

The common failure is choosing an algorithm before naming image evidence and output contract. The repair is to write a one-sentence task statement: input data, assumed model, computed output, and acceptance metric.

## Replies

To the first objection: implementation is necessary, but model checks explain when code output means anything. To the second: learned models still use image formation, geometry, data splits, losses, and metrics. To the third: plausible pictures can hide wrong coordinates, labels, identities, scale, or uncertainty.

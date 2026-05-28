---
title: Tracking
status: tested
sources:
  - computer-vision-repo-derived ch.12
kg_deps:
  def:computer-vision-tracking:
    []
  def:tracking-workflow:
    - def:computer-vision-tracking
  def:tracking-artifact:
    - def:computer-vision-tracking
    - def:tracking-workflow
  thm:computer-vision-tracking-test:
    - def:computer-vision-tracking
    - def:tracking-workflow
    - def:tracking-artifact
  thm:tracking-pipeline-test:
    - def:computer-vision-tracking
    - def:tracking-workflow
    - def:tracking-artifact
exports:
  - def:computer-vision-tracking
  - def:tracking-workflow
  - def:tracking-artifact
  - thm:computer-vision-tracking-test
  - thm:tracking-pipeline-test
---

<!-- markdownlint-disable MD028 MD029 -->
## Question

How can a learner actually use tracking on visual data, with the pipeline, artifacts, computations, and failure checks visible?

## Objections

One objection says a computer-vision chapter can stop at naming standard operators because production systems use libraries. Another says learned models make classical visual evidence optional. A third says a plausible image output is enough proof that the method worked.

## On The Contrary

A vision result teaches and transfers only when the image evidence, model assumptions, intermediate artifact, computation, metric, and failure check are visible together.

## Main Answer

> [!def] Tracking {#def:computer-vision-tracking}
> Tracking maintains object state or identity through time by linking detections, motion predictions, visual evidence, and association decisions.

> [!def] Tracking Workflow {#def:tracking-workflow}
> A tracking workflow predicts states, gates detections, solves assignment, updates state estimates, manages births/deaths, and scores identity continuity.

> [!def] Tracking Data Artifact {#def:tracking-artifact}
> A data artifact is a small, inspectable table, grid, residual map, mask, cost trace, correspondence list, or routing matrix that makes the visual claim auditable before a library call hides the evidence.

> [!thm] Tracking Test {#thm:computer-vision-tracking-test}
> A tracking result is usable when a multi-frame association table, gating logic, Kalman or particle update, identity-switch account, and MOTA/IDF1-style metric are visible.
> [!proof]
> The requested output fixes the evidence space. The assumptions make only certain operations legal. The artifact exposes the intermediate state. The computation proposes an answer. The metric and failure check decide whether the answer is trustworthy for the task.

> [!thm] Tracking Pipeline Sufficiency {#thm:tracking-pipeline-test}
> A chapter-level pipeline is sufficient for practice when it states the input evidence, the intermediate artifact, the numerical or logical operation, the output contract, and at least one failure diagnostic.
> [!proof]
> Without the input evidence the learner cannot know what is measured. Without the artifact the method is only a name. Without the operation the result cannot be repeated. Without the output contract and diagnostic the result cannot be evaluated.

Source-backed teaching targets:

- single and multi-object tracking
- Kalman update
- particle contrast
- assignment and gating
- tracking-by-detection
- MOTA and IDF1

### Data Artifact

Multi-frame tracking artifact:

| frame | track prediction | detections | gated costs | assignment | action |
| --- | --- | --- | --- | --- | --- |
| 1 | T1 at `(10,5)` | D1 `(11,5)` | 1 | T1-D1 | update |
| 2 | T1 at `(13,5)` | D2 `(14,6)`, D3 `(40,8)` | 1.4, gate fail | T1-D2 | start T2 from D3 |
| 3 | T1 at `(16,6)`, T2 `(42,8)` | D4 `(43,9)` | T1 fail, T2 1.4 | T2-D4 | T1 missed |

Scalar Kalman artifact:

| quantity | value |
| --- | --- |
| prediction | `x=10`, variance `P=4` |
| measurement | `z=12`, variance `R=1` |
| gain | `K=4/(4+1)=0.8` |
| update | `x=10+0.8*(2)=11.6` |

### Full Worked Pipeline

Tracking pipeline:

1. Choose tracking mode: template, optical-flow tracks, tracking-by-detection, or multi-object identity tracking.
2. Define state: position, velocity, box size, appearance embedding, or particle set.
3. Predict each track into the next frame.
4. Gate detections by distance, IoU, appearance, or uncertainty so impossible matches are removed.
5. Solve assignment from the cost matrix, then mark unmatched detections as births and unmatched tracks as missed or dead after age limits.
6. Update state by Kalman, particle, template, or learned appearance rule.
7. Score identity continuity with ID switches, IDF1, MOTA components, and visual timeline inspection.

Association matrix:

| cost | D1 | D2 | D3 |
| --- | --- | --- | --- |
| T1 | 2 | 8 | gate fail |
| T2 | 9 | 1 | 4 |

Assignment chooses T1-D1 and T2-D2; D3 is unmatched if no track accepts it.

### Source-Spine Notes

This chapter is aligned to Szeliski Ch. 9; tracking/video lane; probability handoff for filtering theory. The restricted external PDFs, code archives, and data archives are used only as boundary and workflow checks. The prose, examples, exercises, and artifacts here are clean-room, repo-owned teaching material tied to `computer-vision-repo-derived`.

### Worked Examples

> [!example] Solve a small assignment. {#ex:12-tracking-association-matrix}
> **Problem.** Solve a small assignment.
>
> **Setup.** Use costs T1-D1 2, T1-D2 8, T2-D1 9, T2-D2 1.
>
> **Steps.**
>
> 1. Compare feasible pairings.
> 2. Choose the minimum total one-to-one assignment.
> 3. Leave gated detections unmatched.
> 4. Record the resulting artifact and compare it with the stated metric or residual for this visual task.
>
> **Answer.** Assign T1-D1 and T2-D2.
>
> **Check.** Assignment is a global decision, not independent nearest choices.

> [!example] Compute a scalar Kalman update. {#ex:12-tracking-kalman-update}
> **Problem.** Compute a scalar Kalman update.
>
> **Setup.** Prediction is 10 with variance 4; measurement is 12 with variance 1.
>
> **Steps.**
>
> 1. Compute gain `4/(4+1)=0.8`.
> 2. Compute innovation `2`.
> 3. Update state to `11.6`.
> 4. Record the resulting artifact and compare it with the stated metric or residual for this visual task.
>
> **Answer.** The updated estimate is 11.6.
>
> **Check.** The measurement is trusted more because its variance is smaller.

> [!example] Handle an unmatched detection. {#ex:12-tracking-track-management}
> **Problem.** Handle an unmatched detection.
>
> **Setup.** Frame 2 has D3 at `(40,8)` outside T1 gate.
>
> **Steps.**
>
> 1. Do not force it onto T1.
> 2. Start a tentative new track.
> 3. Confirm only after enough frames.
> 4. Record the resulting artifact and compare it with the stated metric or residual for this visual task.
>
> **Answer.** D3 starts T2 tentatively.
>
> **Check.** Birth/death rules prevent identity pollution.

> [!example] Explain when a particle filter helps. {#ex:12-tracking-particle-contrast}
> **Problem.** Explain when a particle filter helps.
>
> **Setup.** A target can follow two possible paths after occlusion.
>
> **Steps.**
>
> 1. Represent multiple hypotheses as particles.
> 2. Weight particles by observation likelihood.
> 3. Resample or prune after new evidence.
> 4. Record the resulting artifact and compare it with the stated metric or residual for this visual task.
>
> **Answer.** Particles can retain multimodal uncertainty.
>
> **Check.** A single Gaussian Kalman state can be too narrow.

## Working Method

1. State the desired output and its coordinate, label, state, mask, box, depth, or metric space.
2. Name the assumptions that make the chosen visual model legal.
3. Compute or inspect one concrete artifact by hand.
4. Compare the artifact with the declared task metric.
5. Report one failure mode and the evidence that would reveal it.

## Practice

1. **routine.** With prediction 5, measurement 9, and gain 0.25, update the scalar state. Solution: `5 + 0.25*(9-5) = 6`.
2. **routine.** If there are 2 misses, 1 false positive, and 10 ground-truth objects, what is the MOTA penalty term? Solution: `(2+1)/10=0.30`, before identity-switch penalties.
3. **conceptual.** Why should gating happen before assignment? Solution: Gating removes physically implausible matches and prevents assignment from choosing low-cost but impossible links.
4. **derivation.** Explain tracking-by-detection in one loop. Solution: Detect objects in each frame, predict existing tracks, associate detections to tracks, update states, and manage births/deaths.
5. **synthesis.** Plan multi-object tracking for pedestrians in store video. Solution: Detect people, embed appearance, predict tracks, gate by motion and box overlap, solve assignment, handle occlusion, and report IDF1 plus ID switches.
6. **error-diagnosis.** Two people cross and identities swap. What evidence should be inspected? Solution: Inspect association costs, appearance features, motion uncertainty, occlusion handling, and identity-switch accounting.

## Common Failure Mode

Drawing trails without showing association decisions. Repair with frame tables, gates, assignments, updates, and identity metrics.

## Replies

To the first objection: libraries are useful after the model, artifact, and checks are named; otherwise their output is hard to audit. To the second: learned systems still rely on visual data assumptions, losses, metrics, and failure analysis. To the third: plausible pictures can hide wrong coordinates, labels, identities, scale, uncertainty, or invalid data splits.

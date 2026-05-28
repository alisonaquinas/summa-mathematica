---
title: Detection
status: tested
sources:
  - computer-vision-repo-derived ch.11
kg_deps:
  def:computer-vision-detection:
    []
  def:detection-workflow:
    - def:computer-vision-detection
  def:detection-artifact:
    - def:computer-vision-detection
    - def:detection-workflow
  thm:computer-vision-detection-test:
    - def:computer-vision-detection
    - def:detection-workflow
    - def:detection-artifact
  thm:detection-pipeline-test:
    - def:computer-vision-detection
    - def:detection-workflow
    - def:detection-artifact
exports:
  - def:computer-vision-detection
  - def:detection-workflow
  - def:detection-artifact
  - thm:computer-vision-detection-test
  - thm:detection-pipeline-test
---

<!-- markdownlint-disable MD028 MD029 -->
## Question

How can a learner actually use detection on visual data, with the pipeline, artifacts, computations, and failure checks visible?

## Objections

One objection says a computer-vision chapter can stop at naming standard operators because production systems use libraries. Another says learned models make classical visual evidence optional. A third says a plausible image output is enough proof that the method worked.

## On The Contrary

A vision result teaches and transfers only when the image evidence, model assumptions, intermediate artifact, computation, metric, and failure check are visible together.

## Main Answer

> [!def] Detection {#def:computer-vision-detection}
> Detection localizes object instances with boxes or regions and attaches class confidence, separating object presence from image-level recognition.

> [!def] Detection Workflow {#def:detection-workflow}
> A detection workflow generates candidate boxes or dense predictions, scores classes and objectness, suppresses duplicates, and evaluates AP/mAP across IoU thresholds and classes.

> [!def] Detection Data Artifact {#def:detection-artifact}
> A data artifact is a small, inspectable table, grid, residual map, mask, cost trace, correspondence list, or routing matrix that makes the visual claim auditable before a library call hides the evidence.

> [!thm] Detection Test {#thm:computer-vision-detection-test}
> A detector is credible when IoU, NMS, ranked precision/recall, interpolation or averaging convention, and class-wise failures are visible.
> [!proof]
> The requested output fixes the evidence space. The assumptions make only certain operations legal. The artifact exposes the intermediate state. The computation proposes an answer. The metric and failure check decide whether the answer is trustworthy for the task.

> [!thm] Detection Pipeline Sufficiency {#thm:detection-pipeline-test}
> A chapter-level pipeline is sufficient for practice when it states the input evidence, the intermediate artifact, the numerical or logical operation, the output contract, and at least one failure diagnostic.
> [!proof]
> Without the input evidence the learner cannot know what is measured. Without the artifact the method is only a name. Without the operation the result cannot be repeated. Without the output contract and diagnostic the result cannot be evaluated.

Source-backed teaching targets:

- bounding boxes
- anchors and proposals
- one-stage/two-stage detectors
- NMS
- AP interpolation
- mAP and IoU thresholds

### Data Artifact

Detection artifact:

Ground truth boxes: `G1`, `G2`, `G3`

| prediction | score | IoU with best GT | TP/FP at 0.5 | cumulative precision | cumulative recall |
| --- | --- | --- | --- | --- | --- |
| P1 | 0.95 | 0.80 with G1 | TP | 1/1 | 1/3 |
| P2 | 0.88 | 0.60 with G2 | TP | 2/2 | 2/3 |
| P3 | 0.70 | 0.40 with G3 | FP | 2/3 | 2/3 |
| P4 | 0.55 | 0.75 with G3 | TP | 3/4 | 3/3 |

NMS artifact:

| box pair | IoU | lower-score action at NMS 0.5 |
| --- | --- | --- |
| A,B same object | 0.72 | suppress |
| C,D adjacent people | 0.48 | keep both |

### Full Worked Pipeline

Detection pipeline:

1. Decide whether the task needs localization, classification, counting, or downstream tracking.
2. Choose candidate mechanism: sliding windows, anchors, region proposals, or anchor-free dense points.
3. Score class and objectness for each candidate.
4. Decode boxes and filter by confidence.
5. Apply NMS or a duplicate-control variant, checking crowded-scene failures.
6. Sort predictions by confidence and compute precision/recall as each prediction is accepted or rejected.
7. Compute AP by the declared convention, then mAP across classes and possibly across IoU thresholds such as 0.50 to 0.95.

Architecture boundary:

| family | candidate style | strength | risk |
| --- | --- | --- | --- |
| two-stage | proposals then classifier | accurate localization | slower |
| one-stage anchor | dense anchors | fast | anchor tuning |
| anchor-free | points/centers | simpler candidates | small-object ambiguity |

### Source-Spine Notes

This chapter is aligned to Szeliski Ch. 6; recognition/detection lane; ML handoff for detector training internals. The restricted external PDFs, code archives, and data archives are used only as boundary and workflow checks. The prose, examples, exercises, and artifacts here are clean-room, repo-owned teaching material tied to `computer-vision-repo-derived`.

### Worked Examples

> [!example] Compute whether one detection is a true positive. {#ex:11-detection-box-iou}
> **Problem.** Compute whether one detection is a true positive.
>
> **Setup.** Prediction P3 has best IoU 0.40 at threshold 0.5.
>
> **Steps.**
>
> 1. Compare IoU with threshold.
> 2. Check whether that ground truth is unused.
> 3. Mark TP or FP.
> 4. Record the resulting artifact and compare it with the stated metric or residual for this visual task.
>
> **Answer.** P3 is a false positive at IoU 0.5.
>
> **Check.** Class confidence cannot rescue a bad box.

> [!example] Read the ranked AP table. {#ex:11-detection-ap-table}
> **Problem.** Read the ranked AP table.
>
> **Setup.** P1, P2, P3, P4 give cumulative precisions 1.00, 1.00, 0.67, 0.75.
>
> **Steps.**
>
> 1. Sort by score.
> 2. Mark TP/FP.
> 3. Track precision and recall after each prediction.
> 4. Record the resulting artifact and compare it with the stated metric or residual for this visual task.
>
> **Answer.** Recall reaches 1.0 only after P4; AP depends on interpolation convention.
>
> **Check.** AP is a curve summary, not a single threshold accuracy.

> [!example] Apply NMS to overlapping boxes. {#ex:11-detection-nms-crowd}
> **Problem.** Apply NMS to overlapping boxes.
>
> **Setup.** Two same-object boxes have IoU 0.72 and NMS threshold 0.5.
>
> **Steps.**
>
> 1. Keep the higher-score box.
> 2. Suppress the lower-score duplicate.
> 3. Do not suppress adjacent people if their IoU is below threshold and both are real.
> 4. Record the resulting artifact and compare it with the stated metric or residual for this visual task.
>
> **Answer.** The duplicate pair collapses to one box.
>
> **Check.** NMS can hurt crowded scenes.

> [!example] Explain class averaging. {#ex:11-detection-map-average}
> **Problem.** Explain class averaging.
>
> **Setup.** Class car AP is 0.80 and class cone AP is 0.40.
>
> **Steps.**
>
> 1. Compute mean over classes.
> 2. Inspect the low class separately.
> 3. Avoid hiding rare-class failure behind aggregate mAP.
> 4. Record the resulting artifact and compare it with the stated metric or residual for this visual task.
>
> **Answer.** mAP is 0.60, with cone as the weak class.
>
> **Check.** Aggregate metrics need class breakdown.

## Working Method

1. State the desired output and its coordinate, label, state, mask, box, depth, or metric space.
2. Name the assumptions that make the chosen visual model legal.
3. Compute or inspect one concrete artifact by hand.
4. Compare the artifact with the declared task metric.
5. Report one failure mode and the evidence that would reveal it.

## Practice

1. **routine.** At IoU threshold 0.5, classify a prediction with IoU 0.62. Solution: It is geometrically eligible as a true positive if class matches and the ground truth is unused.
2. **routine.** Compute precision after 3 true positives and 2 false positives. Solution: `3/5=0.60`.
3. **conceptual.** Why can NMS fail in a crowded scene? Solution: Different nearby objects can have overlapping boxes, so suppression may remove real detections.
4. **derivation.** Explain why AP uses ranked predictions. Solution: Confidence determines operating points; sweeping the ranked list forms a precision/recall curve.
5. **synthesis.** Design a detector evaluation for warehouse bins. Solution: Report AP per class, mAP, IoU-threshold sensitivity, NMS errors in crowded shelves, and rare-object recall.
6. **error-diagnosis.** mAP is high but small cones are missed. What should be audited? Solution: Audit anchor or feature stride, object size distribution, class imbalance, confidence thresholds, and per-size AP.

## Common Failure Mode

Reporting mAP without showing IoU thresholds, duplicate handling, and weak classes. Repair with ranked tables, NMS traces, and class/size breakdowns.

## Replies

To the first objection: libraries are useful after the model, artifact, and checks are named; otherwise their output is hard to audit. To the second: learned systems still rely on visual data assumptions, losses, metrics, and failure analysis. To the third: plausible pictures can hide wrong coordinates, labels, identities, scale, uncertainty, or invalid data splits.

---
title: Detection
status: tested
sources:
  - computer-vision-repo-derived ch.11
kg_deps:
  def:computer-vision-detection: []
  def:detection-workflow:
    - def:computer-vision-detection
  thm:computer-vision-detection-test:
    - def:computer-vision-detection
    - def:detection-workflow
exports:
  - def:computer-vision-detection
  - def:detection-workflow
  - thm:computer-vision-detection-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How can a learner actually use detection on image data, with computations and checks visible?

## Objections

One objection says a computer-vision chapter should mostly name the standard algorithms because real systems use libraries. Another says deep models make classical derivations optional. A third says a plausible visual output is enough evidence that the method worked.

## On The Contrary

A vision result is trustworthy only when the image evidence, model assumptions, computation, and task metric all point to the same conclusion.

## Main Answer

> [!def] Computer Vision Detection {#def:computer-vision-detection}
> Detection predicts object categories together with locations, usually boxes or masks. Box conventions, confidence scores, IoU matching, NMS, AP, and error analysis are part of the output contract.

> [!def] Detection Workflow {#def:detection-workflow}
> A detection evaluation sorts scored predictions, matches each prediction to at most one unused ground-truth object above an IoU threshold, and accumulates precision-recall to compute AP and mAP.

> [!thm] Computer Vision Detection Test {#thm:computer-vision-detection-test}
> A detector comparison is meaningful only when the IoU threshold, class labels, matching rule, confidence ranking, and AP/mAP calculation are declared.
> [!proof]
> The output determines what evidence counts. The assumptions determine which equations or algorithms are legal. The computation gives a candidate result. The metric, residual, or diagnostic check decides whether the result answers the intended vision task.

Source-backed teaching targets:

- bounding boxes
- IoU
- objectness
- anchors and proposals
- one-stage and two-stage detectors
- NMS
- AP
- mAP

### Data Artifact

AP artifact for one class with 3 ground-truth objects:

| rank | score | IoU with unused GT | match | cumulative precision | cumulative recall |
| ---: | ---: | ---: | --- | ---: | ---: |
| 1 | 0.95 | 0.82 | TP | 1/1=1.00 | 1/3=0.333 |
| 2 | 0.88 | 0.40 | FP | 1/2=0.50 | 1/3=0.333 |
| 3 | 0.70 | 0.76 | TP | 2/3=0.667 | 2/3=0.667 |
| 4 | 0.60 | 0.65 | TP | 3/4=0.75 | 1.000 |

The table makes AP a ranked area-under-curve calculation rather than a buzzword. mAP averages AP across classes and sometimes across IoU thresholds.

### Worked Procedure

Detection workflow:
1. State box convention and class set.
2. Generate candidate boxes by anchors, proposals, dense heads, or another detector family.
3. Apply class-specific NMS or soft-NMS.
4. Sort predictions by confidence and match to ground truth by IoU threshold.
5. Report AP/mAP and a failure gallery for duplicates, localization, missed small objects, and class confusion.

These steps are deliberately small enough to audit by hand. A library call can replace arithmetic during implementation, but it cannot replace the model statement or the residual check.

### Source-Spine Notes

The chapter is aligned to Szeliski Ch. 6; detection lane. Restricted external sources are used as boundary references only; the teachable prose and examples here are clean-room, repo-owned synthesis. The practical requirement is that a learner can execute the core idea without needing the external book open beside them.

> [!example] Box Iou {#ex:11-detection-box-iou}
> **Problem.** Compute box IoU.
>
> **Setup.** A is `(0,0,4,4)` and B is `(2,1,6,5)`.
>
> **Steps.**
>
> 1. Compute intersection size `2*3`.
> 2. Compute union `16+16-6`.
> 3. Divide intersection by union.
>
> **Answer.** IoU is `6/26=0.231`.
>
> **Check.** Box convention controls the arithmetic.

> [!example] Ap Table {#ex:11-detection-ap-table}
> **Problem.** Build precision-recall from ranked detections.
>
> **Setup.** Use the AP artifact with three ground-truth objects.
>
> **Steps.**
>
> 1. Mark TP/FP by IoU and unused-GT rule.
> 2. Accumulate precision and recall by rank.
> 3. Integrate or interpolate according to the declared AP convention.
>
> **Answer.** The precision-recall points are shown in the table.
>
> **Check.** Duplicate predictions for one object become false positives.

> [!example] Nms Crowd {#ex:11-detection-nms-crowd}
> **Problem.** Diagnose NMS failure in a crowd.
>
> **Setup.** Two nearby people have boxes with IoU 0.62 and threshold 0.5.
>
> **Steps.**
>
> 1. Sort by score.
> 2. Apply same-class suppression.
> 3. Notice the lower-score true person is removed.
>
> **Answer.** Standard NMS can erase crowded objects.
>
> **Check.** Soft-NMS or instance-aware detectors may help.

## Working Method

1. State the desired output and coordinate, label, state, or metric space.
2. Name the assumptions that make the chosen model legal.
3. Compute one representative artifact by hand: a table, residual, mask, cost, or trace.
4. Compare the result with the declared task metric.
5. Report one failure mode and the evidence that would reveal it.

## Practice

1. **routine.** With 5 ground truths, ranked matches TP, FP, TP. Compute precision and recall after rank 3. Solution: Precision is `2/3`; recall is `2/5`.
2. **conceptual.** Why can high classification accuracy coexist with poor detection AP? Solution: Detection also requires localization, confidence ranking, duplicates control, and missed-object handling.
3. **derivation.** Explain why a duplicate box after the first true match is an FP. Solution: Each ground-truth object can be claimed once; later predictions on the same object do not find a new object.
4. **synthesis.** Plan pedestrian detector evaluation. Solution: Use held-out scenes, IoU matching, AP/mAP, small/occluded subsets, NMS diagnostics, and failure galleries.
5. **error-diagnosis.** mAP is low for small objects but high overall. What next? Solution: Report size-stratified AP and inspect resolution, anchors, feature pyramid, or training labels.

## Common Failure Mode

The common failure is reporting only IoU or only accuracy. Repair it with ranked detections, AP/mAP, NMS, and class-specific failure analysis.

## Replies

To the first objection: libraries are useful after the model and checks are named; otherwise their output is hard to audit. To the second: learned systems still rely on visual data assumptions, losses, metrics, and failure analysis. To the third: plausible pictures can hide wrong coordinates, labels, identities, scale, or uncertainty.

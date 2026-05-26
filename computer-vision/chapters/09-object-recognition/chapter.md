---
title: Object Recognition
status: tested
sources:
  - computer-vision-repo-derived ch.9
kg_deps:
  def:computer-vision-object-recognition: []
  def:object-recognition-workflow:
    - def:computer-vision-object-recognition
  thm:computer-vision-object-recognition-test:
    - def:computer-vision-object-recognition
    - def:object-recognition-workflow
exports:
  - def:computer-vision-object-recognition
  - def:object-recognition-workflow
  - thm:computer-vision-object-recognition-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How can a learner actually use object recognition on image data, with computations and checks visible?

## Objections

One objection says a computer-vision chapter should mostly name the standard algorithms because real systems use libraries. Another says deep models make classical derivations optional. A third says a plausible visual output is enough evidence that the method worked.

## On The Contrary

A vision result is trustworthy only when the image evidence, model assumptions, computation, and task metric all point to the same conclusion.

## Main Answer

> [!def] Computer Vision Object Recognition {#def:computer-vision-object-recognition}
> Object recognition maps image evidence to image-level classes, object identities, or retrieved exemplars. A recognition lesson must show representation, classifier or nearest-neighbor rule, split, and error table.

> [!def] Object Recognition Workflow {#def:object-recognition-workflow}
> A bag-of-features baseline extracts local descriptors, quantizes them to visual words, normalizes a histogram, and classifies or retrieves by a declared distance or trained model.

> [!thm] Computer Vision Object Recognition Test {#thm:computer-vision-object-recognition-test}
> A recognition claim is valid only when representation and split hygiene are visible and the confusion matrix agrees with the task goal.
> [!proof]
> The output determines what evidence counts. The assumptions determine which equations or algorithms are legal. The computation gives a candidate result. The metric, residual, or diagnostic check decides whether the result answers the intended vision task.

Source-backed teaching targets:

- classification
- instance recognition
- bag of features
- nearest neighbor
- visual-word histograms
- confusion matrix
- precision and recall
- leakage and domain shift

### Data Artifact

Recognition artifact:

| image | word1 | word2 | word3 | normalized histogram | nearest class |
| --- | ---: | ---: | ---: | --- | --- |
| query | 2 | 6 | 2 | `(0.20,0.60,0.20)` | sign |
| sign prototype | 1 | 7 | 2 | `(0.10,0.70,0.20)` | sign |
| tree prototype | 6 | 1 | 3 | `(0.60,0.10,0.30)` | tree |

The query is closer to the sign prototype in histogram space. This is a baseline, not a replacement for proper validation.

### Worked Procedure

Recognition workflow:
1. Choose image-level classification, instance retrieval, or category recognition.
2. Extract a representation: local-feature histogram, global descriptor, or learned embedding.
3. Train or choose a baseline classifier, keeping train/validation/test separated by source scene or camera when needed.
4. Compute confusion matrix, precision, recall, and failure galleries.
5. Check for context shortcuts, duplicates, and domain shift.

These steps are deliberately small enough to audit by hand. A library call can replace arithmetic during implementation, but it cannot replace the model statement or the residual check.

### Source-Spine Notes

The chapter is aligned to Szeliski Ch. 6; recognition lane. Restricted external sources are used as boundary references only; the teachable prose and examples here are clean-room, repo-owned synthesis. The practical requirement is that a learner can execute the core idea without needing the external book open beside them.

> [!example] Bof Nearest {#ex:09-object-recognition-bof-nearest}
> **Problem.** Classify by a bag-of-features histogram.
>
> **Setup.** Use the query and prototypes in the artifact.
>
> **Steps.**
>
> 1. Normalize counts.
> 2. Compute distance to each prototype.
> 3. Pick the smaller distance and inspect confidence.
>
> **Answer.** The query is classified as sign.
>
> **Check.** A histogram ignores spatial arrangement unless geometry is added.

> [!example] Confusion Matrix {#ex:09-object-recognition-confusion-matrix}
> **Problem.** Read a confusion matrix.
>
> **Setup.** Rows are true classes: cat row predicts cat 40, dog 10; dog row predicts cat 15, dog 35.
>
> **Steps.**
>
> 1. Find cat true positives.
> 2. Compute cat recall.
> 3. Compute cat precision.
>
> **Answer.** Cat recall is `40/50=0.80`; cat precision is `40/55=0.727`.
>
> **Check.** Precision denominator is predicted cat, not true cat.

> [!example] Leakage Diagnosis {#ex:09-object-recognition-leakage-diagnosis}
> **Problem.** Diagnose inflated validation accuracy.
>
> **Setup.** Train and validation include adjacent frames from the same videos.
>
> **Steps.**
>
> 1. Check data grouping.
> 2. Split by video or camera.
> 3. Retest on a new domain.
>
> **Answer.** The split leaks near-duplicate appearance.
>
> **Check.** High validation accuracy may not survive deployment.

## Working Method

1. State the desired output and coordinate, label, state, or metric space.
2. Name the assumptions that make the chosen model legal.
3. Compute one representative artifact by hand: a table, residual, mask, cost, or trace.
4. Compare the result with the declared task metric.
5. Report one failure mode and the evidence that would reveal it.

## Practice

1. **routine.** For TP=24, FP=6, FN=12, compute precision and recall. Solution: Precision is `24/30=0.80`; recall is `24/36=0.667`.
2. **conceptual.** Why is instance recognition often paired with geometric verification? Solution: A specific object should have feature matches consistent with one pose or scene geometry.
3. **derivation.** Normalize histogram counts `(3,3,4)`. Solution: The total is 10, so the histogram is `(0.3,0.3,0.4)`.
4. **synthesis.** Design a landmark recognition baseline. Solution: Use local features plus geometry for instance matches, a global descriptor nearest-neighbor baseline, and camera-separated tests.
5. **error-diagnosis.** A beach classifier fires on blue sky. What failure is this? Solution: It learned a context shortcut rather than the target concept.

## Common Failure Mode

The common failure is teaching evaluation hygiene without representation mechanics. Repair it with a histogram, classifier decision, and confusion matrix.

## Replies

To the first objection: libraries are useful after the model and checks are named; otherwise their output is hard to audit. To the second: learned systems still rely on visual data assumptions, losses, metrics, and failure analysis. To the third: plausible pictures can hide wrong coordinates, labels, identities, scale, or uncertainty.

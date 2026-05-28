---
title: Feature Descriptors
status: tested
sources:
  - computer-vision-repo-derived ch.4
kg_deps:
  def:computer-vision-feature-descriptors:
    []
  def:feature-descriptors-workflow:
    - def:computer-vision-feature-descriptors
  def:feature-descriptors-artifact:
    - def:computer-vision-feature-descriptors
    - def:feature-descriptors-workflow
  thm:computer-vision-feature-descriptors-test:
    - def:computer-vision-feature-descriptors
    - def:feature-descriptors-workflow
    - def:feature-descriptors-artifact
  thm:feature-descriptors-pipeline-test:
    - def:computer-vision-feature-descriptors
    - def:feature-descriptors-workflow
    - def:feature-descriptors-artifact
exports:
  - def:computer-vision-feature-descriptors
  - def:feature-descriptors-workflow
  - def:feature-descriptors-artifact
  - thm:computer-vision-feature-descriptors-test
  - thm:feature-descriptors-pipeline-test
---

<!-- markdownlint-disable MD028 MD029 -->
## Question

How can a learner actually use feature descriptors on visual data, with the pipeline, artifacts, computations, and failure checks visible?

## Objections

One objection says a computer-vision chapter can stop at naming standard operators because production systems use libraries. Another says learned models make classical visual evidence optional. A third says a plausible image output is enough proof that the method worked.

## On The Contrary

A vision result teaches and transfers only when the image evidence, model assumptions, intermediate artifact, computation, metric, and failure check are visible together.

## Main Answer

> [!def] Feature Descriptors {#def:computer-vision-feature-descriptors}
> Feature descriptors encode local image neighborhoods so points can be matched across viewpoint, illumination, scale, or rotation changes.

> [!def] Feature Descriptors Workflow {#def:feature-descriptors-workflow}
> A descriptor workflow separates detection, orientation/scale assignment, descriptor construction, nearest-neighbor search, ratio filtering, and geometric verification.

> [!def] Feature Descriptors Data Artifact {#def:feature-descriptors-artifact}
> A data artifact is a small, inspectable table, grid, residual map, mask, cost trace, correspondence list, or routing matrix that makes the visual claim auditable before a library call hides the evidence.

> [!thm] Feature Descriptors Test {#thm:computer-vision-feature-descriptors-test}
> A match set is usable when descriptor distances and a RANSAC residual table both support the proposed geometry.
> [!proof]
> The requested output fixes the evidence space. The assumptions make only certain operations legal. The artifact exposes the intermediate state. The computation proposes an answer. The metric and failure check decide whether the answer is trustworthy for the task.

> [!thm] Feature Descriptors Pipeline Sufficiency {#thm:feature-descriptors-pipeline-test}
> A chapter-level pipeline is sufficient for practice when it states the input evidence, the intermediate artifact, the numerical or logical operation, the output contract, and at least one failure diagnostic.
> [!proof]
> Without the input evidence the learner cannot know what is measured. Without the artifact the method is only a name. Without the operation the result cannot be repeated. Without the output contract and diagnostic the result cannot be evaluated.

Source-backed teaching targets:

- detector versus descriptor
- orientation histograms
- binary comparisons
- ratio test
- RANSAC loop
- residual verification

### Data Artifact

Descriptor and correspondence artifact:

| feature | orientation bins `(0,45,90,135)` | normalized descriptor | best/second distance | ratio |
| --- | --- | --- | --- | --- |
| A | `(8,2,1,1)` | `(0.96,0.24,0.12,0.12)` | `0.18/0.42` | `0.43` |
| B | `(3,3,3,3)` | `(0.50,0.50,0.50,0.50)` | `0.31/0.34` | `0.91` |

RANSAC residual artifact:

| match | proposed residual | inlier at threshold 2.0? |
| --- | --- | --- |
| 1 | 0.6 | yes |
| 2 | 1.1 | yes |
| 3 | 3.8 | no |
| 4 | 0.9 | yes |
| 5 | 8.0 | no |

### Full Worked Pipeline

Feature matching pipeline:

1. Detect candidate points with a repeatable detector at a declared scale.
2. Assign orientation or use a binary test pattern so the descriptor has a defined invariance target.
3. Build the descriptor from local gradients or intensity comparisons and normalize if the descriptor requires it.
4. Match by nearest-neighbor distance and reject ambiguous matches with a ratio test.
5. Sample minimal correspondence sets in RANSAC, fit a homography or epipolar model, and count inliers.
6. Refit the model using all inliers and recompute residuals.
7. Report both descriptor evidence and geometric evidence; descriptor similarity alone is not enough in repeated texture.

Consensus trace:

| trial | sample matches | model | inliers | decision |
| --- | --- | --- | --- | --- |
| 1 | `1,2,3,4` | homography H1 | 12 | keep candidate |
| 2 | `2,5,7,9` | homography H2 | 3 | reject |
| 3 | `1,4,6,8` | homography H3 | 28 | refit from inliers |

### Source-Spine Notes

This chapter is aligned to Szeliski Ch. 7-8; Solem PCV feature and homography companion as boundary workflow. The restricted external PDFs, code archives, and data archives are used only as boundary and workflow checks. The prose, examples, exercises, and artifacts here are clean-room, repo-owned teaching material tied to `computer-vision-repo-derived`.

### Worked Examples

> [!example] Normalize a tiny orientation histogram. {#ex:04-feature-descriptors-descriptor-histogram}
> **Problem.** Normalize a tiny orientation histogram.
>
> **Setup.** Feature A has bins `(8,2,1,1)`.
>
> **Steps.**
>
> 1. Compute norm approximately `sqrt(70)=8.37`.
> 2. Divide each bin by the norm.
> 3. Compare the dominant orientation with weaker bins.
> 4. Record the resulting artifact and compare it with the stated metric or residual for this visual task.
>
> **Answer.** The normalized descriptor is about `(0.96,0.24,0.12,0.12)`.
>
> **Check.** Descriptor construction is a numeric artifact, not a label.

> [!example] Apply a nearest-neighbor ratio test. {#ex:04-feature-descriptors-ratio-test}
> **Problem.** Apply a nearest-neighbor ratio test.
>
> **Setup.** Feature B has best distance 0.31 and second distance 0.34.
>
> **Steps.**
>
> 1. Compute `0.31/0.34=0.91`.
> 2. Compare with a threshold such as 0.8.
> 3. Reject if the match is not distinctive.
> 4. Record the resulting artifact and compare it with the stated metric or residual for this visual task.
>
> **Answer.** The match is rejected.
>
> **Check.** Ambiguous descriptors need geometric or data repair.

> [!example] Score a RANSAC model. {#ex:04-feature-descriptors-ransac-refit}
> **Problem.** Score a RANSAC model.
>
> **Setup.** Use residuals `0.6,1.1,3.8,0.9,8.0` with threshold 2.0.
>
> **Steps.**
>
> 1. Mark inliers and outliers.
> 2. Count inliers.
> 3. Refit only if consensus is strong enough.
> 4. Record the resulting artifact and compare it with the stated metric or residual for this visual task.
>
> **Answer.** Three of five matches are inliers.
>
> **Check.** RANSAC needs residuals, not just random sampling.

> [!example] Diagnose repeated facade matches. {#ex:04-feature-descriptors-repeated-window}
> **Problem.** Diagnose repeated facade matches.
>
> **Setup.** A building has 20 identical windows and many descriptors have ratio 0.95.
>
> **Steps.**
>
> 1. Identify repeated texture.
> 2. Strengthen geometric model or add global constraints.
> 3. Inspect residual clusters after RANSAC.
> 4. Record the resulting artifact and compare it with the stated metric or residual for this visual task.
>
> **Answer.** Descriptor evidence is ambiguous; geometry must disambiguate.
>
> **Check.** Low descriptor distance can still be wrong.

## Working Method

1. State the desired output and its coordinate, label, state, mask, box, depth, or metric space.
2. Name the assumptions that make the chosen visual model legal.
3. Compute or inspect one concrete artifact by hand.
4. Compare the artifact with the declared task metric.
5. Report one failure mode and the evidence that would reveal it.

## Practice

1. **routine.** Compute ratio `0.20/0.50` and decide with threshold 0.8. Solution: The ratio is 0.40, so the match passes the ratio test.
2. **routine.** With residual threshold 2.0, classify residuals 1.7, 2.4, and 0.3. Solution: They are inlier, outlier, and inlier.
3. **conceptual.** Why should detection and description be separated? Solution: The detector chooses where to measure; the descriptor encodes what was measured for matching.
4. **derivation.** Explain why descriptor normalization helps with contrast changes. Solution: Scaling gradient magnitudes changes raw bins, but normalization reduces dependence on total magnitude.
5. **synthesis.** Plan feature matching for stitching two overlapping images. Solution: Detect stable points, build descriptors, run ratio test, estimate homography with RANSAC, refit, warp, and inspect seam residuals.
6. **error-diagnosis.** RANSAC finds a homography with few inliers on a mostly planar poster. What should be checked? Solution: Check descriptor ambiguity, outlier threshold, point spread, motion blur, and whether correspondences cover the plane.

## Common Failure Mode

Stopping after nearest-neighbor matching. Repair with a ratio table, RANSAC consensus, refit residuals, and repeated-texture diagnosis.

## Replies

To the first objection: libraries are useful after the model, artifact, and checks are named; otherwise their output is hard to audit. To the second: learned systems still rely on visual data assumptions, losses, metrics, and failure analysis. To the third: plausible pictures can hide wrong coordinates, labels, identities, scale, uncertainty, or invalid data splits.

---
title: Feature Descriptors
status: tested
sources:
  - computer-vision-repo-derived ch.4
kg_deps:
  def:computer-vision-feature-descriptors: []
  def:feature-descriptors-workflow:
    - def:computer-vision-feature-descriptors
  thm:computer-vision-feature-descriptors-test:
    - def:computer-vision-feature-descriptors
    - def:feature-descriptors-workflow
exports:
  - def:computer-vision-feature-descriptors
  - def:feature-descriptors-workflow
  - thm:computer-vision-feature-descriptors-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How can a learner actually use feature descriptors on image data, with computations and checks visible?

## Objections

One objection says a computer-vision chapter should mostly name the standard algorithms because real systems use libraries. Another says deep models make classical derivations optional. A third says a plausible visual output is enough evidence that the method worked.

## On The Contrary

A vision result is trustworthy only when the image evidence, model assumptions, computation, and task metric all point to the same conclusion.

## Main Answer

> [!def] Computer Vision Feature Descriptors {#def:computer-vision-feature-descriptors}
> A feature pipeline first detects repeatable image locations and then describes local appearance so that candidate correspondences can be compared across images.

> [!def] Feature Descriptors Workflow {#def:feature-descriptors-workflow}
> Descriptor construction normalizes a patch for scale/orientation when needed, pools evidence into a vector or bit string, matches with a declared distance, rejects ambiguous nearest neighbors, and verifies geometry.

> [!thm] Computer Vision Feature Descriptors Test {#thm:computer-vision-feature-descriptors-test}
> A descriptor match is usable only after appearance ambiguity and geometric residuals have both been checked. The ratio test rejects ambiguous descriptors; RANSAC rejects matches that do not support a single model.
> [!proof]
> The output determines what evidence counts. The assumptions determine which equations or algorithms are legal. The computation gives a candidate result. The metric, residual, or diagnostic check decides whether the result answers the intended vision task.

Source-backed teaching targets:

- detector versus descriptor
- SIFT-style orientation histograms
- ORB-style binary comparisons
- nearest-neighbor matching
- ratio test
- RANSAC
- geometric residuals

### Data Artifact

Match artifact:

| Match | d1 | d2 | ratio | homography residual px | RANSAC label |
| --- | ---: | ---: | ---: | ---: | --- |
| m1 | 0.32 | 0.61 | 0.52 | 1.1 | inlier |
| m2 | 0.42 | 0.70 | 0.60 | 2.4 | inlier |
| m3 | 0.44 | 0.49 | 0.90 | not fitted | ratio reject |
| m4 | 0.35 | 0.76 | 0.46 | 18.0 | geometric outlier |

The table separates appearance filtering from geometric verification. A low descriptor distance is not enough when the model residual is large.

### Worked Procedure

RANSAC feature workflow:
1. Detect keypoints in both images and compute descriptors.
2. Match each descriptor to its nearest and second-nearest neighbors.
3. Keep matches with `d1/d2` below the chosen ratio threshold.
4. Repeatedly sample the minimal set for the model, such as four point pairs for a homography.
5. Fit the model, compute reprojection residuals, count inliers under a pixel threshold, and refit on all inliers.

These steps are deliberately small enough to audit by hand. A library call can replace arithmetic during implementation, but it cannot replace the model statement or the residual check.

### Source-Spine Notes

The chapter is aligned to Szeliski Ch. 7-8; Solem feature matching companion. Restricted external sources are used as boundary references only; the teachable prose and examples here are clean-room, repo-owned synthesis. The practical requirement is that a learner can execute the core idea without needing the external book open beside them.

> [!example] Descriptor Histogram {#ex:04-feature-descriptors-descriptor-histogram}
> **Problem.** Build a tiny orientation descriptor.
>
> **Setup.** A patch has gradient-orientation counts `[3,1,0,4]` in four bins.
>
> **Steps.**
>
> 1. Normalize the count vector by its sum.
> 2. Compare the vector with another patch by Euclidean distance.
> 3. Remember that a real SIFT-style descriptor pools many cells and orientation bins.
>
> **Answer.** The normalized descriptor is `[0.375,0.125,0,0.5]`.
>
> **Check.** The vector describes a patch, not a point coordinate.

> [!example] Ransac Table {#ex:04-feature-descriptors-ransac-table}
> **Problem.** Classify RANSAC inliers from residuals.
>
> **Setup.** Residuals are `1.1`, `2.4`, and `18.0` pixels with threshold 3 pixels.
>
> **Steps.**
>
> 1. Compare each residual to the threshold.
> 2. Count inliers.
> 3. Refit the model on inliers, not on rejected points.
>
> **Answer.** The first two are inliers; the last is an outlier.
>
> **Check.** The threshold is in pixel residual units.

> [!example] Repeated Window {#ex:04-feature-descriptors-repeated-window}
> **Problem.** Diagnose false matches on repeated windows.
>
> **Setup.** Many windows produce ratios near 0.95 and two plausible homographies.
>
> **Steps.**
>
> 1. Check nearest and second-nearest distances.
> 2. Reject high ratios.
> 3. Segment by plane or gather broader spatial evidence.
>
> **Answer.** The scene has appearance repetition and possibly multiple planes.
>
> **Check.** RANSAC cannot make one model fit two genuine planes.

## Working Method

1. State the desired output and coordinate, label, state, or metric space.
2. Name the assumptions that make the chosen model legal.
3. Compute one representative artifact by hand: a table, residual, mask, cost, or trace.
4. Compare the result with the declared task metric.
5. Report one failure mode and the evidence that would reveal it.

## Practice

1. **routine.** Distances `0.28` and `0.40` with threshold `0.75`: pass? Solution: `0.28/0.40=0.70`, so the appearance match passes the ratio test.
2. **conceptual.** Why can RANSAC reject a descriptor match that passed the ratio test? Solution: Appearance similarity does not guarantee consistency with the scene geometry.
3. **derivation.** A homography RANSAC sample needs how many point pairs? Solution: Four nondegenerate point correspondences, because a homography has eight degrees of freedom up to scale.
4. **synthesis.** Plan a PCV-style image stitching baseline. Solution: Detect features, compute descriptors, apply ratio matching, fit homography with RANSAC, refit on inliers, warp, blend, and inspect residuals.
5. **error-diagnosis.** Many correct-looking local matches fail one homography. What scene issue is likely? Solution: Parallax or multiple planes make a single homography inappropriate.

## Common Failure Mode

The common failure is stopping after nearest-neighbor matching. Repair it with a match table, ratio threshold, RANSAC residual threshold, and inlier refit.

## Replies

To the first objection: libraries are useful after the model and checks are named; otherwise their output is hard to audit. To the second: learned systems still rely on visual data assumptions, losses, metrics, and failure analysis. To the third: plausible pictures can hide wrong coordinates, labels, identities, scale, or uncertainty.

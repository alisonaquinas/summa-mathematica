---
title: Stereo
status: tested
sources:
  - computer-vision-repo-derived ch.6
kg_deps:
  def:computer-vision-stereo:
    []
  def:stereo-workflow:
    - def:computer-vision-stereo
  def:stereo-artifact:
    - def:computer-vision-stereo
    - def:stereo-workflow
  thm:computer-vision-stereo-test:
    - def:computer-vision-stereo
    - def:stereo-workflow
    - def:stereo-artifact
  thm:stereo-pipeline-test:
    - def:computer-vision-stereo
    - def:stereo-workflow
    - def:stereo-artifact
exports:
  - def:computer-vision-stereo
  - def:stereo-workflow
  - def:stereo-artifact
  - thm:computer-vision-stereo-test
  - thm:stereo-pipeline-test
---

<!-- markdownlint-disable MD028 MD029 -->
## Question

How can a learner actually use stereo on visual data, with the pipeline, artifacts, computations, and failure checks visible?

## Objections

One objection says a computer-vision chapter can stop at naming standard operators because production systems use libraries. Another says learned models make classical visual evidence optional. A third says a plausible image output is enough proof that the method worked.

## On The Contrary

A vision result teaches and transfers only when the image evidence, model assumptions, intermediate artifact, computation, metric, and failure check are visible together.

## Main Answer

> [!def] Stereo {#def:computer-vision-stereo}
> Stereo estimates depth by matching corresponding image points across calibrated views and triangulating from disparity or epipolar geometry.

> [!def] Stereo Workflow {#def:stereo-workflow}
> A stereo workflow calibrates or rectifies views, computes correspondence costs, chooses disparity with confidence and occlusion checks, and converts disparity to depth with uncertainty.

> [!def] Stereo Data Artifact {#def:stereo-artifact}
> A data artifact is a small, inspectable table, grid, residual map, mask, cost trace, correspondence list, or routing matrix that makes the visual claim auditable before a library call hides the evidence.

> [!thm] Stereo Test {#thm:computer-vision-stereo-test}
> A stereo depth is credible when epipolar alignment, a scanline cost table, disparity choice, left-right consistency, and depth uncertainty are visible.
> [!proof]
> The requested output fixes the evidence space. The assumptions make only certain operations legal. The artifact exposes the intermediate state. The computation proposes an answer. The metric and failure check decide whether the answer is trustworthy for the task.

> [!thm] Stereo Pipeline Sufficiency {#thm:stereo-pipeline-test}
> A chapter-level pipeline is sufficient for practice when it states the input evidence, the intermediate artifact, the numerical or logical operation, the output contract, and at least one failure diagnostic.
> [!proof]
> Without the input evidence the learner cannot know what is measured. Without the artifact the method is only a name. Without the operation the result cannot be repeated. Without the output contract and diagnostic the result cannot be evaluated.

Source-backed teaching targets:

- epipolar geometry
- rectification
- matching costs
- disparity
- left-right consistency
- triangulation and uncertainty

### Data Artifact

Rectified scanline artifact:

Left patch center intensity: `50`

| right pixel shift `d` | right intensity | absolute cost | window cost | decision |
| --- | --- | --- | --- | --- |
| 2 | 30 | 20 | 42 | reject |
| 3 | 48 | 2 | 11 | candidate |
| 4 | 51 | 1 | 9 | best |
| 5 | 70 | 20 | 35 | reject |

Depth artifact with `f=800 px`, `B=0.12 m`:

| disparity | depth `Z=fB/d` | one-pixel depth change |
| --- | --- | --- |
| 4 | `24.0 m` | large |
| 12 | `8.0 m` | moderate |
| 40 | `2.4 m` | small |

### Full Worked Pipeline

Stereo evidence pipeline:

1. Calibrate the two cameras or state the known baseline and intrinsics.
2. Rectify images so corresponding points lie on the same scanline.
3. Compute matching costs over a window, not only one pixel, unless texture is very reliable.
4. Choose the disparity with the lowest cost and compare it with the second-best cost for confidence.
5. Run a left-right consistency check: matching left to right and right to left should return the same location.
6. Mark occlusions where one view has no credible partner.
7. Convert disparity to depth and propagate the effect of one-pixel disparity error.

Confidence trace:

| pixel | best cost | second cost | gap | left-right check | status |
| --- | --- | --- | --- | --- | --- |
| P | 9 | 11 | 2 | pass | low confidence |
| Q | 4 | 25 | 21 | pass | strong |
| R | 7 | 9 | 2 | fail | occlusion or mismatch |

### Source-Spine Notes

This chapter is aligned to Szeliski Ch. 12; reconstruction lane; photogrammetry scout boundary for stereo measurement accuracy. The restricted external PDFs, code archives, and data archives are used only as boundary and workflow checks. The prose, examples, exercises, and artifacts here are clean-room, repo-owned teaching material tied to `computer-vision-repo-derived`.

### Worked Examples

> [!example] Compute depth from disparity. {#ex:06-stereo-disparity-depth}
> **Problem.** Compute depth from disparity.
>
> **Setup.** Use `f=800`, `B=0.12`, and `d=12`.
>
> **Steps.**
>
> 1. Compute numerator `fB=96`.
> 2. Divide by disparity.
> 3. Attach metric units from the baseline.
> 4. Record the resulting artifact and compare it with the stated metric or residual for this visual task.
>
> **Answer.** Depth is `8.0 m`.
>
> **Check.** A pixel disparity becomes metric only through calibration.

> [!example] Choose disparity from a scanline cost table. {#ex:06-stereo-cost-table}
> **Problem.** Choose disparity from a scanline cost table.
>
> **Setup.** Use window costs 42, 11, 9, and 35 for disparities 2 through 5.
>
> **Steps.**
>
> 1. Pick the minimum cost.
> 2. Compare the gap to the second-best cost.
> 3. Flag low confidence if the gap is small.
> 4. Record the resulting artifact and compare it with the stated metric or residual for this visual task.
>
> **Answer.** Disparity 4 is best, but confidence is weak because 9 and 11 are close.
>
> **Check.** Best cost alone is not enough.

> [!example] Use left-right consistency. {#ex:06-stereo-occlusion-check}
> **Problem.** Use left-right consistency.
>
> **Setup.** Left pixel chooses right coordinate 20, but right coordinate 20 maps back to a different left pixel.
>
> **Steps.**
>
> 1. Record the forward match.
> 2. Run the reverse match.
> 3. Reject or mark occlusion if the coordinates disagree.
> 4. Record the resulting artifact and compare it with the stated metric or residual for this visual task.
>
> **Answer.** The pixel should be flagged, not trusted.
>
> **Check.** Occlusion handling is part of stereo.

> [!example] Compare depth uncertainty at two disparities. {#ex:06-stereo-uncertainty}
> **Problem.** Compare depth uncertainty at two disparities.
>
> **Setup.** Use `fB=96` and disparities 4 and 40.
>
> **Steps.**
>
> 1. Compute depths 24.0 and 2.4.
> 2. Compare depth change for one disparity pixel.
> 3. Notice far depth is more sensitive.
> 4. Record the resulting artifact and compare it with the stated metric or residual for this visual task.
>
> **Answer.** Small disparities are depth-unstable.
>
> **Check.** Far stereo estimates need larger uncertainty bars.

## Working Method

1. State the desired output and its coordinate, label, state, mask, box, depth, or metric space.
2. Name the assumptions that make the chosen visual model legal.
3. Compute or inspect one concrete artifact by hand.
4. Compare the artifact with the declared task metric.
5. Report one failure mode and the evidence that would reveal it.

## Practice

1. **routine.** Compute depth for `f=600`, `B=0.10`, `d=20`. Solution: `Z=600*0.10/20=3.0 m`.
2. **routine.** Select the best disparity from costs 18, 7, 13. Solution: Choose the middle disparity with cost 7.
3. **conceptual.** Why does rectification simplify stereo matching? Solution: It reduces the correspondence search from a 2D region to a 1D scanline.
4. **derivation.** Explain why far points have small disparity. Solution: For `Z=fB/d`, larger depth means smaller disparity for fixed focal length and baseline.
5. **synthesis.** Plan a stereo depth pipeline for a tabletop robot. Solution: Calibrate, rectify, compute window costs, aggregate or regularize disparity, left-right check, convert to depth, and report uncertainty near low-texture or occluded regions.
6. **error-diagnosis.** A blank white wall produces noisy disparity. Why? Solution: The wall lacks texture, so many disparities have similar costs and correspondence is ambiguous.

## Common Failure Mode

Reporting a depth image without correspondence confidence or occlusion status. Repair with scanline costs, left-right consistency, and disparity uncertainty.

## Replies

To the first objection: libraries are useful after the model, artifact, and checks are named; otherwise their output is hard to audit. To the second: learned systems still rely on visual data assumptions, losses, metrics, and failure analysis. To the third: plausible pictures can hide wrong coordinates, labels, identities, scale, uncertainty, or invalid data splits.

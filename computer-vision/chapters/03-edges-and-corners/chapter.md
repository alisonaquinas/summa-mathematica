---
title: Edges And Corners
status: tested
sources:
  - computer-vision-repo-derived ch.3
kg_deps:
  def:computer-vision-edges-and-corners:
    []
  def:edges-and-corners-workflow:
    - def:computer-vision-edges-and-corners
  def:edges-and-corners-artifact:
    - def:computer-vision-edges-and-corners
    - def:edges-and-corners-workflow
  thm:computer-vision-edges-and-corners-test:
    - def:computer-vision-edges-and-corners
    - def:edges-and-corners-workflow
    - def:edges-and-corners-artifact
  thm:edges-and-corners-pipeline-test:
    - def:computer-vision-edges-and-corners
    - def:edges-and-corners-workflow
    - def:edges-and-corners-artifact
exports:
  - def:computer-vision-edges-and-corners
  - def:edges-and-corners-workflow
  - def:edges-and-corners-artifact
  - thm:computer-vision-edges-and-corners-test
  - thm:edges-and-corners-pipeline-test
---

<!-- markdownlint-disable MD028 MD029 -->
## Question

How can a learner actually use edges and corners on visual data, with the pipeline, artifacts, computations, and failure checks visible?

## Objections

One objection says a computer-vision chapter can stop at naming standard operators because production systems use libraries. Another says learned models make classical visual evidence optional. A third says a plausible image output is enough proof that the method worked.

## On The Contrary

A vision result teaches and transfers only when the image evidence, model assumptions, intermediate artifact, computation, metric, and failure check are visible together.

## Main Answer

> [!def] Edges And Corners {#def:computer-vision-edges-and-corners}
> Edges and corners are sparse image events where intensity changes are stable enough to support localization, matching, or shape evidence.

> [!def] Edges And Corners Workflow {#def:edges-and-corners-workflow}
> An edge/corner workflow carries an image crop through derivatives, orientation, suppression or tensor aggregation, thresholding, scale selection, and repeatability checks.

> [!def] Edges And Corners Data Artifact {#def:edges-and-corners-artifact}
> A data artifact is a small, inspectable table, grid, residual map, mask, cost trace, correspondence list, or routing matrix that makes the visual claim auditable before a library call hides the evidence.

> [!thm] Edges And Corners Test {#thm:computer-vision-edges-and-corners-test}
> An edge or corner claim is credible when the gradient/tensor numbers, selected pixels, scale, and rejection thresholds are all visible.
> [!proof]
> The requested output fixes the evidence space. The assumptions make only certain operations legal. The artifact exposes the intermediate state. The computation proposes an answer. The metric and failure check decide whether the answer is trustworthy for the task.

> [!thm] Edges And Corners Pipeline Sufficiency {#thm:edges-and-corners-pipeline-test}
> A chapter-level pipeline is sufficient for practice when it states the input evidence, the intermediate artifact, the numerical or logical operation, the output contract, and at least one failure diagnostic.
> [!proof]
> Without the input evidence the learner cannot know what is measured. Without the artifact the method is only a name. Without the operation the result cannot be repeated. Without the output contract and diagnostic the result cannot be evaluated.

Source-backed teaching targets:

- finite differences
- Canny trace
- non-maximum suppression
- hysteresis
- Harris response
- scale-space

### Data Artifact

Gradient and corner artifact:

| pixel | `Ix` | `Iy` | magnitude | orientation bin | NMS result | hysteresis state |
| --- | --- | --- | --- | --- | --- | --- |
| A | 5 | 0 | 5 | horizontal | suppress | weak reject |
| B | 20 | 2 | 20.1 | horizontal | keep | strong edge |
| C | 9 | 1 | 9.1 | horizontal | keep only if connected | weak linked |
| D | 1 | 18 | 18.0 | vertical | keep | strong edge |

Harris window artifact:

| window | `sum Ix^2` | `sum Iy^2` | `sum IxIy` | interpretation |
| --- | --- | --- | --- | --- |
| vertical edge | 90 | 4 | 2 | one strong direction |
| corner | 70 | 65 | 8 | two strong directions |
| flat patch | 3 | 2 | 0 | no stable point |

### Full Worked Pipeline

Patch-to-feature pipeline:

1. Smooth the crop before derivatives so noise does not dominate finite differences.
2. Compute `Ix`, `Iy`, magnitude, and orientation for each candidate pixel.
3. For Canny-style edges, compare a pixel only with neighbors along the gradient direction and suppress non-maxima.
4. Apply high and low thresholds, then keep weak pixels only when connected to strong pixels.
5. For corners, aggregate derivative products in a window to form the structure tensor.
6. Interpret two large eigen-directions as a corner, one large direction as an edge, and neither as flat.
7. Repeat at a second scale when the object size changes, and report whether detections remain stable.

Scale artifact: a 1-pixel checker corner is stable at sigma 1, but a blurred junction of width 9 pixels needs a larger scale. A detector without a scale check can either chase texture or miss true junctions.

### Source-Spine Notes

This chapter is aligned to Szeliski Ch. 7; feature extraction lane. The restricted external PDFs, code archives, and data archives are used only as boundary and workflow checks. The prose, examples, exercises, and artifacts here are clean-room, repo-owned teaching material tied to `computer-vision-repo-derived`.

### Worked Examples

> [!example] Trace one edge candidate through NMS and hysteresis. {#ex:03-edges-and-corners-nms-hysteresis}
> **Problem.** Trace one edge candidate through NMS and hysteresis.
>
> **Setup.** Pixel B has magnitude 20.1; neighboring magnitudes along orientation are 9.1 and 5.
>
> **Steps.**
>
> 1. Keep B because it is locally maximal.
> 2. Mark B strong because it exceeds the high threshold 15.
> 3. Keep connected weak pixel C only because B is adjacent.
> 4. Record the resulting artifact and compare it with the stated metric or residual for this visual task.
>
> **Answer.** B survives and C survives through connectivity.
>
> **Check.** Hysteresis is not the same as one global threshold.

> [!example] Classify a structure tensor window. {#ex:03-edges-and-corners-harris-window}
> **Problem.** Classify a structure tensor window.
>
> **Setup.** Use `sum Ix^2=70`, `sum Iy^2=65`, and `sum IxIy=8`.
>
> **Steps.**
>
> 1. Observe that both directional energy terms are large.
> 2. Compare with the edge row where one term dominates.
> 3. Classify the window by two-direction stability.
> 4. Record the resulting artifact and compare it with the stated metric or residual for this visual task.
>
> **Answer.** The window is corner-like.
>
> **Check.** A corner is not just a large gradient.

> [!example] Explain a missed thick corner. {#ex:03-edges-and-corners-scale-choice}
> **Problem.** Explain a missed thick corner.
>
> **Setup.** A junction has width 9 pixels and derivatives were measured at sigma 1.
>
> **Steps.**
>
> 1. Compare feature width with derivative scale.
> 2. Expect fragmented responses at too small a scale.
> 3. Retry at a larger scale and test repeatability.
> 4. Record the resulting artifact and compare it with the stated metric or residual for this visual task.
>
> **Answer.** The detector scale is too small.
>
> **Check.** Scale is part of the feature definition.

> [!example] Build a 4-pixel edge map from the table. {#ex:03-edges-and-corners-edge-map-artifact}
> **Problem.** Build a 4-pixel edge map from the table.
>
> **Setup.** Use high threshold 15 and low threshold 8.
>
> **Steps.**
>
> 1. Strong pixels are B and D.
> 2. Weak candidate C is above low threshold.
> 3. Keep C only if connected to a strong pixel along the edge trace.
> 4. Record the resulting artifact and compare it with the stated metric or residual for this visual task.
>
> **Answer.** The final map contains B, C, and D if C is connected; A is rejected.
>
> **Check.** Thresholding plus connectivity defines the output.

## Working Method

1. State the desired output and its coordinate, label, state, mask, box, depth, or metric space.
2. Name the assumptions that make the chosen visual model legal.
3. Compute or inspect one concrete artifact by hand.
4. Compare the artifact with the declared task metric.
5. Report one failure mode and the evidence that would reveal it.

## Practice

1. **routine.** Compute magnitude for `Ix=6`, `Iy=8`. Solution: The magnitude is `sqrt(36+64)=10`.
2. **routine.** With high threshold 12 and low threshold 6, classify magnitudes 14, 8, and 4 before connectivity. Solution: They are strong, weak, and reject.
3. **conceptual.** Why can an edge be bad for two-dimensional matching? Solution: An edge localizes well across the edge but poorly along it, creating the aperture ambiguity.
4. **derivation.** Use tensor energies to distinguish an edge from a corner. Solution: One large eigen-direction and one small direction indicates an edge; two large directions indicate a corner.
5. **synthesis.** Design an edge/corner extraction for a checkerboard calibration image. Solution: Smooth, compute derivatives, run corner detector at target scale, suppress non-maxima, fit subpixel corners, and inspect repeatability and residuals.
6. **error-diagnosis.** A detector returns many points on sensor noise. What failed? Solution: Smoothing, threshold selection, scale selection, or repeatability filtering is too weak.

## Common Failure Mode

Accepting an edge map because it looks plausible. Repair by showing derivative numbers, suppression decisions, thresholds, and scale.

## Replies

To the first objection: libraries are useful after the model, artifact, and checks are named; otherwise their output is hard to audit. To the second: learned systems still rely on visual data assumptions, losses, metrics, and failure analysis. To the third: plausible pictures can hide wrong coordinates, labels, identities, scale, uncertainty, or invalid data splits.

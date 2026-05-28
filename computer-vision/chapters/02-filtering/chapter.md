---
title: Filtering
status: tested
sources:
  - computer-vision-repo-derived ch.2
kg_deps:
  def:computer-vision-filtering:
    []
  def:filtering-workflow:
    - def:computer-vision-filtering
  def:filtering-artifact:
    - def:computer-vision-filtering
    - def:filtering-workflow
  thm:computer-vision-filtering-test:
    - def:computer-vision-filtering
    - def:filtering-workflow
    - def:filtering-artifact
  thm:filtering-pipeline-test:
    - def:computer-vision-filtering
    - def:filtering-workflow
    - def:filtering-artifact
exports:
  - def:computer-vision-filtering
  - def:filtering-workflow
  - def:filtering-artifact
  - thm:computer-vision-filtering-test
  - thm:filtering-pipeline-test
---

<!-- markdownlint-disable MD028 MD029 -->
## Question

How can a learner actually use filtering on visual data, with the pipeline, artifacts, computations, and failure checks visible?

## Objections

One objection says a computer-vision chapter can stop at naming standard operators because production systems use libraries. Another says learned models make classical visual evidence optional. A third says a plausible image output is enough proof that the method worked.

## On The Contrary

A vision result teaches and transfers only when the image evidence, model assumptions, intermediate artifact, computation, metric, and failure check are visible together.

## Main Answer

> [!def] Filtering {#def:computer-vision-filtering}
> Filtering transforms an image by local or multiscale operations that suppress, preserve, or expose selected spatial structure.

> [!def] Filtering Workflow {#def:filtering-workflow}
> A filtering workflow matches the operator to a noise, scale, or frequency target, states the boundary rule, and checks the artifact it creates near edges and textures.

> [!def] Filtering Data Artifact {#def:filtering-artifact}
> A data artifact is a small, inspectable table, grid, residual map, mask, cost trace, correspondence list, or routing matrix that makes the visual claim auditable before a library call hides the evidence.

> [!thm] Filtering Test {#thm:computer-vision-filtering-test}
> A filter choice is justified when a patch calculation, a frequency or scale explanation, and a before/after image artifact all support the intended visual output.
> [!proof]
> The requested output fixes the evidence space. The assumptions make only certain operations legal. The artifact exposes the intermediate state. The computation proposes an answer. The metric and failure check decide whether the answer is trustworthy for the task.

> [!thm] Filtering Pipeline Sufficiency {#thm:filtering-pipeline-test}
> A chapter-level pipeline is sufficient for practice when it states the input evidence, the intermediate artifact, the numerical or logical operation, the output contract, and at least one failure diagnostic.
> [!proof]
> Without the input evidence the learner cannot know what is measured. Without the artifact the method is only a name. Without the operation the result cannot be repeated. Without the output contract and diagnostic the result cannot be evaluated.

Source-backed teaching targets:

- convolution and correlation
- nonlinear filters
- boundary rules
- frequency intuition
- Gaussian pyramids
- code/data companion workflow

### Data Artifact

Patch, frequency, and pyramid artifact:

| Input patch or level | Operation | Output | Interpretation |
| --- | --- | --- | --- |
| `[[10,10,10],[10,90,10],[10,10,10]]` | mean | `18.9` | impulse spreads |
| same patch | median | `10` | impulse removed |
| `[[0,0,80],[0,0,80],[0,0,80]]` | 3 by 3 mean center | `26.7` | edge blurred |
| alternating row `[0,100,0,100]` | low-pass blur | near constant | high frequency damped |
| level 0 width `640` | Gaussian then decimate | level 1 width `320` | anti-alias before downsample |

### Full Worked Pipeline

Executable-style filtering pipeline:

1. Load a grayscale or color image and keep an untouched copy for residual inspection.
2. Estimate corruption: isolated impulses, Gaussian-like grain, JPEG/block artifacts, blur, or scale mismatch.
3. Select operator: median for impulses, Gaussian for scale/noise, bilateral for edge-preserving smoothing, derivative filter for structure.
4. State padding: reflect is often safer than zero padding for natural images.
5. Compute one 3 by 3 patch by hand to verify normalization and direction.
6. Build a small pyramid only after Gaussian prefiltering, then compare level-to-level feature stability.
7. Save artifacts: original crop, filtered crop, residual image, and edge profile across a boundary.

Edge profile artifact:

| pixel index | original | Gaussian blur | median |
| --- | --- | --- | --- |
| -2 | 0 | 6 | 0 |
| -1 | 0 | 24 | 0 |
| 0 | 100 | 76 | 100 |
| 1 | 100 | 94 | 100 |

The Gaussian makes a ramp; the median preserves the step in this ideal case.

### Source-Spine Notes

This chapter is aligned to Szeliski Ch. 3; Solem PCV filtering companion as boundary workflow; signal-processing handoff for deeper Fourier theory. The restricted external PDFs, code archives, and data archives are used only as boundary and workflow checks. The prose, examples, exercises, and artifacts here are clean-room, repo-owned teaching material tied to `computer-vision-repo-derived`.

### Worked Examples

> [!example] Compare mean and median on one noisy patch. {#ex:02-filtering-median-impulse}
> **Problem.** Compare mean and median on one noisy patch.
>
> **Setup.** Use a 3 by 3 patch with center value 90 and all neighbors 10.
>
> **Steps.**
>
> 1. Sum all nine values for the mean.
> 2. Sort all nine values for the median.
> 3. Ask which output matches the surrounding region.
> 4. Record the resulting artifact and compare it with the stated metric or residual for this visual task.
>
> **Answer.** Mean is `18.9`; median is `10`.
>
> **Check.** The median matches impulse noise better.

> [!example] Explain why downsampling should follow smoothing. {#ex:02-filtering-pyramid-step}
> **Problem.** Explain why downsampling should follow smoothing.
>
> **Setup.** A `640` pixel row is reduced to `320` pixels.
>
> **Steps.**
>
> 1. Notice that every other sample will be dropped.
> 2. Blur first to remove frequencies too fine for level 1.
> 3. Check whether edges remain localizable after decimation.
> 4. Record the resulting artifact and compare it with the stated metric or residual for this visual task.
>
> **Answer.** Gaussian prefiltering reduces aliasing before the pyramid step.
>
> **Check.** Skipping the blur can create false structures.

> [!example] Diagnose a dark frame after blurring. {#ex:02-filtering-boundary-rule}
> **Problem.** Diagnose a dark frame after blurring.
>
> **Setup.** A bright image was blurred with zero padding.
>
> **Steps.**
>
> 1. Compute a corner window containing zeros.
> 2. Compare with reflect padding.
> 3. Decide whether the dark border existed in the scene.
> 4. Record the resulting artifact and compare it with the stated metric or residual for this visual task.
>
> **Answer.** The border is a padding artifact.
>
> **Check.** Boundary rules are part of the model.

> [!example] Tune bilateral filtering for a textured wall. {#ex:02-filtering-bilateral-scale}
> **Problem.** Tune bilateral filtering for a textured wall.
>
> **Setup.** Speckles remain after using range scale 2 on 8-bit intensities.
>
> **Steps.**
>
> 1. Identify that similar noisy intensities are not being grouped.
> 2. Increase range or spatial scale cautiously.
> 3. Check edge profile so object boundaries are not washed out.
> 4. Record the resulting artifact and compare it with the stated metric or residual for this visual task.
>
> **Answer.** The original range scale is too conservative.
>
> **Check.** Denoising and edge preservation trade off.

## Working Method

1. State the desired output and its coordinate, label, state, mask, box, depth, or metric space.
2. Name the assumptions that make the chosen visual model legal.
3. Compute or inspect one concrete artifact by hand.
4. Compare the artifact with the declared task metric.
5. Report one failure mode and the evidence that would reveal it.

## Practice

1. **routine.** Average the center of `[[1,2,1],[2,6,2],[1,2,1]]` with a normalized box filter. Solution: The sum is 18, so the average is 2.
2. **routine.** A separable 7 by 7 Gaussian uses how many one-dimensional samples per pixel? Solution: It uses 7 horizontal plus 7 vertical samples, or 14, instead of 49.
3. **conceptual.** Why does a median filter preserve a sharp step better than a mean in the ideal artifact table? Solution: The median chooses an existing rank value; the mean blends both sides of the edge.
4. **derivation.** Describe the residual image produced by subtracting a blurred image from the original. Solution: It emphasizes high-frequency details and noise because low-frequency content is removed.
5. **synthesis.** Build a filter pipeline for salt-and-pepper noise on scanned text. Solution: Use small median filtering, inspect stroke connectivity, compare a residual crop, and avoid zero-padding borders.
6. **error-diagnosis.** A pyramid detector changes keypoint position after downsampling. What evidence should be checked? Solution: Check prefiltering, scale normalization, boundary effects, and whether the point is stable across adjacent pyramid levels.

## Common Failure Mode

Naming a filter without naming the noise or scale target. Repair by pairing each operator with a patch result, residual image, and edge check.

## Replies

To the first objection: libraries are useful after the model, artifact, and checks are named; otherwise their output is hard to audit. To the second: learned systems still rely on visual data assumptions, losses, metrics, and failure analysis. To the third: plausible pictures can hide wrong coordinates, labels, identities, scale, uncertainty, or invalid data splits.

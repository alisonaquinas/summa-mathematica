---
title: Motion
status: tested
sources:
  - computer-vision-repo-derived ch.7
kg_deps:
  def:computer-vision-motion:
    []
  def:motion-workflow:
    - def:computer-vision-motion
  def:motion-artifact:
    - def:computer-vision-motion
    - def:motion-workflow
  thm:computer-vision-motion-test:
    - def:computer-vision-motion
    - def:motion-workflow
    - def:motion-artifact
  thm:motion-pipeline-test:
    - def:computer-vision-motion
    - def:motion-workflow
    - def:motion-artifact
exports:
  - def:computer-vision-motion
  - def:motion-workflow
  - def:motion-artifact
  - thm:computer-vision-motion-test
  - thm:motion-pipeline-test
---

<!-- markdownlint-disable MD028 MD029 -->
## Question

How can a learner actually use motion on visual data, with the pipeline, artifacts, computations, and failure checks visible?

## Objections

One objection says a computer-vision chapter can stop at naming standard operators because production systems use libraries. Another says learned models make classical visual evidence optional. A third says a plausible image output is enough proof that the method worked.

## On The Contrary

A vision result teaches and transfers only when the image evidence, model assumptions, intermediate artifact, computation, metric, and failure check are visible together.

## Main Answer

> [!def] Motion {#def:computer-vision-motion}
> Motion estimation uses temporal image changes to infer pixel displacement, camera motion, object motion, or stabilized video coordinates.

> [!def] Motion Workflow {#def:motion-workflow}
> A motion workflow states brightness constancy limits, estimates local or parametric displacement, checks conditioning and residuals, and separates camera motion from independently moving objects.

> [!def] Motion Data Artifact {#def:motion-artifact}
> A data artifact is a small, inspectable table, grid, residual map, mask, cost trace, correspondence list, or routing matrix that makes the visual claim auditable before a library call hides the evidence.

> [!thm] Motion Test {#thm:computer-vision-motion-test}
> A motion estimate is usable when the optical-flow equations, residuals, conditioning, pyramid trace, and model ownership are all shown.
> [!proof]
> The requested output fixes the evidence space. The assumptions make only certain operations legal. The artifact exposes the intermediate state. The computation proposes an answer. The metric and failure check decide whether the answer is trustworthy for the task.

> [!thm] Motion Pipeline Sufficiency {#thm:motion-pipeline-test}
> A chapter-level pipeline is sufficient for practice when it states the input evidence, the intermediate artifact, the numerical or logical operation, the output contract, and at least one failure diagnostic.
> [!proof]
> Without the input evidence the learner cannot know what is measured. Without the artifact the method is only a name. Without the operation the result cannot be repeated. Without the output contract and diagnostic the result cannot be evaluated.

Source-backed teaching targets:

- brightness constancy
- Lucas-Kanade
- conditioning
- Horn-Schunck boundary
- pyramids
- parametric motion and motion segmentation

### Data Artifact

Lucas-Kanade artifact:

| row | `Ix` | `Iy` | `It` | equation |
| --- | --- | --- | --- | --- |
| 1 | 1 | 0 | -2 | `u=2` |
| 2 | 0 | 1 | -1 | `v=1` |
| 3 | 1 | 1 | -3.2 | `u+v=3.2` |
| 4 | 2 | 1 | -5.1 | `2u+v=5.1` |

Least-squares result is near `(u,v)=(2.03,1.04)` with nonzero residuals.

Motion model artifact:

| evidence | model | output | failure if wrong |
| --- | --- | --- | --- |
| local texture patch | Lucas-Kanade | local flow | aperture/conditioning |
| whole static background | affine or homography | stabilization warp | moving foreground biases fit |
| independent car | layered motion | object flow | camera motion hides object motion |

### Full Worked Pipeline

Motion pipeline:

1. Choose the temporal output: dense flow, sparse tracks, global camera stabilization, or moving-object segmentation.
2. Check brightness constancy assumptions: exposure changes, shadows, blur, and occlusion can break them.
3. Compute local derivatives and solve the overdetermined flow equation in a window.
4. Inspect the normal matrix; one strong gradient direction creates the aperture problem.
5. Use a pyramid for large displacements: estimate coarse motion, warp, refine at finer scales.
6. Fit a parametric background model when the camera moves, then inspect residual flow for independent objects.
7. Record residuals and rejected pixels, especially near motion boundaries.

Pyramid trace:

| level | image scale | estimated shift | refinement |
| --- | --- | --- | --- |
| 2 | quarter | `(1.0,0.5)` | coarse background |
| 1 | half | `(2.1,1.1)` | after upsample |
| 0 | full | `(4.3,2.0)` | final flow |

### Source-Spine Notes

This chapter is aligned to Szeliski Ch. 9; tracking and video lane. The restricted external PDFs, code archives, and data archives are used only as boundary and workflow checks. The prose, examples, exercises, and artifacts here are clean-room, repo-owned teaching material tied to `computer-vision-repo-derived`.

### Worked Examples

> [!example] Solve a small Lucas-Kanade system. {#ex:07-motion-lk-residual}
> **Problem.** Solve a small Lucas-Kanade system.
>
> **Setup.** Use the four equations in the artifact.
>
> **Steps.**
>
> 1. Use the first two equations as a starting estimate `(2,1)`.
> 2. Check rows 3 and 4 for residuals.
> 3. Adjust by least squares to reduce total residual.
> 4. Record the resulting artifact and compare it with the stated metric or residual for this visual task.
>
> **Answer.** The flow is near `(2.03,1.04)`.
>
> **Check.** Real flow has residuals; zero residual examples are too clean.

> [!example] Detect the aperture problem. {#ex:07-motion-aperture-conditioning}
> **Problem.** Detect the aperture problem.
>
> **Setup.** A window has gradients mostly in `Ix` with almost no `Iy`.
>
> **Steps.**
>
> 1. Form the normal matrix conceptually.
> 2. Notice that one direction has little information.
> 3. Reject, enlarge the window, or use features/corners.
> 4. Record the resulting artifact and compare it with the stated metric or residual for this visual task.
>
> **Answer.** Motion along the edge is poorly constrained.
>
> **Check.** A large gradient is not always a good flow point.

> [!example] Trace a large displacement through a pyramid. {#ex:07-motion-pyramid-motion}
> **Problem.** Trace a large displacement through a pyramid.
>
> **Setup.** Final full-resolution motion is about `(4.3,2.0)`.
>
> **Steps.**
>
> 1. Estimate a smaller motion at quarter scale.
> 2. Upsample to initialize the next level.
> 3. Refine after warping.
> 4. Record the resulting artifact and compare it with the stated metric or residual for this visual task.
>
> **Answer.** Coarse-to-fine flow prevents local search from missing large motion.
>
> **Check.** Pyramids depend on valid warping and texture.

> [!example] Separate camera motion from object motion. {#ex:07-motion-background-model}
> **Problem.** Separate camera motion from object motion.
>
> **Setup.** A panning camera sees a moving cyclist.
>
> **Steps.**
>
> 1. Fit background homography from static features.
> 2. Subtract predicted background motion.
> 3. Segment residual flow around the cyclist.
> 4. Record the resulting artifact and compare it with the stated metric or residual for this visual task.
>
> **Answer.** The cyclist appears as independent residual motion.
>
> **Check.** Tracking is not the same as global stabilization.

## Working Method

1. State the desired output and its coordinate, label, state, mask, box, depth, or metric space.
2. Name the assumptions that make the chosen visual model legal.
3. Compute or inspect one concrete artifact by hand.
4. Compare the artifact with the declared task metric.
5. Report one failure mode and the evidence that would reveal it.

## Practice

1. **routine.** For equation `3u+0v=6`, what component is directly constrained? Solution: `u=2` is constrained; `v` is unconstrained by that row.
2. **routine.** A full-resolution shift is 8 pixels. What shift appears at quarter scale? Solution: About 2 pixels.
3. **conceptual.** Why does brightness constancy fail under a moving shadow? Solution: Intensity changes can be caused by illumination, not object or camera displacement.
4. **derivation.** State the optical-flow equation from brightness constancy in words. Solution: The spatial intensity gradient dotted with velocity plus temporal intensity change should be zero.
5. **synthesis.** Plan video stabilization for a handheld clip. Solution: Detect features, match/track them, reject moving foreground, fit affine or homography background motion, smooth the trajectory, warp frames, and inspect borders/residuals.
6. **error-diagnosis.** Flow is reliable on corners but noisy on a flat wall. Why? Solution: Flat regions have weak gradients, so the flow equation is underconstrained and noise dominates.

## Common Failure Mode

Using local flow as if it were object motion. Repair by naming the motion model, conditioning, pyramid trace, and residual segmentation.

## Replies

To the first objection: libraries are useful after the model, artifact, and checks are named; otherwise their output is hard to audit. To the second: learned systems still rely on visual data assumptions, losses, metrics, and failure analysis. To the third: plausible pictures can hide wrong coordinates, labels, identities, scale, uncertainty, or invalid data splits.

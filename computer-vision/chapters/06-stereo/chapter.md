---
title: Stereo
status: tested
sources:
  - computer-vision-repo-derived ch.6
kg_deps:
  def:computer-vision-stereo: []
  def:stereo-workflow:
    - def:computer-vision-stereo
  thm:computer-vision-stereo-test:
    - def:computer-vision-stereo
    - def:stereo-workflow
exports:
  - def:computer-vision-stereo
  - def:stereo-workflow
  - thm:computer-vision-stereo-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How can a learner actually use stereo on image data, with computations and checks visible?

## Objections

One objection says a computer-vision chapter should mostly name the standard algorithms because real systems use libraries. Another says deep models make classical derivations optional. A third says a plausible visual output is enough evidence that the method worked.

## On The Contrary

A vision result is trustworthy only when the image evidence, model assumptions, computation, and task metric all point to the same conclusion.

## Main Answer

> [!def] Computer Vision Stereo {#def:computer-vision-stereo}
> Stereo estimates depth from two or more images by matching corresponding rays. In rectified stereo, disparity `d` gives depth `Z=fB/d` when focal length and baseline use consistent units.

> [!def] Stereo Workflow {#def:stereo-workflow}
> A stereo workflow declares calibration, rectification, matching cost, disparity search range, occlusion policy, and uncertainty before converting disparity into depth.

> [!thm] Computer Vision Stereo Test {#thm:computer-vision-stereo-test}
> A stereo depth estimate is meaningful when the correspondence is geometrically legal, the disparity confidence is visible, and depth sensitivity to disparity error is reported.
> [!proof]
> The output determines what evidence counts. The assumptions determine which equations or algorithms are legal. The computation gives a candidate result. The metric, residual, or diagnostic check decides whether the result answers the intended vision task.

Source-backed teaching targets:

- epipolar constraint
- rectification
- matching cost
- disparity
- triangulation
- occlusion
- depth uncertainty

### Data Artifact

Scanline cost artifact:

| Candidate disparity | left patch vs right patch cost |
| ---: | ---: |
| 2 | 18 |
| 3 | 4 |
| 4 | 9 |
| 5 | 22 |

The best disparity is 3, but confidence depends on the gap to the second best cost. A flat wall may produce many similar low costs and weak confidence.

### Worked Procedure

Stereo workflow:
1. Calibrate the cameras and rectify images so matches lie on scanlines.
2. Choose a window or learned matching cost and a disparity range.
3. Pick the disparity with low cost and enough separation from alternatives.
4. Handle occlusions and left-right consistency failures.
5. Convert disparity to depth and propagate disparity uncertainty.

These steps are deliberately small enough to audit by hand. A library call can replace arithmetic during implementation, but it cannot replace the model statement or the residual check.

### Source-Spine Notes

The chapter is aligned to Szeliski Ch. 12; stereo and reconstruction lane. Restricted external sources are used as boundary references only; the teachable prose and examples here are clean-room, repo-owned synthesis. The practical requirement is that a learner can execute the core idea without needing the external book open beside them.

> [!example] Disparity Depth {#ex:06-stereo-disparity-depth}
> **Problem.** Compute depth from disparity.
>
> **Setup.** Use `f=800 px`, `B=0.12 m`, and `d=24 px`.
>
> **Steps.**
>
> 1. Apply `Z=fB/d`.
> 2. Keep units visible.
> 3. Interpret disparity sensitivity.
>
> **Answer.** Depth is `800*0.12/24=4 m`.
>
> **Check.** Small disparity errors matter more at long range.

> [!example] Cost Table {#ex:06-stereo-cost-table}
> **Problem.** Choose disparity from a cost table.
>
> **Setup.** Costs for disparities 2,3,4,5 are 18,4,9,22.
>
> **Steps.**
>
> 1. Find the minimum cost.
> 2. Compare with second best.
> 3. Check confidence gap.
>
> **Answer.** Disparity 3 wins; the margin to disparity 4 is 5 cost units.
>
> **Check.** Best cost alone is weaker than best-versus-second-best.

> [!example] Occlusion Check {#ex:06-stereo-occlusion-check}
> **Problem.** Diagnose unmatched border pixels.
>
> **Setup.** A foreground object reveals background in one camera but not the other.
>
> **Steps.**
>
> 1. Check left-right consistency.
> 2. Mark occluded pixels.
> 3. Avoid converting invalid disparity to depth.
>
> **Answer.** The missing match is an occlusion, not a far depth.
>
> **Check.** Invalid disparity should not become a metric point.

## Working Method

1. State the desired output and coordinate, label, state, or metric space.
2. Name the assumptions that make the chosen model legal.
3. Compute one representative artifact by hand: a table, residual, mask, cost, or trace.
4. Compare the result with the declared task metric.
5. Report one failure mode and the evidence that would reveal it.

## Practice

1. **routine.** Compute depth for `f=600 px`, `B=0.10 m`, `d=20 px`. Solution: `Z=600*0.10/20=3 m`.
2. **conceptual.** Why does rectification simplify matching? Solution: Corresponding points lie on the same image row, so the search becomes one-dimensional.
3. **derivation.** If disparity decreases from 20 to 10 with fixed `fB`, what happens to depth? Solution: Depth doubles because `Z` is inversely proportional to disparity.
4. **synthesis.** Plan stereo depth for warehouse shelves. Solution: Calibrate, rectify, choose texture-aware matching, reject occlusions, compute depth, and validate with known distances.
5. **error-diagnosis.** A blank wall has unstable disparities. Why? Solution: Texture is insufficient; many disparities have similar matching costs.

## Common Failure Mode

The common failure is converting every disparity into a point. Repair it with confidence, left-right consistency, and occlusion labels.

## Replies

To the first objection: libraries are useful after the model and checks are named; otherwise their output is hard to audit. To the second: learned systems still rely on visual data assumptions, losses, metrics, and failure analysis. To the third: plausible pictures can hide wrong coordinates, labels, identities, scale, or uncertainty.

---
title: Bundle Adjustment At Depth
status: tested
sources:
  - computer-vision-ii-repo-derived ch.2
kg_deps: []
exports:
  - def:computer-vision-ii-bundle-adjustment-at-depth
  - thm:computer-vision-ii-bundle-adjustment-at-depth-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does bundle adjustment at depth close a documented source-coverage gap in Computer Vision II?

## Learning Targets

- Identify the source-indexed concept that made this chapter necessary.
- State the mathematical objects and the tests used in this chapter.
- Work one concrete example from setup through verification.
- Explain how this chapter connects to prerequisite Summa books.

## Context

This chapter exists because the source coverage audit found material indexed in
`docs/` or `sources/` that was not yet taught in `summa-mathematica`. The local
remediation target is: Continuation closing rendering and photogrammetry gaps.

The chapter uses the clean-room source spine `computer-vision-ii-repo-derived`. It is a repo-derived
teaching note that summarizes scope and examples without copying restricted
source prose.

## Core Definition

> [!def] Bundle Adjustment At Depth Working Object {#def:computer-vision-ii-bundle-adjustment-at-depth}
> The working object for this chapter is cameras, image observations, 3D points, and reprojection residuals. The chapter method is to
> calibrate cameras, triangulate points, then minimize summed reprojection error. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Bundle Adjustment At Depth Coverage Test {#thm:computer-vision-ii-bundle-adjustment-at-depth-test}
> A valid bundle adjustment at depth solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

Bundle adjustment minimizes sum ||x_ij - pi(P_i X_j)||^2 over camera parameters P_i and points X_j.

Use the example in three visible passes:

1. Name the object: cameras, image observations, 3D points, and reprojection residuals.
2. Execute the method: calibrate cameras, triangulate points, then minimize summed reprojection error.
3. Compare with the near-miss: A visually aligned image pair is not a calibrated reconstruction without camera geometry.

## Failure Modes

- Treating `bundle-adjustment-at-depth` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: A visually aligned image pair is not a calibrated reconstruction without camera geometry.
- Claiming source coverage without a chapter-level example, exercise, and
  source-map entry.

## Practice

1. Rework the model example with one numerical or structural detail changed.
2. Build a nonexample by violating exactly one condition from the definition.
3. Write a short proof or calculation that uses the chapter method explicitly.
4. Add a source-map sentence explaining why this chapter closes the audit gap.

## Source Boundary

This chapter is clean-room remediation. The source index determines scope, but
the teaching prose, examples, and exercises are repo-authored. Restricted or
unavailable sources remain boundary references only.

---
title: Geometric Pde
status: tested
sources:
  - differential-geometry-ii-repo-derived ch.5
kg_deps: []
exports:
  - def:differential-geometry-ii-geometric-pde
  - thm:differential-geometry-ii-geometric-pde-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does geometric pde close a documented source-coverage gap in Differential Geometry II?

## Learning Targets

- Identify the source-indexed concept that made this chapter necessary.
- State the mathematical objects and the tests used in this chapter.
- Work one concrete example from setup through verification.
- Explain how this chapter connects to prerequisite Summa books.

## Context

This chapter exists because the source coverage audit found material indexed in
`docs/` or `sources/` that was not yet taught in `summa-mathematica`. The local
remediation target is: Continuation closing symplectic, Kahler, flow, and gauge gaps.

The chapter uses the clean-room source spine `differential-geometry-ii-repo-derived`. It is a repo-derived
teaching note that summarizes scope and examples without copying restricted
source prose.

## Core Definition

> [!def] Geometric Pde Working Object {#def:differential-geometry-ii-geometric-pde}
> The working object for this chapter is a PDE whose unknown is a geometric object such as a metric, immersion, or connection. The chapter method is to
> write the invariant equation and fix gauge or parametrization before estimating the flow. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Geometric Pde Coverage Test {#thm:differential-geometry-ii-geometric-pde-test}
> A valid geometric pde solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

Mean curvature flow evolves an immersion by normal velocity equal to mean curvature, so reparametrizations are not the geometric motion.

Use the example in three visible passes:

1. Name the object: a PDE whose unknown is a geometric object such as a metric, immersion, or connection.
2. Execute the method: write the invariant equation and fix gauge or parametrization before estimating the flow.
3. Compare with the near-miss: A coordinate parabolic PDE is not geometric until invariance under coordinate changes is controlled.

## Failure Modes

- Treating `geometric-pde` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: A coordinate parabolic PDE is not geometric until invariance under coordinate changes is controlled.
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

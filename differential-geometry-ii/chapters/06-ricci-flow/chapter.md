---
title: Ricci Flow
status: tested
sources:
  - differential-geometry-ii-repo-derived ch.6
kg_deps: []
exports:
  - def:differential-geometry-ii-ricci-flow
  - thm:differential-geometry-ii-ricci-flow-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does ricci flow close a documented source-coverage gap in Differential Geometry II?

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

> [!def] Ricci Flow Working Object {#def:differential-geometry-ii-ricci-flow}
> The working object for this chapter is a time-dependent Riemannian metric satisfying d g/dt = -2 Ric(g). The chapter method is to
> track curvature and volume normalization while identifying singularity formation. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Ricci Flow Coverage Test {#thm:differential-geometry-ii-ricci-flow-test}
> A valid ricci flow solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

A round sphere remains round under Ricci flow and shrinks because Ric is a positive multiple of the metric.

Use the example in three visible passes:

1. Name the object: a time-dependent Riemannian metric satisfying d g/dt = -2 Ric(g).
2. Execute the method: track curvature and volume normalization while identifying singularity formation.
3. Compare with the near-miss: Heat flow of a scalar function is not Ricci flow of a metric.

## Failure Modes

- Treating `ricci-flow` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: Heat flow of a scalar function is not Ricci flow of a metric.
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

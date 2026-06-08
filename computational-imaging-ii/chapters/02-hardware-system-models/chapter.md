---
title: Hardware System Models
status: tested
sources:
  - computational-imaging-ii-repo-derived ch.2
kg_deps: []
exports:
  - def:computational-imaging-ii-hardware-system-models
  - thm:computational-imaging-ii-hardware-system-models-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does hardware system models close a documented source-coverage gap in Computational Imaging II?

## Learning Targets

- Identify the source-indexed concept that made this chapter necessary.
- State the mathematical objects and the tests used in this chapter.
- Work one concrete example from setup through verification.
- Explain how this chapter connects to prerequisite Summa books.

## Context

This chapter exists because the source coverage audit found material indexed in
`docs/` or `sources/` that was not yet taught in `summa-mathematica`. The local
remediation target is: Continuation closing artifacts, hardware, task quality, and deep reconstruction gaps.

The chapter uses the clean-room source spine `computational-imaging-ii-repo-derived`. It is a repo-derived
teaching note that summarizes scope and examples without copying restricted
source prose.

## Core Definition

> [!def] Hardware System Models Working Object {#def:computational-imaging-ii-hardware-system-models}
> The working object for this chapter is source trajectory, detector response, calibration parameter, system matrix entry, and uncertainty or drift check. The chapter method is to
> write the hardware-dependent forward model, compute how calibration or geometry changes a measurement row, and test whether drift changes the reconstruction task. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Hardware System Models Coverage Test {#thm:computational-imaging-ii-hardware-system-models-test}
> A valid hardware system models solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

A detector-gain error multiplies one detector channel before reconstruction. The hardware model records the gain parameter, predicts a biased measurement row, and checks whether calibration drift creates a ring or band artifact.

Use the example in three visible passes:

1. Name source, detector, calibration parameter, and affected system row.
2. Perturb the hardware parameter and compute the measurement change.
3. Compare with the near-miss: treating hardware drift as abstract logic syntax instead of an imaging-system error.

## Failure Modes

- Treating `hardware-system-models` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: treating hardware drift as abstract logic syntax instead of an imaging-system error.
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

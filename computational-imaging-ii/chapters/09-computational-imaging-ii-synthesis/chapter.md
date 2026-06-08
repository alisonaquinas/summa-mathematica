---
title: Computational Imaging Ii Synthesis
status: tested
sources:
  - computational-imaging-ii-repo-derived ch.9
kg_deps: []
exports:
  - def:computational-imaging-ii-computational-imaging-ii-synthesis
  - thm:computational-imaging-ii-computational-imaging-ii-synthesis-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does computational imaging ii synthesis close a documented source-coverage gap in Computational Imaging II?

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

> [!def] Computational Imaging Ii Synthesis Working Object {#def:computational-imaging-ii-computational-imaging-ii-synthesis}
> The working object for this chapter is advanced imaging problem, acquisition physics, reconstruction method, workflow boundary, task metric, and risk check. The chapter method is to
> route the problem to hardware, artifact, task-quality, learned reconstruction, workflow, MR, emission, or registration tools; solve a small model case; and state adjacent boundaries. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Computational Imaging Ii Synthesis Coverage Test {#thm:computational-imaging-ii-computational-imaging-ii-synthesis-test}
> A valid computational imaging ii synthesis solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

A deployed reconstruction for low-count PET/MR must route count statistics, k-space or detector physics, learned reconstruction, workflow boundaries, and task metrics separately before making a clinical claim.

Use the example in three visible passes:

1. Name the acquisition physics, reconstruction method, workflow boundary, and task metric.
2. Route each part to the appropriate Computational Imaging II tool.
3. Compare with the near-miss: one impressive image used as evidence for every technical and clinical claim.

## Failure Modes

- Treating `computational-imaging-ii-synthesis` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: one impressive image used as evidence for every technical and clinical claim.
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

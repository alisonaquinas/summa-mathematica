---
title: Surface Classification
status: tested
sources:
  - topology-ii-repo-derived ch.7
kg_deps: []
exports:
  - def:topology-ii-surface-classification
  - thm:topology-ii-surface-classification-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does surface classification close a documented source-coverage gap in Topology II?

## Learning Targets

- Identify the source-indexed concept that made this chapter necessary.
- State the mathematical objects and the tests used in this chapter.
- Work one concrete example from setup through verification.
- Explain how this chapter connects to prerequisite Summa books.

## Context

This chapter exists because the source coverage audit found material indexed in
`docs/` or `sources/` that was not yet taught in `summa-mathematica`. The local
remediation target is: Continuation closing algebraic topology gaps beyond fundamental groups.

The chapter uses the clean-room source spine `topology-ii-repo-derived`. It is a repo-derived
teaching note that summarizes scope and examples without copying restricted
source prose.

## Core Definition

> [!def] Surface Classification Working Object {#def:topology-ii-surface-classification}
> The working object for this chapter is compact connected surfaces classified by orientability, boundary, and Euler characteristic. The chapter method is to
> cut into polygons, identify edge-pairing data, and compute genus or crosscap count. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Surface Classification Coverage Test {#thm:topology-ii-surface-classification-test}
> A valid surface classification solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

A closed orientable genus-g surface has Euler characteristic 2-2g, so a torus has characteristic 0.

Use the example in three visible passes:

1. Name the object: compact connected surfaces classified by orientability, boundary, and Euler characteristic.
2. Execute the method: cut into polygons, identify edge-pairing data, and compute genus or crosscap count.
3. Compare with the near-miss: A planar drawing with a handle hidden by edge identifications cannot be classified by visual inspection alone.

## Failure Modes

- Treating `surface-classification` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: A planar drawing with a handle hidden by edge identifications cannot be classified by visual inspection alone.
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

---
title: Covariance And Contravariance
status: tested
sources:
  - tensor-math-repo-derived ch.4
kg_deps: []
exports:
  - def:tensor-math-covariance-and-contravariance
  - thm:tensor-math-covariance-and-contravariance-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does covariance and contravariance close a documented source-coverage gap in Tensor Math?

## Learning Targets

- Identify the source-indexed concept that made this chapter necessary.
- State the mathematical objects and the tests used in this chapter.
- Work one concrete example from setup through verification.
- Explain how this chapter connects to prerequisite Summa books.

## Context

This chapter exists because the source coverage audit found material indexed in
`docs/` or `sources/` that was not yet taught in `summa-mathematica`. The local
remediation target is: P1 partial family needing explicit tensor notation and multilinear methods.

The chapter uses the clean-room source spine `tensor-math-repo-derived`. It is a repo-derived
teaching note that summarizes scope and examples without copying restricted
source prose.

## Core Definition

> [!def] Covariance And Contravariance Working Object {#def:tensor-math-covariance-and-contravariance}
> The working object for this chapter is multilinear maps, tensor products, index positions, and decompositions. The chapter method is to
> state the variance of each slot, transform bases correctly, and compute contractions or ranks. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Covariance And Contravariance Coverage Test {#thm:tensor-math-covariance-and-contravariance-test}
> A valid covariance and contravariance solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

A (1,1)-tensor transforms with one matrix and one inverse matrix, so its trace remains basis-invariant.

Use the example in three visible passes:

1. Name the object: multilinear maps, tensor products, index positions, and decompositions.
2. Execute the method: state the variance of each slot, transform bases correctly, and compute contractions or ranks.
3. Compare with the near-miss: Treating every indexed array as a tensor ignores transformation laws.

## Failure Modes

- Treating `covariance-and-contravariance` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: Treating every indexed array as a tensor ignores transformation laws.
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

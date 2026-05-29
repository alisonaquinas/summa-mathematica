---
title: Spectral Theorems
status: tested
sources:
  - advanced-linear-algebra-repo-derived ch.6
kg_deps: []
exports:
  - def:advanced-linear-algebra-spectral-theorems
  - thm:advanced-linear-algebra-spectral-theorems-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does spectral theorems close a documented source-coverage gap in Advanced Linear Algebra?

## Learning Targets

- Identify the source-indexed concept that made this chapter necessary.
- State the mathematical objects and the tests used in this chapter.
- Work one concrete example from setup through verification.
- Explain how this chapter connects to prerequisite Summa books.

## Context

This chapter exists because the source coverage audit found material indexed in
`docs/` or `sources/` that was not yet taught in `summa-mathematica`. The local
remediation target is: P1 partial family beyond first linear algebra.

The chapter uses the clean-room source spine `advanced-linear-algebra-repo-derived`. It is a repo-derived
teaching note that summarizes scope and examples without copying restricted
source prose.

## Core Definition

> [!def] Spectral Theorems Working Object {#def:advanced-linear-algebra-spectral-theorems}
> The working object for this chapter is correlations int f(T^n x)g(x)dmu and spectral measures. The chapter method is to
> show correlations factor or identify an obstruction from eigenfunctions. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Spectral Theorems Coverage Test {#thm:advanced-linear-algebra-spectral-theorems-test}
> A valid spectral theorems solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

A Bernoulli shift makes separated cylinder events independent once the shift gap exceeds the cylinder length.

Use the example in three visible passes:

1. Name the object: correlations int f(T^n x)g(x)dmu and spectral measures.
2. Execute the method: show correlations factor or identify an obstruction from eigenfunctions.
3. Compare with the near-miss: Ergodicity alone does not force correlation decay.

## Failure Modes

- Treating `spectral-theorems` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: Ergodicity alone does not force correlation decay.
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

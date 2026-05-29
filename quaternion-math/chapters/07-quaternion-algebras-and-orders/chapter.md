---
title: Quaternion Algebras And Orders
status: tested
sources:
  - quaternion-math-repo-derived ch.7
kg_deps: []
exports:
  - def:quaternion-math-quaternion-algebras-and-orders
  - thm:quaternion-math-quaternion-algebras-and-orders-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does quaternion algebras and orders close a documented source-coverage gap in Quaternion Math?

## Learning Targets

- Identify the source-indexed concept that made this chapter necessary.
- State the mathematical objects and the tests used in this chapter.
- Work one concrete example from setup through verification.
- Explain how this chapter connects to prerequisite Summa books.

## Context

This chapter exists because the source coverage audit found material indexed in
`docs/` or `sources/` that was not yet taught in `summa-mathematica`. The local
remediation target is: P0 missing direct book for quaternion algebra, rotations, analysis, and arithmetic.

The chapter uses the clean-room source spine `quaternion-math-repo-derived`. It is a repo-derived
teaching note that summarizes scope and examples without copying restricted
source prose.

## Core Definition

> [!def] Quaternion Algebras And Orders Working Object {#def:quaternion-math-quaternion-algebras-and-orders}
> The working object for this chapter is quaternions a+bi+cj+dk with norm, conjugation, and noncommutative product. The chapter method is to
> compute products in the i,j,k table, normalize when representing rotations, and track order of multiplication. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Quaternion Algebras And Orders Coverage Test {#thm:quaternion-math-quaternion-algebras-and-orders-test}
> A valid quaternion algebras and orders solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

A unit quaternion q rotates a vector v by q v q^{-1}, embedding v as a pure imaginary quaternion.

Use the example in three visible passes:

1. Name the object: quaternions a+bi+cj+dk with norm, conjugation, and noncommutative product.
2. Execute the method: compute products in the i,j,k table, normalize when representing rotations, and track order of multiplication.
3. Compare with the near-miss: Swapping q v q^{-1} to q^{-1} v q reverses the rotation direction.

## Failure Modes

- Treating `quaternion-algebras-and-orders` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: Swapping q v q^{-1} to q^{-1} v q reverses the rotation direction.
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

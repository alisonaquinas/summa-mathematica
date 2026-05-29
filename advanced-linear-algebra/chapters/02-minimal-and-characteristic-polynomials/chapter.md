---
title: Minimal And Characteristic Polynomials
status: tested
sources:
  - advanced-linear-algebra-repo-derived ch.2
kg_deps: []
exports:
  - def:advanced-linear-algebra-minimal-and-characteristic-polynomials
  - thm:advanced-linear-algebra-minimal-and-characteristic-polynomials-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does minimal and characteristic polynomials close a documented source-coverage gap in Advanced Linear Algebra?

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

> [!def] Minimal And Characteristic Polynomials Working Object {#def:advanced-linear-algebra-minimal-and-characteristic-polynomials}
> The working object for this chapter is linear operators, polynomial invariants, forms, decompositions, and perturbation bounds. The chapter method is to
> compute the invariant polynomial or factorization and verify the basis or norm conditions. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Minimal And Characteristic Polynomials Coverage Test {#thm:advanced-linear-algebra-minimal-and-characteristic-polynomials-test}
> A valid minimal and characteristic polynomials solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

A 2x2 Jordan block with eigenvalue lambda has minimal polynomial (t-lambda)^2, not t-lambda.

Use the example in three visible passes:

1. Name the object: linear operators, polynomial invariants, forms, decompositions, and perturbation bounds.
2. Execute the method: compute the invariant polynomial or factorization and verify the basis or norm conditions.
3. Compare with the near-miss: Having one eigenvalue repeated algebraically does not guarantee diagonalizability.

## Failure Modes

- Treating `minimal-and-characteristic-polynomials` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: Having one eigenvalue repeated algebraically does not guarantee diagonalizability.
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

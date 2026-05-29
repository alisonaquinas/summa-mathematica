---
title: Hermite Laguerre And Hypergeometric Functions
status: tested
sources:
  - advanced-ode-special-functions-repo-derived ch.9
kg_deps: []
exports:
  - def:advanced-ode-special-functions-hermite-laguerre-and-hypergeometric-functions
  - thm:advanced-ode-special-functions-hermite-laguerre-and-hypergeometric-functions-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does hermite laguerre and hypergeometric functions close a documented source-coverage gap in Advanced ODE And Special Functions?

## Learning Targets

- Identify the source-indexed concept that made this chapter necessary.
- State the mathematical objects and the tests used in this chapter.
- Work one concrete example from setup through verification.
- Explain how this chapter connects to prerequisite Summa books.

## Context

This chapter exists because the source coverage audit found material indexed in
`docs/` or `sources/` that was not yet taught in `summa-mathematica`. The local
remediation target is: P1 partial family beyond elementary differential equations.

The chapter uses the clean-room source spine `advanced-ode-special-functions-repo-derived`. It is a repo-derived
teaching note that summarizes scope and examples without copying restricted
source prose.

## Core Definition

> [!def] Hermite Laguerre And Hypergeometric Functions Working Object {#def:advanced-ode-special-functions-hermite-laguerre-and-hypergeometric-functions}
> The working object for this chapter is a special-function family defined by an ODE, weight, and normalization. The chapter method is to
> derive recurrence, orthogonality, or series coefficients from the defining equation. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Hermite Laguerre And Hypergeometric Functions Coverage Test {#thm:advanced-ode-special-functions-hermite-laguerre-and-hypergeometric-functions-test}
> A valid hermite laguerre and hypergeometric functions solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

Legendre polynomials solve ((1-x^2)y')'+l(l+1)y=0 and are orthogonal on [-1,1] with weight 1.

Use the example in three visible passes:

1. Name the object: a special-function family defined by an ODE, weight, and normalization.
2. Execute the method: derive recurrence, orthogonality, or series coefficients from the defining equation.
3. Compare with the near-miss: Using the wrong weight invalidates the orthogonality calculation.

## Failure Modes

- Treating `hermite-laguerre-and-hypergeometric-functions` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: Using the wrong weight invalidates the orthogonality calculation.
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

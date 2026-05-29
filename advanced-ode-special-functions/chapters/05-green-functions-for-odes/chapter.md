---
title: Green Functions For Odes
status: tested
sources:
  - advanced-ode-special-functions-repo-derived ch.5
kg_deps: []
exports:
  - def:advanced-ode-special-functions-green-functions-for-odes
  - thm:advanced-ode-special-functions-green-functions-for-odes-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does green functions for odes close a documented source-coverage gap in Advanced ODE And Special Functions?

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

> [!def] Green Functions For Odes Working Object {#def:advanced-ode-special-functions-green-functions-for-odes}
> The working object for this chapter is an inverse kernel G(x,xi) for a linear differential operator with boundary conditions. The chapter method is to
> solve homogeneous equations on each side of xi and impose continuity plus a jump condition. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Green Functions For Odes Coverage Test {#thm:advanced-ode-special-functions-green-functions-for-odes-test}
> A valid green functions for odes solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

For -u''=f on [0,1] with zero endpoints, G is linear on each side of xi and its derivative jumps by -1.

Use the example in three visible passes:

1. Name the object: an inverse kernel G(x,xi) for a linear differential operator with boundary conditions.
2. Execute the method: solve homogeneous equations on each side of xi and impose continuity plus a jump condition.
3. Compare with the near-miss: A kernel with the wrong jump solves the homogeneous equation but not the forced problem.

## Failure Modes

- Treating `green-functions-for-odes` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: A kernel with the wrong jump solves the homogeneous equation but not the forced problem.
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

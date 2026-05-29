---
title: Sturm Liouville Theory
status: tested
sources:
  - advanced-ode-special-functions-repo-derived ch.4
kg_deps: []
exports:
  - def:advanced-ode-special-functions-sturm-liouville-theory
  - thm:advanced-ode-special-functions-sturm-liouville-theory-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does sturm liouville theory close a documented source-coverage gap in Advanced ODE And Special Functions?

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

> [!def] Sturm Liouville Theory Working Object {#def:advanced-ode-special-functions-sturm-liouville-theory}
> The working object for this chapter is a second-order linear ODE with separated boundary conditions. The chapter method is to
> compare zeros or solve the eigenvalue boundary problem. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Sturm Liouville Theory Coverage Test {#thm:advanced-ode-special-functions-sturm-liouville-theory-test}
> A valid sturm liouville theory solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

For -y''=lambda y on [0,pi] with y(0)=y(pi)=0, eigenfunctions sin(nx) occur at lambda=n^2.

Use the example in three visible passes:

1. Name the object: a second-order linear ODE with separated boundary conditions.
2. Execute the method: compare zeros or solve the eigenvalue boundary problem.
3. Compare with the near-miss: Changing to Neumann boundary conditions changes the spectrum and cannot reuse the same answer.

## Failure Modes

- Treating `sturm-liouville-theory` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: Changing to Neumann boundary conditions changes the spectrum and cannot reuse the same answer.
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

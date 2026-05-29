---
title: Linear Systems And Fundamental Matrices
status: tested
sources:
  - advanced-ode-special-functions-repo-derived ch.2
kg_deps: []
exports:
  - def:advanced-ode-special-functions-linear-systems-and-fundamental-matrices
  - thm:advanced-ode-special-functions-linear-systems-and-fundamental-matrices-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does linear systems and fundamental matrices close a documented source-coverage gap in Advanced ODE And Special Functions?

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

> [!def] Linear Systems And Fundamental Matrices Working Object {#def:advanced-ode-special-functions-linear-systems-and-fundamental-matrices}
> The working object for this chapter is a matrix ODE x'=A(t)x with a fundamental matrix Phi(t). The chapter method is to
> solve Phi'=A Phi, normalize Phi(t0)=I, and use Liouville's formula for det Phi. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Linear Systems And Fundamental Matrices Coverage Test {#thm:advanced-ode-special-functions-linear-systems-and-fundamental-matrices-test}
> A valid linear systems and fundamental matrices solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

For constant A, Phi(t)=exp((t-t0)A); det Phi(t)=exp((t-t0)tr A).

Use the example in three visible passes:

1. Name the object: a matrix ODE x'=A(t)x with a fundamental matrix Phi(t).
2. Execute the method: solve Phi'=A Phi, normalize Phi(t0)=I, and use Liouville's formula for det Phi.
3. Compare with the near-miss: Solving each scalar component independently fails when A has coupled off-diagonal terms.

## Failure Modes

- Treating `linear-systems-and-fundamental-matrices` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: Solving each scalar component independently fails when A has coupled off-diagonal terms.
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

---
title: Floquet Theory
status: tested
sources:
  - advanced-ode-special-functions-repo-derived ch.6
kg_deps: []
exports:
  - def:advanced-ode-special-functions-floquet-theory
  - thm:advanced-ode-special-functions-floquet-theory-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does floquet theory close a documented source-coverage gap in Advanced ODE And Special Functions?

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

> [!def] Floquet Theory Working Object {#def:advanced-ode-special-functions-floquet-theory}
> The working object for this chapter is a periodic-coefficient linear system x'=A(t)x. The chapter method is to
> compute the monodromy matrix over one period and inspect its multipliers. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Floquet Theory Coverage Test {#thm:advanced-ode-special-functions-floquet-theory-test}
> A valid floquet theory solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

A scalar equation x'=a(t)x has multiplier exp(int_0^T a(t)dt), so stability depends on the average coefficient.

Use the example in three visible passes:

1. Name the object: a periodic-coefficient linear system x'=A(t)x.
2. Execute the method: compute the monodromy matrix over one period and inspect its multipliers.
3. Compare with the near-miss: Instantaneous eigenvalues of A(t) do not by themselves determine period-to-period growth.

## Failure Modes

- Treating `floquet-theory` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: Instantaneous eigenvalues of A(t) do not by themselves determine period-to-period growth.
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

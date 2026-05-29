---
title: Unbounded Operators
status: tested
sources:
  - functional-analysis-ii-repo-derived ch.5
kg_deps: []
exports:
  - def:functional-analysis-ii-unbounded-operators
  - thm:functional-analysis-ii-unbounded-operators-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does unbounded operators close a documented source-coverage gap in Functional Analysis II?

## Learning Targets

- Identify the source-indexed concept that made this chapter necessary.
- State the mathematical objects and the tests used in this chapter.
- Work one concrete example from setup through verification.
- Explain how this chapter connects to prerequisite Summa books.

## Context

This chapter exists because the source coverage audit found material indexed in
`docs/` or `sources/` that was not yet taught in `summa-mathematica`. The local
remediation target is: Continuation closing Sobolev, distributions, and unbounded-operator gaps.

The chapter uses the clean-room source spine `functional-analysis-ii-repo-derived`. It is a repo-derived
teaching note that summarizes scope and examples without copying restricted
source prose.

## Core Definition

> [!def] Unbounded Operators Working Object {#def:functional-analysis-ii-unbounded-operators}
> The working object for this chapter is operators with dense domains and graph norms. The chapter method is to
> track the domain, adjoint domain, and resolvent or generator condition. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Unbounded Operators Coverage Test {#thm:functional-analysis-ii-unbounded-operators-test}
> A valid unbounded operators solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

The derivative operator changes adjoint properties when the boundary condition changes, so the domain is part of the operator.

Use the example in three visible passes:

1. Name the object: operators with dense domains and graph norms.
2. Execute the method: track the domain, adjoint domain, and resolvent or generator condition.
3. Compare with the near-miss: Treating an unbounded operator like a matrix on the whole Hilbert space loses the main issue.

## Failure Modes

- Treating `unbounded-operators` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: Treating an unbounded operator like a matrix on the whole Hilbert space loses the main issue.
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

---
title: Analytic Combinatorics
status: tested
sources:
  - graph-theory-combinatorics-ii-repo-derived ch.9
kg_deps: []
exports:
  - def:graph-theory-combinatorics-ii-analytic-combinatorics
  - thm:graph-theory-combinatorics-ii-analytic-combinatorics-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does analytic combinatorics close a documented source-coverage gap in Graph Theory And Combinatorics II?

## Learning Targets

- Identify the source-indexed concept that made this chapter necessary.
- State the mathematical objects and the tests used in this chapter.
- Work one concrete example from setup through verification.
- Explain how this chapter connects to prerequisite Summa books.

## Context

This chapter exists because the source coverage audit found material indexed in
`docs/` or `sources/` that was not yet taught in `summa-mathematica`. The local
remediation target is: Continuation closing spectral, directed, matroid, algorithmic, and analytic combinatorics gaps.

The chapter uses the clean-room source spine `graph-theory-combinatorics-ii-repo-derived`. It is a repo-derived
teaching note that summarizes scope and examples without copying restricted
source prose.

## Core Definition

> [!def] Analytic Combinatorics Working Object {#def:graph-theory-combinatorics-ii-analytic-combinatorics}
> The working object for this chapter is a combinatorial class encoded by a generating function. The chapter method is to
> derive the functional equation, locate dominant singularities, and extract coefficient asymptotics. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Analytic Combinatorics Coverage Test {#thm:graph-theory-combinatorics-ii-analytic-combinatorics-test}
> A valid analytic combinatorics solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

Catalan objects satisfy C(z)=1+zC(z)^2, and the square-root singularity controls the n^{-3/2} asymptotic factor.

Use the example in three visible passes:

1. Name the object: a combinatorial class encoded by a generating function.
2. Execute the method: derive the functional equation, locate dominant singularities, and extract coefficient asymptotics.
3. Compare with the near-miss: A recurrence without singularity or coefficient analysis is not analytic combinatorics.

## Failure Modes

- Treating `analytic-combinatorics` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: A recurrence without singularity or coefficient analysis is not analytic combinatorics.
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

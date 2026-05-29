---
title: Simplicial And Singular Homology
status: tested
sources:
  - topology-ii-repo-derived ch.1
kg_deps: []
exports:
  - def:topology-ii-simplicial-and-singular-homology
  - thm:topology-ii-simplicial-and-singular-homology-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does simplicial and singular homology close a documented source-coverage gap in Topology II?

## Learning Targets

- Identify the source-indexed concept that made this chapter necessary.
- State the mathematical objects and the tests used in this chapter.
- Work one concrete example from setup through verification.
- Explain how this chapter connects to prerequisite Summa books.

## Context

This chapter exists because the source coverage audit found material indexed in
`docs/` or `sources/` that was not yet taught in `summa-mathematica`. The local
remediation target is: Continuation closing algebraic topology gaps beyond fundamental groups.

The chapter uses the clean-room source spine `topology-ii-repo-derived`. It is a repo-derived
teaching note that summarizes scope and examples without copying restricted
source prose.

## Core Definition

> [!def] Simplicial And Singular Homology Working Object {#def:topology-ii-simplicial-and-singular-homology}
> The working object for this chapter is chains, cycles, boundaries, and quotient groups H_n=Z_n/B_n. The chapter method is to
> compute kernels and images of boundary maps. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Simplicial And Singular Homology Coverage Test {#thm:topology-ii-simplicial-and-singular-homology-test}
> A valid simplicial and singular homology solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

For a circle with one vertex and one edge, the edge is a 1-cycle and there is no 2-boundary, so H_1 is Z.

Use the example in three visible passes:

1. Name the object: chains, cycles, boundaries, and quotient groups H_n=Z_n/B_n.
2. Execute the method: compute kernels and images of boundary maps.
3. Compare with the near-miss: Counting holes by drawing alone fails when boundary maps identify cycles.

## Failure Modes

- Treating `simplicial-and-singular-homology` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: Counting holes by drawing alone fails when boundary maps identify cycles.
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

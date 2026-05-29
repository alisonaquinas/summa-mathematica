---
title: Chance Constrained Optimization
status: tested
sources:
  - convex-optimization-ii-repo-derived ch.9
kg_deps: []
exports:
  - def:convex-optimization-ii-chance-constrained-optimization
  - thm:convex-optimization-ii-chance-constrained-optimization-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does chance constrained optimization close a documented source-coverage gap in Convex Optimization II?

## Learning Targets

- Identify the source-indexed concept that made this chapter necessary.
- State the mathematical objects and the tests used in this chapter.
- Work one concrete example from setup through verification.
- Explain how this chapter connects to prerequisite Summa books.

## Context

This chapter exists because the source coverage audit found material indexed in
`docs/` or `sources/` that was not yet taught in `summa-mathematica`. The local
remediation target is: Continuation closing conic, monotone, VI, and robust optimization gaps.

The chapter uses the clean-room source spine `convex-optimization-ii-repo-derived`. It is a repo-derived
teaching note that summarizes scope and examples without copying restricted
source prose.

## Core Definition

> [!def] Chance Constrained Optimization Working Object {#def:convex-optimization-ii-chance-constrained-optimization}
> The working object for this chapter is cone constraints, uncertainty sets, or variational inequality maps. The chapter method is to
> write primal feasibility, dual cone conditions, and KKT or probability constraints. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Chance Constrained Optimization Coverage Test {#thm:convex-optimization-ii-chance-constrained-optimization-test}
> A valid chance constrained optimization solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

An SDP constraint X positive semidefinite means v^T X v >= 0 for every vector v; a 2x2 case reduces to nonnegative diagonal entries and determinant.

Use the example in three visible passes:

1. Name the object: cone constraints, uncertainty sets, or variational inequality maps.
2. Execute the method: write primal feasibility, dual cone conditions, and KKT or probability constraints.
3. Compare with the near-miss: Elementwise nonnegative entries do not imply a matrix is positive semidefinite.

## Failure Modes

- Treating `chance-constrained-optimization` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: Elementwise nonnegative entries do not imply a matrix is positive semidefinite.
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

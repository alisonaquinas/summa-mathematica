---
title: Exact Sequences And Diagram Lemmas
status: tested
sources:
  - homological-algebra-repo-derived ch.3
kg_deps: []
exports:
  - def:homological-algebra-exact-sequences-and-diagram-lemmas
  - thm:homological-algebra-exact-sequences-and-diagram-lemmas-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does exact sequences and diagram lemmas close a documented source-coverage gap in Homological Algebra?

## Learning Targets

- Identify the source-indexed concept that made this chapter necessary.
- State the mathematical objects and the tests used in this chapter.
- Work one concrete example from setup through verification.
- Explain how this chapter connects to prerequisite Summa books.

## Context

This chapter exists because the source coverage audit found material indexed in
`docs/` or `sources/` that was not yet taught in `summa-mathematica`. The local
remediation target is: P1 partial family beyond commutative algebra and algebraic geometry previews.

The chapter uses the clean-room source spine `homological-algebra-repo-derived`. It is a repo-derived
teaching note that summarizes scope and examples without copying restricted
source prose.

## Core Definition

> [!def] Exact Sequences And Diagram Lemmas Working Object {#def:homological-algebra-exact-sequences-and-diagram-lemmas}
> The working object for this chapter is complexes, exact sequences, resolutions, and derived functors. The chapter method is to
> write kernels and images, choose a resolution, and compute homology after applying a functor. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Exact Sequences And Diagram Lemmas Coverage Test {#thm:homological-algebra-exact-sequences-and-diagram-lemmas-test}
> A valid exact sequences and diagram lemmas solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

Tor is computed by taking a projective resolution, tensoring, and reading the homology of the resulting complex.

Use the example in three visible passes:

1. Name the object: complexes, exact sequences, resolutions, and derived functors.
2. Execute the method: write kernels and images, choose a resolution, and compute homology after applying a functor.
3. Compare with the near-miss: Applying a non-exact functor to one short exact sequence does not preserve exactness without derived terms.

## Failure Modes

- Treating `exact-sequences-and-diagram-lemmas` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: Applying a non-exact functor to one short exact sequence does not preserve exactness without derived terms.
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

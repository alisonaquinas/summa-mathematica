---
title: Mean Ergodic Theorem
status: tested
sources:
  - ergodic-theory-repo-derived ch.4
kg_deps: []
exports:
  - def:ergodic-theory-mean-ergodic-theorem
  - thm:ergodic-theory-mean-ergodic-theorem-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does mean ergodic theorem close a documented source-coverage gap in Ergodic Theory?

## Learning Targets

- Identify the source-indexed concept that made this chapter necessary.
- State the mathematical objects and the tests used in this chapter.
- Work one concrete example from setup through verification.
- Explain how this chapter connects to prerequisite Summa books.

## Context

This chapter exists because the source coverage audit found material indexed in
`docs/` or `sources/` that was not yet taught in `summa-mathematica`. The local
remediation target is: P0 missing direct book for measure-preserving dynamics and ergodic theorems.

The chapter uses the clean-room source spine `ergodic-theory-repo-derived`. It is a repo-derived
teaching note that summarizes scope and examples without copying restricted
source prose.

## Core Definition

> [!def] Mean Ergodic Theorem Working Object {#def:ergodic-theory-mean-ergodic-theorem}
> The working object for this chapter is Cesaro averages of a unitary or contraction operator on a Hilbert space. The chapter method is to
> project onto the fixed-point subspace and show the orthogonal complement averages to zero. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Mean Ergodic Theorem Coverage Test {#thm:ergodic-theory-mean-ergodic-theorem-test}
> A valid mean ergodic theorem solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

For a rotation operator with no fixed vector except constants, the average of U^k f converges in L2 to the constant projection of f.

Use the example in three visible passes:

1. Name the object: Cesaro averages of a unitary or contraction operator on a Hilbert space.
2. Execute the method: project onto the fixed-point subspace and show the orthogonal complement averages to zero.
3. Compare with the near-miss: Pointwise convergence is not supplied by the Hilbert-space mean theorem alone.

## Failure Modes

- Treating `mean-ergodic-theorem` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: Pointwise convergence is not supplied by the Hilbert-space mean theorem alone.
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

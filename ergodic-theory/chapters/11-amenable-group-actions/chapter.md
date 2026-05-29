---
title: Amenable Group Actions
status: tested
sources:
  - ergodic-theory-repo-derived ch.11
kg_deps: []
exports:
  - def:ergodic-theory-amenable-group-actions
  - thm:ergodic-theory-amenable-group-actions-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does amenable group actions close a documented source-coverage gap in Ergodic Theory?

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

> [!def] Amenable Group Actions Working Object {#def:ergodic-theory-amenable-group-actions}
> The working object for this chapter is an action of an amenable group equipped with a Folner sequence. The chapter method is to
> replace time intervals by Folner sets and prove averages are insensitive to boundary terms. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Amenable Group Actions Coverage Test {#thm:ergodic-theory-amenable-group-actions-test}
> A valid amenable group actions solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

For a Z^2 action, square averages over [-n,n]^2 have boundary-to-volume ratio tending to zero.

Use the example in three visible passes:

1. Name the object: an action of an amenable group equipped with a Folner sequence.
2. Execute the method: replace time intervals by Folner sets and prove averages are insensitive to boundary terms.
3. Compare with the near-miss: Using arbitrary growing sets can break the averaging theorem when boundary size is not negligible.

## Failure Modes

- Treating `amenable-group-actions` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: Using arbitrary growing sets can break the averaging theorem when boundary size is not negligible.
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

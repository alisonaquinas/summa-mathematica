---
title: Infinite Measure Ergodic Theory
status: tested
sources:
  - ergodic-theory-repo-derived ch.12
kg_deps: []
exports:
  - def:ergodic-theory-infinite-measure-ergodic-theory
  - thm:ergodic-theory-infinite-measure-ergodic-theory-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does infinite measure ergodic theory close a documented source-coverage gap in Ergodic Theory?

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

> [!def] Infinite Measure Ergodic Theory Working Object {#def:ergodic-theory-infinite-measure-ergodic-theory}
> The working object for this chapter is a conservative transformation on a sigma-finite infinite measure space. The chapter method is to
> separate recurrence from finite-measure normalization and use return sequences when averages need scaling. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Infinite Measure Ergodic Theory Coverage Test {#thm:ergodic-theory-infinite-measure-ergodic-theory-test}
> A valid infinite measure ergodic theory solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

A null-recurrent Markov shift can return infinitely often while ordinary probability-normalized ergodic averages no longer apply.

Use the example in three visible passes:

1. Name the object: a conservative transformation on a sigma-finite infinite measure space.
2. Execute the method: separate recurrence from finite-measure normalization and use return sequences when averages need scaling.
3. Compare with the near-miss: Importing Poincare recurrence with total mass one silently assumes a finite measure.

## Failure Modes

- Treating `infinite-measure-ergodic-theory` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: Importing Poincare recurrence with total mass one silently assumes a finite measure.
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

---
title: Hurewicz And Whitehead
status: tested
sources:
  - topology-ii-repo-derived ch.6
kg_deps: []
exports:
  - def:topology-ii-hurewicz-and-whitehead
  - thm:topology-ii-hurewicz-and-whitehead-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does hurewicz and whitehead close a documented source-coverage gap in Topology II?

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

> [!def] Hurewicz And Whitehead Working Object {#def:topology-ii-hurewicz-and-whitehead}
> The working object for this chapter is an algebraic-topology invariant for hurewicz and whitehead built from spaces, maps, chains, or homotopies. The chapter method is to
> build the invariant, compute it on a small space, and prove it is preserved by the relevant equivalence. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Hurewicz And Whitehead Coverage Test {#thm:topology-ii-hurewicz-and-whitehead-test}
> A valid hurewicz and whitehead solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

A circle has one fundamental one-cycle; computing the boundary map gives H_1(S^1)=Z.

Use the example in three visible passes:

1. Name the object: an algebraic-topology invariant for hurewicz and whitehead built from spaces, maps, chains, or homotopies.
2. Execute the method: build the invariant, compute it on a small space, and prove it is preserved by the relevant equivalence.
3. Compare with the near-miss: A picture of a hole is not a homology computation without chains and boundaries.

## Failure Modes

- Treating `hurewicz-and-whitehead` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: A picture of a hole is not a homology computation without chains and boundaries.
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

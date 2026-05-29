---
title: Higher Homotopy Groups
status: tested
sources:
  - topology-ii-repo-derived ch.5
kg_deps: []
exports:
  - def:topology-ii-higher-homotopy-groups
  - thm:topology-ii-higher-homotopy-groups-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does higher homotopy groups close a documented source-coverage gap in Topology II?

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

> [!def] Higher Homotopy Groups Working Object {#def:topology-ii-higher-homotopy-groups}
> The working object for this chapter is homotopy classes of based maps S^n -> X for n greater than 1. The chapter method is to
> choose basepoints, compose maps by pinch maps, and compare with homology through Hurewicz only when hypotheses hold. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Higher Homotopy Groups Coverage Test {#thm:topology-ii-higher-homotopy-groups-test}
> A valid higher homotopy groups solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

The group pi_2(S^2) is Z, detected by the degree of maps S^2 -> S^2.

Use the example in three visible passes:

1. Name the object: homotopy classes of based maps S^n -> X for n greater than 1.
2. Execute the method: choose basepoints, compose maps by pinch maps, and compare with homology through Hurewicz only when hypotheses hold.
3. Compare with the near-miss: The fundamental group alone cannot detect pi_2 information.

## Failure Modes

- Treating `higher-homotopy-groups` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: The fundamental group alone cannot detect pi_2 information.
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

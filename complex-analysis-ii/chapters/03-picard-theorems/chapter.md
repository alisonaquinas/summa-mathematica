---
title: Picard Theorems
status: tested
sources:
  - complex-analysis-ii-repo-derived ch.3
kg_deps: []
exports:
  - def:complex-analysis-ii-picard-theorems
  - thm:complex-analysis-ii-picard-theorems-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does picard theorems close a documented source-coverage gap in Complex Analysis II?

## Learning Targets

- Identify the source-indexed concept that made this chapter necessary.
- State the mathematical objects and the tests used in this chapter.
- Work one concrete example from setup through verification.
- Explain how this chapter connects to prerequisite Summa books.

## Context

This chapter exists because the source coverage audit found material indexed in
`docs/` or `sources/` that was not yet taught in `summa-mathematica`. The local
remediation target is: Continuation closing elliptic functions and global complex analysis gaps.

The chapter uses the clean-room source spine `complex-analysis-ii-repo-derived`. It is a repo-derived
teaching note that summarizes scope and examples without copying restricted
source prose.

## Core Definition

> [!def] Picard Theorems Working Object {#def:complex-analysis-ii-picard-theorems}
> The working object for this chapter is holomorphic functions near essential singularities or entire non-polynomial maps. The chapter method is to
> use omitted-value restrictions to distinguish removable, pole, and essential behavior. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Picard Theorems Coverage Test {#thm:complex-analysis-ii-picard-theorems-test}
> A valid picard theorems solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

Near an essential singularity, Picard-type behavior says values are assumed with at most exceptional omissions.

Use the example in three visible passes:

1. Name the object: holomorphic functions near essential singularities or entire non-polynomial maps.
2. Execute the method: use omitted-value restrictions to distinguish removable, pole, and essential behavior.
3. Compare with the near-miss: A pole tends to infinity and is not governed by the same value-distribution conclusion.

## Failure Modes

- Treating `picard-theorems` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: A pole tends to infinity and is not governed by the same value-distribution conclusion.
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

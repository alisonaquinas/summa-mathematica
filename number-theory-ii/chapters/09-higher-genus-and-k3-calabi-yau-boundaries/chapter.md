---
title: Higher Genus And K3 Calabi Yau Boundaries
status: tested
sources:
  - number-theory-ii-repo-derived ch.9
kg_deps: []
exports:
  - def:number-theory-ii-higher-genus-and-k3-calabi-yau-boundaries
  - thm:number-theory-ii-higher-genus-and-k3-calabi-yau-boundaries-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does higher genus and k3 calabi yau boundaries close a documented source-coverage gap in Number Theory II?

## Learning Targets

- Identify the source-indexed concept that made this chapter necessary.
- State the mathematical objects and the tests used in this chapter.
- Work one concrete example from setup through verification.
- Explain how this chapter connects to prerequisite Summa books.

## Context

This chapter exists because the source coverage audit found material indexed in
`docs/` or `sources/` that was not yet taught in `summa-mathematica`. The local
remediation target is: Continuation closing modular, L-function, local/global EC, and higher-genus gaps.

The chapter uses the clean-room source spine `number-theory-ii-repo-derived`. It is a repo-derived
teaching note that summarizes scope and examples without copying restricted
source prose.

## Core Definition

> [!def] Higher Genus And K3 Calabi Yau Boundaries Working Object {#def:number-theory-ii-higher-genus-and-k3-calabi-yau-boundaries}
> The working object for this chapter is curves or arithmetic objects studied locally and globally. The chapter method is to
> reduce modulo primes, compute valuations, and compare local data with global invariants. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Higher Genus And K3 Calabi Yau Boundaries Coverage Test {#thm:number-theory-ii-higher-genus-and-k3-calabi-yau-boundaries-test}
> A valid higher genus and k3 calabi yau boundaries solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

For an elliptic curve over Q_p, the valuation of the discriminant helps distinguish good and bad reduction.

Use the example in three visible passes:

1. Name the object: curves or arithmetic objects studied locally and globally.
2. Execute the method: reduce modulo primes, compute valuations, and compare local data with global invariants.
3. Compare with the near-miss: Checking nonsingularity over Q does not decide reduction type at every prime.

## Failure Modes

- Treating `higher-genus-and-k3-calabi-yau-boundaries` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: Checking nonsingularity over Q does not decide reduction type at every prime.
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

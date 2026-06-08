---
title: Cryptographic Computation Boundaries
status: tested
sources:
  - seminumerical-algorithms-repo-derived ch.7
kg_deps: []
exports:
  - def:seminumerical-algorithms-cryptographic-computation-boundaries
  - thm:seminumerical-algorithms-cryptographic-computation-boundaries-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does cryptographic computation boundaries close a documented source-coverage gap in Seminumerical Algorithms?

## Learning Targets

- Identify the source-indexed concept that made this chapter necessary.
- State the mathematical objects and the tests used in this chapter.
- Work one concrete example from setup through verification.
- Explain how this chapter connects to prerequisite Summa books.

## Context

This chapter exists because the source coverage audit found material indexed in
`docs/` or `sources/` that was not yet taught in `summa-mathematica`. The local
remediation target is: Continuation closing TAOCP Vol. 2 source-present boundary gap.

The chapter uses the clean-room source spine `seminumerical-algorithms-repo-derived`. It is a repo-derived
teaching note that summarizes scope and examples without copying restricted
source prose.

## Core Definition

> [!def] Cryptographic Computation Boundaries Working Object {#def:seminumerical-algorithms-cryptographic-computation-boundaries}
> The working object for this chapter is a numerical representation, recurrence, arithmetic algorithm, or statistical test. The chapter method is to
> state the recurrence or operation count, then test period, error, or residue behavior. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Cryptographic Computation Boundaries Coverage Test {#thm:seminumerical-algorithms-cryptographic-computation-boundaries-test}
> A valid cryptographic computation boundaries solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

A 32-bit toy modulus and non-constant-time implementation fail the crypto boundary check even when the arithmetic runs.

Use the example in three visible passes:

1. Name the object: a computational routine at the boundary between toy arithmetic and cryptographic use.
2. Execute the method: check parameter size, side-channel assumptions, and whether the routine is only illustrative.
3. Compare with the near-miss: Correct toy arithmetic is not evidence of cryptographic security.

## Failure Modes

- Treating `cryptographic-computation-boundaries` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: A sequence that looks irregular in ten samples may still have a short period.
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

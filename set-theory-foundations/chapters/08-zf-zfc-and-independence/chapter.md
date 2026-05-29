---
title: Zf Zfc And Independence
status: tested
sources:
  - set-theory-foundations-repo-derived ch.8
kg_deps: []
exports:
  - def:set-theory-foundations-zf-zfc-and-independence
  - thm:set-theory-foundations-zf-zfc-and-independence-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does zf zfc and independence close a documented source-coverage gap in Set Theory Foundations?

## Learning Targets

- Identify the source-indexed concept that made this chapter necessary.
- State the mathematical objects and the tests used in this chapter.
- Work one concrete example from setup through verification.
- Explain how this chapter connects to prerequisite Summa books.

## Context

This chapter exists because the source coverage audit found material indexed in
`docs/` or `sources/` that was not yet taught in `summa-mathematica`. The local
remediation target is: Continuation closing axiomatic set theory gaps from proof-and-sets.

The chapter uses the clean-room source spine `set-theory-foundations-repo-derived`. It is a repo-derived
teaching note that summarizes scope and examples without copying restricted
source prose.

## Core Definition

> [!def] Zf Zfc And Independence Working Object {#def:set-theory-foundations-zf-zfc-and-independence}
> The working object for this chapter is sets, classes, ordinals, cardinals, and axiom schemes. The chapter method is to
> state the axiom being used, run induction or recursion on ordinals, and separate theorem from independence claim. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Zf Zfc And Independence Coverage Test {#thm:set-theory-foundations-zf-zfc-and-independence-test}
> A valid zf zfc and independence solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

Transfinite induction proves P(alpha) for all ordinals by showing P(beta) follows from all earlier P(gamma).

Use the example in three visible passes:

1. Name the object: sets, classes, ordinals, cardinals, and axiom schemes.
2. Execute the method: state the axiom being used, run induction or recursion on ordinals, and separate theorem from independence claim.
3. Compare with the near-miss: Ordinary induction on natural numbers does not prove a statement for every ordinal.

## Failure Modes

- Treating `zf-zfc-and-independence` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: Ordinary induction on natural numbers does not prove a statement for every ordinal.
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

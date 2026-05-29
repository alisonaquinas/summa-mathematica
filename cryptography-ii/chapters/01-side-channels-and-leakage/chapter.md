---
title: Side Channels And Leakage
status: tested
sources:
  - cryptography-ii-repo-derived ch.1
kg_deps: []
exports:
  - def:cryptography-ii-side-channels-and-leakage
  - thm:cryptography-ii-side-channels-and-leakage-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does side channels and leakage close a documented source-coverage gap in Cryptography II?

## Learning Targets

- Identify the source-indexed concept that made this chapter necessary.
- State the mathematical objects and the tests used in this chapter.
- Work one concrete example from setup through verification.
- Explain how this chapter connects to prerequisite Summa books.

## Context

This chapter exists because the source coverage audit found material indexed in
`docs/` or `sources/` that was not yet taught in `summa-mathematica`. The local
remediation target is: Continuation closing side-channel, ZK, interactive proof, and PQC gaps.

The chapter uses the clean-room source spine `cryptography-ii-repo-derived`. It is a repo-derived
teaching note that summarizes scope and examples without copying restricted
source prose.

## Core Definition

> [!def] Side Channels And Leakage Working Object {#def:cryptography-ii-side-channels-and-leakage}
> The working object for this chapter is secret-dependent timing, power, cache, or fault leakage. The chapter method is to
> state the leakage model and remove secret-dependent branches or memory access. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Side Channels And Leakage Coverage Test {#thm:cryptography-ii-side-channels-and-leakage-test}
> A valid side channels and leakage solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

A table lookup indexed by a secret key byte can leak through cache timing; a constant-time implementation avoids secret-indexed loads.

Use the example in three visible passes:

1. Name the object: secret-dependent timing, power, cache, or fault leakage.
2. Execute the method: state the leakage model and remove secret-dependent branches or memory access.
3. Compare with the near-miss: Passing functional tests says nothing about side-channel leakage.

## Failure Modes

- Treating `side-channels-and-leakage` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: Passing functional tests says nothing about side-channel leakage.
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

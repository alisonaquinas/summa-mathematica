---
title: Commitments And Sigma Protocols
status: tested
sources:
  - cryptography-ii-repo-derived ch.5
kg_deps: []
exports:
  - def:cryptography-ii-commitments-and-sigma-protocols
  - thm:cryptography-ii-commitments-and-sigma-protocols-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does commitments and sigma protocols close a documented source-coverage gap in Cryptography II?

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

> [!def] Commitments And Sigma Protocols Working Object {#def:cryptography-ii-commitments-and-sigma-protocols}
> The working object for this chapter is prover, verifier, transcript, and completeness/soundness/zero-knowledge claims. The chapter method is to
> write the message flow and prove simulation or extraction. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Commitments And Sigma Protocols Coverage Test {#thm:cryptography-ii-commitments-and-sigma-protocols-test}
> A valid commitments and sigma protocols solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

In Schnorr identification, the prover commits R=g^r, answers z=r+cx, and the verifier checks g^z=R y^c.

Use the example in three visible passes:

1. Name the object: prover, verifier, transcript, and completeness/soundness/zero-knowledge claims.
2. Execute the method: write the message flow and prove simulation or extraction.
3. Compare with the near-miss: Hiding the witness informally is not a zero-knowledge proof without a simulator argument.

## Failure Modes

- Treating `commitments-and-sigma-protocols` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: Hiding the witness informally is not a zero-knowledge proof without a simulator argument.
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

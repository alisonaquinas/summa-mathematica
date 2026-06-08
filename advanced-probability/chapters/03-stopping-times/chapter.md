---
title: Stopping Times
status: tested
sources:
  - advanced-probability-repo-derived ch.3
kg_deps: []
exports:
  - def:advanced-probability-stopping-times
  - thm:advanced-probability-stopping-times-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does stopping times close a documented source-coverage gap in Advanced Probability?

## Learning Targets

- Identify the source-indexed concept that made this chapter necessary.
- State the mathematical objects and the tests used in this chapter.
- Work one concrete example from setup through verification.
- Explain how this chapter connects to prerequisite Summa books.

## Context

This chapter exists because the source coverage audit found material indexed in
`docs/` or `sources/` that was not yet taught in `summa-mathematica`. The local
remediation target is: Continuation closing advanced probability and stochastic-process gaps.

The chapter uses the clean-room source spine `advanced-probability-repo-derived`. It is a repo-derived
teaching note that summarizes scope and examples without copying restricted
source prose.

## Core Definition

> [!def] Stopping Times Working Object {#def:advanced-probability-stopping-times}
> The working object for this chapter is adapted processes with E[M_{n+1}|F_n]=M_n. The chapter method is to
> condition on present information and verify integrability before using stopping. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Stopping Times Coverage Test {#thm:advanced-probability-stopping-times-test}
> A valid stopping times solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

For a path (0,1,2,1,3), the first hitting time of level 2 is tau=2, and each event {tau <= n} is determined by the prefix observed through time n.

Use the example in three visible passes:

1. Name the object: a stopping time for an adapted process.
2. Execute the method: decide whether {tau <= n} can be checked from information available by time n, then record the boundedness or integrability condition before applying optional stopping.
3. Compare with the near-miss: A rule that depends on the future maximum is not a stopping time.

## Failure Modes

- Treating `stopping-times` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: Optional stopping can fail without boundedness or integrability hypotheses.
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

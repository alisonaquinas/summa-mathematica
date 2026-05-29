---
title: Brownian Motion
status: tested
sources:
  - advanced-probability-repo-derived ch.4
kg_deps: []
exports:
  - def:advanced-probability-brownian-motion
  - thm:advanced-probability-brownian-motion-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does brownian motion close a documented source-coverage gap in Advanced Probability?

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

> [!def] Brownian Motion Working Object {#def:advanced-probability-brownian-motion}
> The working object for this chapter is a continuous process with independent Gaussian increments. The chapter method is to
> check increment variance, independence, and filtration adaptation. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Brownian Motion Coverage Test {#thm:advanced-probability-brownian-motion-test}
> A valid brownian motion solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

Brownian scaling gives B_t-B_s distributed as N(0,t-s), so Var(B_4-B_1)=3.

Use the example in three visible passes:

1. Name the object: a continuous process with independent Gaussian increments.
2. Execute the method: check increment variance, independence, and filtration adaptation.
3. Compare with the near-miss: Continuous sample paths alone do not imply Brownian motion.

## Failure Modes

- Treating `brownian-motion` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: Continuous sample paths alone do not imply Brownian motion.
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

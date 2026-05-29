---
title: Sdes And Fokker Planck
status: tested
sources:
  - advanced-probability-repo-derived ch.8
kg_deps: []
exports:
  - def:advanced-probability-sdes-and-fokker-planck
  - thm:advanced-probability-sdes-and-fokker-planck-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does sdes and fokker planck close a documented source-coverage gap in Advanced Probability?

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

> [!def] Sdes And Fokker Planck Working Object {#def:advanced-probability-sdes-and-fokker-planck}
> The working object for this chapter is the density evolution associated with an SDE. The chapter method is to
> convert drift and diffusion into the forward Kolmogorov equation. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Sdes And Fokker Planck Coverage Test {#thm:advanced-probability-sdes-and-fokker-planck-test}
> A valid sdes and fokker planck solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

For dX=mu dt+sigma dB, the density solves p_t=-mu p_x+(sigma^2/2)p_xx.

Use the example in three visible passes:

1. Name the object: the density evolution associated with an SDE.
2. Execute the method: convert drift and diffusion into the forward Kolmogorov equation.
3. Compare with the near-miss: The backward equation acts on test functions, not the density.

## Failure Modes

- Treating `sdes-and-fokker-planck` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: The backward equation acts on test functions, not the density.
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

---
title: Filtering And Smoothing
status: tested
sources:
  - stochastic-dynamics-repo-derived ch.9
kg_deps: []
exports:
  - def:stochastic-dynamics-filtering-and-smoothing
  - thm:stochastic-dynamics-filtering-and-smoothing-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does filtering and smoothing close a documented source-coverage gap in Stochastic Dynamics?

## Learning Targets

- Identify the source-indexed concept that made this chapter necessary.
- State the mathematical objects and the tests used in this chapter.
- Work one concrete example from setup through verification.
- Explain how this chapter connects to prerequisite Summa books.

## Context

This chapter exists because the source coverage audit found material indexed in
`docs/` or `sources/` that was not yet taught in `summa-mathematica`. The local
remediation target is: P1 partial family for stochastic processes, SDEs, and filtering.

The chapter uses the clean-room source spine `stochastic-dynamics-repo-derived`. It is a repo-derived
teaching note that summarizes scope and examples without copying restricted
source prose.

## Core Definition

> [!def] Filtering And Smoothing Working Object {#def:stochastic-dynamics-filtering-and-smoothing}
> The working object for this chapter is a hidden Markov or state-space model with latent X_t, observations Y_t, transition law, and likelihood. The chapter method is to
> alternate prediction p(x_t|y_{1:t-1}) and update p(x_t|y_{1:t}); smoothing then conditions on later observations too. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Filtering And Smoothing Coverage Test {#thm:stochastic-dynamics-filtering-and-smoothing-test}
> A valid filtering and smoothing solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

A Kalman filter predicts x_{t|t-1}=A x_{t-1|t-1}, forms innovation y_t-Hx_{t|t-1}, and updates with the Kalman gain.

Use the example in three visible passes:

1. Name the object: a hidden Markov or state-space model with latent X_t, observations Y_t, transition law, and likelihood.
2. Execute the method: alternate prediction p(x_t|y_{1:t-1}) and update p(x_t|y_{1:t}); smoothing then conditions on later observations too.
3. Compare with the near-miss: Using y_{t+1} in the update is smoothing, not filtering.

## Failure Modes

- Treating `filtering-and-smoothing` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: Using y_{t+1} in the update is smoothing, not filtering.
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

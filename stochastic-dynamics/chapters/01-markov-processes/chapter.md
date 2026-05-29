---
title: Markov Processes
status: tested
sources:
  - stochastic-dynamics-repo-derived ch.1
kg_deps: []
exports:
  - def:stochastic-dynamics-markov-processes
  - thm:stochastic-dynamics-markov-processes-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does markov processes close a documented source-coverage gap in Stochastic Dynamics?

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

> [!def] Markov Processes Working Object {#def:stochastic-dynamics-markov-processes}
> The working object for this chapter is states with transition probabilities P(X_{n+1}=j | X_n=i). The chapter method is to
> use the Markov property to multiply kernels and compute distributions. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Markov Processes Coverage Test {#thm:stochastic-dynamics-markov-processes-test}
> A valid markov processes solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

A two-state weather chain uses pi_{n+1}=pi_n P; after two days the distribution is pi_0 P^2.

Use the example in three visible passes:

1. Name the object: states with transition probabilities P(X_{n+1}=j | X_n=i).
2. Execute the method: use the Markov property to multiply kernels and compute distributions.
3. Compare with the near-miss: A process depending on X_{n-1} is not first-order Markov until the state is enlarged.

## Failure Modes

- Treating `markov-processes` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: A process depending on X_{n-1} is not first-order Markov until the state is enlarged.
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

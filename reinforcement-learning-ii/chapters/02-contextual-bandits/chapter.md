---
title: Contextual Bandits
status: tested
sources:
  - reinforcement-learning-ii-repo-derived ch.2
kg_deps: []
exports:
  - def:reinforcement-learning-ii-contextual-bandits
  - thm:reinforcement-learning-ii-contextual-bandits-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does contextual bandits close a documented source-coverage gap in Reinforcement Learning II?

## Learning Targets

- Identify the source-indexed concept that made this chapter necessary.
- State the mathematical objects and the tests used in this chapter.
- Work one concrete example from setup through verification.
- Explain how this chapter connects to prerequisite Summa books.

## Context

This chapter exists because the source coverage audit found material indexed in
`docs/` or `sources/` that was not yet taught in `summa-mathematica`. The local
remediation target is: Continuation closing bandit, POMDP, hierarchy, multi-agent, and deep RL gaps.

The chapter uses the clean-room source spine `reinforcement-learning-ii-repo-derived`. It is a repo-derived
teaching note that summarizes scope and examples without copying restricted
source prose.

## Core Definition

> [!def] Contextual Bandits Working Object {#def:reinforcement-learning-ii-contextual-bandits}
> The working object for this chapter is contexts x_t, actions a_t, rewards r_t, and a policy class mapping contexts to actions. The chapter method is to
> estimate reward for each action conditional on context and choose exploration through confidence or posterior uncertainty. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Contextual Bandits Coverage Test {#thm:reinforcement-learning-ii-contextual-bandits-test}
> A valid contextual bandits solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

LinUCB builds a confidence interval for each action's linear reward model and selects the action with the largest upper confidence bound.

Use the example in three visible passes:

1. Name the object: contexts x_t, actions a_t, rewards r_t, and a policy class mapping contexts to actions.
2. Execute the method: estimate reward for each action conditional on context and choose exploration through confidence or posterior uncertainty.
3. Compare with the near-miss: Plain UCB without context ignores which user or state produced the reward.

## Failure Modes

- Treating `contextual-bandits` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: Plain UCB without context ignores which user or state produced the reward.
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

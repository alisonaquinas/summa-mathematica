---
title: Exploration And Regret
status: drafted
sources:
  - reinforcement-learning-source-notes section-exploration-and-regret
kg_deps: []
exports:
  - def:reinforcement-learning-exploration-and-regret
  - thm:reinforcement-learning-exploration-and-regret
---

<!-- markdownlint-disable MD028 -->

## Question

How should an agent spend actions to learn, and how do we measure the cost of
not already knowing the best action?

## Learning Targets

- Define epsilon-greedy action selection.
- Compute a UCB action score in a bandit-style setting.
- Explain regret as loss relative to a benchmark policy or action.
- State the role of PAC-MDP guarantees at a high level.
- Identify exploration failures in sparse-reward or unsafe environments.

## Prerequisites

This chapter assumes action values, probability, and finite-time performance
language. It uses the source notes for epsilon-greedy, UCB, online learning,
and PAC-MDP boundaries.

## Opening Problem

If an agent always chooses the action that currently looks best, it may never
discover a better action. If it explores forever without control, it wastes
reward. Exploration is the mathematical management of this conflict.

## Core Definitions

> [!def] Exploration and Regret {#def:reinforcement-learning-exploration-and-regret}
> Epsilon-greedy selection chooses a greedy action with high probability and a
> random exploratory action with probability `epsilon`. UCB methods add an
> uncertainty bonus to empirical value estimates. Regret measures cumulative
> performance loss relative to a comparator such as the best arm, optimal
> policy, or planning benchmark.

> [!thm] Exploration Accounting Test {#thm:reinforcement-learning-exploration-and-regret}
> An exploration method is mathematically specified only after naming the
> information available, the comparator used for regret or sample complexity,
> and the safety or feasibility constraints on exploratory actions. Without
> those choices, "explore more" is not an algorithm.

## Worked Route

In a three-action state, suppose estimated action values are:

```text
Q(a1) = 5, Q(a2) = 4, Q(a3) = 1
```

With epsilon-greedy and `epsilon = 0.3`, assume random exploration is uniform
over all three actions. Then:

```text
P(a1) = 0.7 + 0.3/3 = 0.8
P(a2) = 0.3/3 = 0.1
P(a3) = 0.3/3 = 0.1
```

Now compare a UCB-style bandit score:

```text
score_i = mean_i + c sqrt(log t / n_i)
```

At `t = 100`, let `c = 1`, action `a1` have mean `5` and count `50`, while
`a2` has mean `4.8` and count `5`. Since `log(100)` is about `4.6`:

```text
score_1 about 5 + sqrt(4.6/50) = 5.30
score_2 about 4.8 + sqrt(4.6/5) = 5.76
```

UCB chooses `a2` because uncertainty makes it worth sampling. Epsilon-greedy
explores blindly; UCB explores where uncertainty is large.

## Regret and PAC Language

Regret is not just "the agent made a mistake." It is cumulative shortfall
against a named comparator. In bandits, this may be the best arm in hindsight.
In MDPs, it may be the optimal policy. PAC-MDP language asks for bounds on the
number of steps where the agent's behavior is far from near-optimal, with high
probability. These are finite-time guarantees, not merely eventual convergence
claims.

## Failure Modes

- Decaying epsilon to zero before enough state-action pairs have been sampled.
- Using UCB bonuses where counts do not reflect the relevant uncertainty.
- Measuring regret against an unstated or impossible comparator.
- Ignoring safety constraints during exploration.
- Assuming sparse rewards are solved by random action noise alone.

## Exercises

1. Compute epsilon-greedy action probabilities for four actions and a unique
   greedy action.
2. Compute two UCB scores and choose the larger.
3. State a regret comparator for a bandit task and for an MDP task.
4. Explain why random exploration can fail in a long-horizon sparse-reward
   environment.
5. Give one safety constraint that changes the exploration problem.

## Source Notes

- Primary index: `docs/reinforcement-learning-source-notes.md`.
- Local source family: `sources/reinforcement-learning/`.
- Source-backed targets: epsilon-greedy, UCB, PAC-MDP.
- Rights posture: clean-room synthesis from indexed source notes; no restricted
  source cache prose is copied.

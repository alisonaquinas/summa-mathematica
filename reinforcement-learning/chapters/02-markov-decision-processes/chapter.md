---
title: Markov Decision Processes
status: drafted
sources:
  - reinforcement-learning-source-notes section-markov-decision-processes
kg_deps: []
exports:
  - def:reinforcement-learning-markov-decision-processes
  - thm:reinforcement-learning-markov-decision-processes
---

<!-- markdownlint-disable MD028 -->

## Question

How do we turn an agent-environment loop into a mathematical object precise
enough for Bellman equations and algorithms?

## Learning Targets

- Define a finite Markov decision process using states, actions, a transition
  kernel, rewards, and a discount factor.
- Check whether a proposed transition table is a valid kernel.
- Distinguish deterministic, stochastic, stationary, and nonstationary
  policies.
- Compute one-step expected reward and next-state value.
- Identify when the Markov assumption is the weak point of a model.

## Prerequisites

This chapter assumes finite probability distributions and conditional
expectation. It uses the source notes for MDP foundations as boundary evidence.

## Opening Problem

A robot in a two-room building can choose `search` or `charge`. Its battery
level and location matter. If we model only the location, the same room can
lead to different next outcomes depending on hidden battery charge. The model
will look random for the wrong reason.

An MDP answers this by saying exactly what counts as state and exactly how
actions generate next states.

## Core Definitions

> [!def] Markov Decision Process {#def:reinforcement-learning-markov-decision-processes}
> A finite discounted Markov decision process is a tuple consisting of a finite
> state set `S`, finite action sets `A(s)`, a transition kernel
> `P(s' | s, a)`, an expected immediate reward `r(s, a)`, and a discount
> factor `gamma` with `0 <= gamma < 1` for infinite-horizon discounted
> problems. A policy maps states to action distributions or actions.

> [!thm] MDP Validity Test {#thm:reinforcement-learning-markov-decision-processes}
> A finite model is a valid MDP when each admissible state-action pair has a
> probability distribution over next states, rewards are defined on the same
> state-action pairs, and the chosen state contains the information needed for
> the next-step law used by the model.

A transition kernel is not just a table of numbers. For every fixed `(s, a)`,
the numbers `P(s' | s, a)` must be nonnegative and sum to `1` over `s'`.
Rewards may be deterministic scalars or expected values of random rewards.

A stationary deterministic policy has the form `pi(s) = a`. A stationary
randomized policy gives probabilities `pi(a | s)`. A nonstationary policy may
depend on time. Most early RL algorithms use stationary policies because
discounted finite MDPs have stationary optimal policies under standard
conditions.

## Worked Route

Let `S = {cold, warm}` and actions be `heat` and `wait`. Suppose:

```text
P(warm | cold, heat) = 0.8, P(cold | cold, heat) = 0.2
P(warm | cold, wait) = 0.1, P(cold | cold, wait) = 0.9
P(warm | warm, wait) = 0.7, P(cold | warm, wait) = 0.3
```

The row for `(cold, heat)` is valid because `0.8 + 0.2 = 1`. A proposed row
with probabilities `0.8` and `0.4` is invalid, not merely inaccurate; it is not
a probability distribution.

Let rewards be `r(cold, heat) = -1`, `r(cold, wait) = -2`, and
`r(warm, wait) = 1`. If a value estimate is `V(cold) = 0`, `V(warm) = 5`, and
`gamma = 0.9`, then the one-step lookahead for taking `heat` in `cold` is:

```text
r(cold, heat) + gamma [0.8 V(warm) + 0.2 V(cold)]
= -1 + 0.9 [0.8(5) + 0.2(0)]
= 2.6
```

This calculation is the bridge to Bellman equations. The MDP supplies the
objects; Bellman equations use them recursively.

## Markov Assumption Check

The Markov assumption says that the modeled state is enough for the next-step
law. It does not say the real world has no memory. It says the chosen state has
absorbed the relevant memory. If battery age changes transition probabilities
but is omitted from state, the model is not Markov for the intended dynamics.

The repair is not to force an RL algorithm harder. The repair is to enlarge the
state, use a belief state, or acknowledge partial observability.

## Failure Modes

- Rows of a transition table do not sum to `1`.
- Actions are listed globally even though some actions are illegal in some
  states.
- Rewards depend on hidden variables omitted from the state.
- A policy is called deterministic while assigning action probabilities.
- The discount factor is used to hide an ill-posed continuing objective.

## Exercises

1. Check whether `0.2, 0.5, 0.4` can be a transition row.
2. Build a two-state MDP for a queue with actions `serve` and `idle`.
3. Give a randomized policy for the queue model and compute one action
   probability at each state.
4. Explain why a state containing only position may fail for a battery-powered
   robot.
5. Compute one one-step lookahead value for your queue MDP.

## Source Notes

- Primary index: `docs/reinforcement-learning-source-notes.md`.
- Local source family: `sources/reinforcement-learning/`.
- Source-backed targets: transition kernels, rewards, policies.
- Rights posture: clean-room synthesis from indexed source notes; no restricted
  source cache prose is copied.

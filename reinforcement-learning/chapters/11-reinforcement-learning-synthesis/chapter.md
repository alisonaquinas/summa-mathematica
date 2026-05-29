---
title: Reinforcement Learning Synthesis
status: drafted
sources:
  - reinforcement-learning-source-notes section-reinforcement-learning-synthesis
kg_deps: []
exports:
  - def:reinforcement-learning-reinforcement-learning-synthesis
  - thm:reinforcement-learning-reinforcement-learning-synthesis
---

<!-- markdownlint-disable MD028 -->

## Question

How should a learner route a reinforcement-learning problem from modeling to
algorithm choice without mixing incompatible assumptions?

## Learning Targets

- Route tasks between prediction, control, planning, online learning, and
  offline learning.
- Explain the planning-learning split.
- Build a continuation map from tabular RL to approximate and deep RL.
- Check which theorem assumptions are still present after changing the method.
- Diagnose failure modes across the whole book.

## Prerequisites

This chapter assumes every preceding chapter in this book. It uses the source
notes for the book-level taxonomy: MDP foundations, prediction, control,
exploration, approximation, and continuation topics.

## Opening Problem

A team says it will "use reinforcement learning." That phrase is too broad to
be a plan. Does the team know the transition model? Is the task prediction or
control? Is data online or fixed? Are states tabular or represented by
features? Are unsafe exploratory actions allowed?

The synthesis skill is to ask these routing questions before choosing an
algorithm.

## Core Definitions

> [!def] Reinforcement Learning Routing Map {#def:reinforcement-learning-reinforcement-learning-synthesis}
> A reinforcement-learning routing map records the loop, MDP assumptions,
> objective, data regime, representation, algorithm family, and theorem
> assumptions for a task. Prediction estimates a policy's value. Control seeks
> a better policy. Planning uses a known model. Learning uses sampled
> experience. Offline learning uses a fixed dataset.

> [!thm] Assumption Preservation Test {#thm:reinforcement-learning-reinforcement-learning-synthesis}
> An RL method is justified only to the extent that the task preserves the
> assumptions used by that method's analysis. Moving from tabular to function
> approximation, from on-policy to off-policy data, or from online to offline
> data changes the claim unless a new argument is supplied.

## Worked Route

Consider an inventory system. The state is current stock and demand signal.
Actions order new units. Rewards are sales revenue minus holding and shortage
costs.

First route the model:

```text
Loop present: yes, orders affect later stock.
MDP candidate: yes, if state includes enough demand information.
Known transition model: no, demand law is unknown.
Goal: control, not only prediction.
Data regime: online simulation is available.
Representation: stock levels are small enough for a table.
```

This route points to tabular model-free control, such as SARSA or Q-learning
with exploration. If the demand simulator were replaced by a known transition
kernel, dynamic programming would be the cleaner first method. If only logged
historical orders were available, offline RL or off-policy evaluation would be
needed, and ordinary online Q-learning claims would not apply.

## Continuation Map

Use this compact routing table.

| If the load-bearing issue is | Start with |
| --- | --- |
| Define state, action, reward, return | Agent-environment loop |
| Validate kernels, policies, rewards | MDPs |
| Derive recursive value equations | Bellman equations |
| Known model planning | Dynamic programming |
| Evaluate a fixed policy from samples | MC or TD prediction |
| Learn tabular control online | SARSA or Q-learning |
| Large state spaces with features | Function approximation |
| Direct policy optimization | Policy gradient or actor-critic |
| Cost of information gathering | Exploration and regret |
| Fixed logged data or neural models | Offline and deep RL preview |

The table is not a hierarchy of prestige. It is a map of assumptions.

## Cross-Chapter Failure Modes

- Starting with a fashionable algorithm before defining the MDP.
- Using prediction estimates as if they solve control.
- Calling model-free learning "dynamic programming" because both use Bellman
  targets.
- Citing tabular convergence after adding function approximation.
- Ignoring the data regime: online, batch, off-policy, and offline are not the
  same.
- Treating sparse rewards as an algorithm problem when the specification is
  underdesigned.

## Exercises

1. Route a gridworld with known transitions and a fixed reward map.
2. Route a logged recommendation dataset where the new policy may choose items
   rarely shown before.
3. Explain why value iteration and Q-learning use similar targets but different
   information.
4. Give one theorem assumption lost when moving from tabular SARSA to a neural
   actor-critic method.
5. Build a routing map for a medical dosing problem and identify the safety
   constraint before naming an algorithm.

## Source Notes

- Primary index: `docs/reinforcement-learning-source-notes.md`.
- Local source family: `sources/reinforcement-learning/`.
- Source-backed targets: prediction-control routing, planning-learning split,
  continuation map.
- Rights posture: clean-room synthesis from indexed source notes; no restricted
  source cache prose is copied.

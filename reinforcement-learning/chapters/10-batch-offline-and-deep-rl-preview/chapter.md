---
title: Batch Offline And Deep RL Preview
status: drafted
sources:
  - reinforcement-learning-source-notes section-batch-offline-and-deep-rl-preview
kg_deps: []
exports:
  - def:reinforcement-learning-batch-offline-and-deep-rl-preview
  - thm:reinforcement-learning-batch-offline-and-deep-rl-preview
---

<!-- markdownlint-disable MD028 -->

## Question

What changes when RL is trained from a fixed dataset or with high-capacity
function approximators?

## Learning Targets

- Describe fitted Q iteration as batch Bellman regression.
- Explain the offline RL support problem.
- Name the deep RL boundary: function approximation plus bootstrapping plus
  optimization.
- Identify extrapolation and distribution-shift failures.
- Route advanced topics without pretending this preview proves their theorems.

## Prerequisites

This chapter assumes Q-learning, function approximation, and supervised
regression. It uses the source notes for fitted Q iteration and the stated
continuation boundary for approximate and deep RL.

## Opening Problem

Online Q-learning can try actions and observe consequences. Offline RL cannot.
It receives a fixed dataset of transitions collected by some behavior policy.
The learner must improve or evaluate policies without assuming it can query the
environment for missing actions.

Deep RL adds another complication: value functions or policies may be neural
networks trained by stochastic optimization. The Bellman target remains
recognizable, but the guarantees are no longer the tabular ones.

## Core Definitions

> [!def] Batch and Deep RL Boundary {#def:reinforcement-learning-batch-offline-and-deep-rl-preview}
> Fitted Q iteration builds supervised regression targets from a batch of
> transitions, repeatedly fitting `Q(s,a)` toward
> `r + gamma max_{a'} Q(s',a')`. Offline RL uses fixed logged data and must
> account for action support and distribution shift. Deep RL uses high-capacity
> differentiable function approximators, often neural networks, for values,
> policies, or models.

> [!thm] Offline Support Test {#thm:reinforcement-learning-batch-offline-and-deep-rl-preview}
> A batch RL claim is unsafe when the learned policy selects actions whose
> consequences are unsupported or poorly covered by the dataset. Bellman
> regression on a fixed dataset is not equivalent to online exploration unless
> the coverage assumptions needed for the claim are explicitly supplied.

## Worked Route

Suppose a batch contains transition `(s, a, r, s')` with `r = 2`,
`gamma = 0.9`, and the current target network or previous fitted model gives:

```text
Q_old(s', left) = 3
Q_old(s', right) = 5
```

The fitted Q target for this sample is:

```text
y = 2 + 0.9 max{3, 5} = 6.5
```

The supervised regression step trains the approximator so that `Q_new(s,a)` is
closer to `6.5`. Repeating this over the dataset resembles Q-learning, but the
dataset is fixed. If action `right` at `s'` was never covered by reliable data,
the maximum can select an extrapolated value. That is the offline RL boundary.

## Deep RL Preview

Deep RL usually combines three hard pieces:

1. Function approximation, so updates generalize beyond sampled states.
2. Bootstrapping, so targets depend on the current or delayed network.
3. Nonconvex optimization, so training dynamics matter.

Experience replay, target networks, conservative objectives, behavior
regularization, and uncertainty penalties are engineering and theoretical
responses to these pressures. They are not magic replacements for modeling
assumptions.

## Failure Modes

- Treating a logged dataset as if it contains every action the learned policy
  might choose.
- Maximizing over extrapolated Q-values.
- Reporting tabular Q-learning convergence for a neural fitted method.
- Evaluating a policy offline using data from a different policy without
  correction or coverage.
- Ignoring reward misspecification because the network trains successfully.

## Exercises

1. Compute a fitted Q target from given next-action values.
2. Explain why a fixed batch cannot discover the result of an unseen action.
3. Name one reason a target network can stabilize deep Q-learning practice.
4. Give an example of support mismatch in logged recommendation data.
5. State which theorem from tabular Q-learning is no longer automatic in deep
   RL.

## Source Notes

- Primary index: `docs/reinforcement-learning-source-notes.md`.
- Local source family: `sources/reinforcement-learning/`.
- Source-backed targets: fitted Q iteration, offline RL boundary, deep RL
  boundary.
- Rights posture: clean-room synthesis from indexed source notes; no restricted
  source cache prose is copied.

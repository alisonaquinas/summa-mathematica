---
title: Q Learning And SARSA
status: drafted
sources:
  - reinforcement-learning-source-notes section-q-learning-and-sarsa
kg_deps: []
exports:
  - def:reinforcement-learning-q-learning-and-sarsa
  - thm:reinforcement-learning-q-learning-and-sarsa
---

<!-- markdownlint-disable MD028 -->

## Question

How does sample-based prediction become sample-based control?

## Learning Targets

- Distinguish on-policy SARSA from off-policy Q-learning.
- Perform one tabular SARSA update.
- Perform one tabular Q-learning update.
- State the practical meaning of exploration and step-size conditions.
- Identify overestimation, unsafe exploration, and policy-mismatch failures.

## Prerequisites

This chapter assumes action-value functions, TD errors, and finite MDPs. It
uses the source notes for finite-control algorithms and convergence conditions.

## Opening Problem

Prediction estimates the value of a policy. Control changes the policy. The
basic tabular control move is to estimate `Q(s,a)`, because action values let
the agent compare choices in the same state.

SARSA learns about the policy it is actually following. Q-learning learns about
the greedy policy implied by its current action values while it may behave
exploratorily.

## Core Definitions

> [!def] Tabular TD Control {#def:reinforcement-learning-q-learning-and-sarsa}
> SARSA updates `Q(S_t,A_t)` toward
> `R_{t+1} + gamma Q(S_{t+1}, A_{t+1})`, where `A_{t+1}` is the next action
> actually selected by the behavior policy. Q-learning updates `Q(S_t,A_t)`
> toward `R_{t+1} + gamma max_a Q(S_{t+1},a)`, regardless of the exploratory
> action actually taken next.

> [!thm] Control Update Distinction {#thm:reinforcement-learning-q-learning-and-sarsa}
> In tabular finite MDPs, SARSA is on-policy because its target contains the
> next sampled action, while Q-learning is off-policy because its target uses a
> greedy next-action value. Convergence claims require persistent exploration,
> appropriate step sizes, bounded rewards, and the tabular assumptions or an
> explicit replacement theorem.

## Worked Route

Suppose `gamma = 0.9`, `alpha = 0.5`, and current estimate
`Q(s,a) = 2`. The agent receives reward `1` and moves to `s'`.

For SARSA, suppose the behavior policy chooses action `b` next and
`Q(s',b) = 3`. The target is:

```text
1 + 0.9(3) = 3.7
```

The update is:

```text
Q(s,a) <- 2 + 0.5(3.7 - 2) = 2.85
```

For Q-learning, suppose the best next action under current estimates has value
`5`. The target is:

```text
1 + 0.9(5) = 5.5
```

The update is:

```text
Q(s,a) <- 2 + 0.5(5.5 - 2) = 3.75
```

The difference is not cosmetic. SARSA accounts for the exploratory action that
will actually be taken. Q-learning backs up the greedy continuation even while
the behavior policy explores.

## Convergence Conditions as Modeling Conditions

The common slogan "Q-learning converges" is incomplete. The tabular theorem is
not a license for arbitrary neural-network training. The finite state-action
pairs must be visited enough, step sizes must shrink in a controlled way for
asymptotic claims, and the update must match the tabular Bellman optimality
structure. Function approximation changes the problem.

## Failure Modes

- Reporting Q-learning convergence while using nonlinear function
  approximation.
- Using an exploration schedule that stops before important actions are tried.
- Applying SARSA targets while calling the method off-policy.
- Ignoring maximization bias in noisy action values.
- Optimizing a dangerous exploratory policy in an environment where unsafe
  actions cannot be tolerated.

## Exercises

1. Compute one SARSA update for a supplied next action value.
2. Compute one Q-learning update using the maximum over next actions.
3. Give a state where SARSA and Q-learning targets differ.
4. Explain why persistent exploration matters in tabular control.
5. Name one assumption lost when replacing a Q-table by a neural network.

## Source Notes

- Primary index: `docs/reinforcement-learning-source-notes.md`.
- Local source family: `sources/reinforcement-learning/`.
- Source-backed targets: off-policy control, on-policy control, convergence
  conditions.
- Rights posture: clean-room synthesis from indexed source notes; no restricted
  source cache prose is copied.

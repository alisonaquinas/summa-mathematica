---
title: Bellman Equations
status: drafted
sources:
  - reinforcement-learning-source-notes section-bellman-equations
kg_deps: []
exports:
  - def:reinforcement-learning-bellman-equations
  - thm:reinforcement-learning-bellman-equations
---

<!-- markdownlint-disable MD028 -->

## Question

Why do value functions satisfy recursive equations, and why do those equations
often have unique solutions?

## Learning Targets

- Define state-value and action-value functions for a policy.
- Write Bellman expectation and optimality equations.
- Use Bellman operators as maps on value functions.
- Prove the discounted Bellman operator is a contraction in sup norm.
- Compute a value update in a small MDP.

## Prerequisites

This chapter assumes finite MDP notation and basic metric-space language for
contractions. The source notes point to Bellman operators and discounted-MDP
fixed-point theory as the local spine.

## Opening Problem

Suppose a policy is fixed. The value of a state is the expected return from
that state. But the return starts with one reward and then continues from the
next state. This self-reference is not circular reasoning; it is the structure
that makes dynamic programming possible.

## Core Definitions

> [!def] Bellman Value Objects {#def:reinforcement-learning-bellman-equations}
> For a policy `pi`, the state-value function is
> `V^pi(s) = E_pi[G_t | S_t = s]`. The action-value function is
> `Q^pi(s, a) = E_pi[G_t | S_t = s, A_t = a]`. The Bellman expectation
> operator maps a value function `V` to
> `(T^pi V)(s) = sum_a pi(a | s) [r(s,a) + gamma sum_{s'} P(s' | s,a) V(s')]`.
> The optimality operator replaces the policy average by a maximum over
> actions.

> [!thm] Discounted Bellman Contraction {#thm:reinforcement-learning-bellman-equations}
> In a finite discounted MDP with `0 <= gamma < 1`, both the policy Bellman
> operator and the optimality Bellman operator are `gamma`-contractions in sup
> norm. Therefore each has a unique fixed point: `V^pi` for a fixed policy and
> `V*` for optimal control.

The expectation equation is for prediction: evaluate a policy. The optimality
equation is for control: compare actions and choose the best continuation.
Confusing them is a common source of wrong algorithms.

## Worked Route

Use two states, `safe` and `risky`. From `safe`, action `try` gives reward `1`
and moves to `risky`. From `risky`, the only action gives reward `2` and stays
in `risky`. Let `gamma = 1/2`.

The value of `risky` satisfies:

```text
V(risky) = 2 + (1/2) V(risky)
```

So `V(risky) = 4`. Then:

```text
V(safe) = 1 + (1/2) V(risky) = 3
```

One Bellman update from the zero function gives:

```text
(T V_0)(risky) = 2 + (1/2)(0) = 2
(T V_0)(safe) = 1 + (1/2)(0) = 1
```

A second update gives:

```text
(T V_1)(risky) = 2 + (1/2)(2) = 3
(T V_1)(safe) = 1 + (1/2)(2) = 2
```

The iterates move toward the fixed point `(3, 4)`.

## Why Contraction Matters

Let `V` and `W` be two value functions. The immediate reward cancels when
comparing `T^pi V` and `T^pi W`; only the discounted next-state values remain.
Weighted averages cannot increase the largest absolute difference, and the
discount multiplies that difference by `gamma`. Thus:

```text
||T^pi V - T^pi W||_infinity <= gamma ||V - W||_infinity
```

This proves more than convergence intuition. It proves uniqueness of the fixed
point and gives an error-shrinking mechanism for value iteration.

## Failure Modes

- Writing a Bellman equation without specifying the policy or maximum.
- Using `gamma = 1` in an infinite discounted argument without separate
  assumptions.
- Treating `Q` and `V` as interchangeable without summing or maximizing over
  actions.
- Forgetting terminal states, where future value should usually be zero.
- Applying a contraction proof to an operator that includes function
  approximation or sampling noise without checking its hypotheses.

## Exercises

1. Derive `V^pi` for a one-state MDP with reward `3` and `gamma = 0.5`.
2. Write the Bellman expectation equation for a two-action randomized policy.
3. Explain why the optimality operator uses `max_a` instead of a policy
   average.
4. Prove the contraction inequality for a deterministic transition model.
5. Give a case where the Bellman equation is valid but direct solution is less
   practical than iteration.

## Source Notes

- Primary index: `docs/reinforcement-learning-source-notes.md`.
- Local source family: `sources/reinforcement-learning/`.
- Source-backed targets: value functions, Bellman operators, contractions.
- Rights posture: clean-room synthesis from indexed source notes; no restricted
  source cache prose is copied.

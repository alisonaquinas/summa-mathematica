---
title: Actor Critic And Policy Gradient
status: drafted
sources:
  - reinforcement-learning-source-notes section-actor-critic-and-policy-gradient
kg_deps: []
exports:
  - def:reinforcement-learning-actor-critic-and-policy-gradient
  - thm:reinforcement-learning-actor-critic-and-policy-gradient
---

<!-- markdownlint-disable MD028 -->

## Question

How can an agent improve a parameterized policy directly instead of deriving a
policy from a value table?

## Learning Targets

- Define a differentiable stochastic policy.
- State the policy-gradient objective and score-function form.
- Perform one REINFORCE-style update.
- Explain the critic's role in actor-critic methods.
- Identify variance, baseline, and compatibility failure modes.

## Prerequisites

This chapter assumes expected return, action-value functions, gradients, and
TD prediction. It uses the source notes for policy gradient, REINFORCE, and
actor-critic methods.

## Opening Problem

Greedy improvement over a Q-table is awkward when actions are continuous or the
policy must be smooth and randomized. Policy-gradient methods parameterize the
policy itself and adjust parameters in a direction that increases expected
return.

## Core Definitions

> [!def] Policy Gradient and Actor Critic {#def:reinforcement-learning-actor-critic-and-policy-gradient}
> A differentiable stochastic policy `pi_theta(a | s)` assigns action
> probabilities using parameters `theta`. REINFORCE updates parameters using
> sampled returns times the score `grad_theta log pi_theta(A_t | S_t)`. An
> actor-critic method updates the actor policy using a critic's value or
> advantage estimate instead of a raw full return.

> [!thm] Policy Gradient Routing Test {#thm:reinforcement-learning-actor-critic-and-policy-gradient}
> Direct policy optimization is appropriate when the policy class is
> differentiable and the update target estimates how changing action
> probabilities changes expected return. A critic may reduce variance and
> supply bootstrapped credit assignment, but it also introduces approximation
> and bias risks.

## Worked Route

Suppose a one-state policy chooses `left` with probability
`pi_theta(left) = 0.6`. In one episode it chooses `left` and observes return
`G = 5`. For a Bernoulli policy parameterized by a logit, the score for the
chosen action can be written as `1 - pi_theta(left) = 0.4`. With step size
`alpha = 0.1`, a REINFORCE-style scalar update is:

```text
theta <- theta + alpha G score
theta <- theta + 0.1(5)(0.4)
theta <- theta + 0.2
```

The chosen action was followed by a high return, so its logit increases. If a
baseline `b = 3` is used, the update uses advantage estimate `G - b = 2`:

```text
theta <- theta + 0.1(2)(0.4) = theta + 0.08
```

The baseline reduces update size without changing the expected gradient when it
does not depend on the sampled action.

## Actor and Critic

The actor is the policy being changed. The critic estimates value, action
value, or advantage. A common actor-critic update uses a TD error as an
advantage-like signal:

```text
delta_t = R_{t+1} + gamma V_w(S_{t+1}) - V_w(S_t)
theta <- theta + alpha delta_t grad log pi_theta(A_t | S_t)
```

This is more sample-efficient than waiting for complete returns, but it relies
on the critic being useful. A bad critic can push the actor in the wrong
direction.

## Failure Modes

- Using deterministic actions with a stochastic-policy gradient formula without
  modification.
- Omitting a baseline and then mistaking high variance for instability of the
  objective itself.
- Letting the critic bootstrap from values that are badly biased.
- Updating the actor faster than the critic can track.
- Claiming monotone improvement from a plain stochastic gradient method without
  the extra trust-region or step-control assumptions needed for that claim.

## Exercises

1. Compute a REINFORCE update from a return, score, and step size.
2. Repeat the update with a baseline and compare magnitudes.
3. Explain why the baseline must not depend on the sampled action in a way that
   biases the gradient.
4. Define actor and critic in one sentence each.
5. Give a reason actor-critic can learn online while REINFORCE often waits for
   longer returns.

## Source Notes

- Primary index: `docs/reinforcement-learning-source-notes.md`.
- Local source family: `sources/reinforcement-learning/`.
- Source-backed targets: policy gradient theorem, REINFORCE, actor-critic.
- Rights posture: clean-room synthesis from indexed source notes; no restricted
  source cache prose is copied.

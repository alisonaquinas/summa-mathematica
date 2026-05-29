---
title: Function Approximation
status: drafted
sources:
  - reinforcement-learning-source-notes section-function-approximation
kg_deps: []
exports:
  - def:reinforcement-learning-function-approximation
  - thm:reinforcement-learning-function-approximation
---

<!-- markdownlint-disable MD028 -->

## Question

What changes when value functions are represented by parameters instead of a
complete table?

## Learning Targets

- Define linear value approximation with feature vectors.
- Explain projection in the projected Bellman equation.
- Perform one semi-gradient TD update.
- State why off-policy bootstrapping with function approximation can be
  unstable.
- Separate approximation error, estimation error, and optimization error.

## Prerequisites

This chapter assumes linear algebra, Bellman operators, and TD prediction. It
uses the source notes for linear features, projected fixed points, and stability
warnings.

## Opening Problem

A table with one value per state is impossible when states are images,
continuous positions, or enormous combinatorial objects. Function approximation
uses parameters. The gain is generalization. The cost is that Bellman updates
may leave the representable function class.

## Core Definitions

> [!def] Approximate Value Function {#def:reinforcement-learning-function-approximation}
> In linear value approximation, each state has a feature vector `phi(s)` and
> the value estimate is `V_w(s) = w dot phi(s)`. A Bellman update may produce a
> function outside this linear span, so projected methods seek a fixed point of
> a projected Bellman operator rather than the original tabular operator.

> [!thm] Approximation Stability Warning {#thm:reinforcement-learning-function-approximation}
> Tabular contraction arguments do not automatically transfer to approximate
> reinforcement learning. Stability depends on the sampling distribution,
> projection norm, bootstrapping, on-policy or off-policy data, step sizes, and
> the function class. The projected Bellman equation is the object to analyze
> for linear prediction, not the unprojected Bellman equation alone.

## Worked Route

Let a state have features `phi(s) = (1, 2)` and weights `w = (0.5, 1)`.
Then:

```text
V_w(s) = 0.5(1) + 1(2) = 2.5
```

Suppose a TD sample gives reward `1`, next-state estimate `V_w(s') = 4`,
discount `gamma = 0.5`, and step size `alpha = 0.1`. The TD error is:

```text
delta = 1 + 0.5(4) - 2.5 = 0.5
```

The semi-gradient TD update is:

```text
w <- w + alpha delta phi(s)
  = (0.5, 1) + 0.1(0.5)(1, 2)
  = (0.55, 1.10)
```

This update changes values for every state sharing these features. That is the
point of approximation and the source of risk.

## Projected Bellman Equation

In a table, the Bellman operator maps value tables to value tables. In a linear
class, `T V_w` may not equal `V_u` for any parameter `u`. Projection chooses
the closest representable function under a chosen weighted norm. A projected
fixed point has the form:

```text
V_w = projection(T V_w)
```

The projection depends on the data distribution. Changing the behavior policy
can change the fixed point even when the target policy is the same.

## Failure Modes

- Assuming generalization is always helpful; bad features generalize errors.
- Forgetting that projected fixed points depend on a norm and distribution.
- Combining off-policy data, bootstrapping, and function approximation without
  a stability argument.
- Treating neural networks as if they inherit linear TD guarantees.
- Confusing approximation error with lack of training time.

## Exercises

1. Compute `V_w(s)` for a two-feature state and given weights.
2. Perform one semi-gradient TD update.
3. Explain why `T V_w` may not be representable as another `V_u`.
4. Give an example of harmful generalization between two states.
5. State the three ingredients in the classic instability warning:
   approximation, bootstrapping, and off-policy data.

## Source Notes

- Primary index: `docs/reinforcement-learning-source-notes.md`.
- Local source family: `sources/reinforcement-learning/`.
- Source-backed targets: linear features, projected Bellman equation,
  stability.
- Rights posture: clean-room synthesis from indexed source notes; no restricted
  source cache prose is copied.

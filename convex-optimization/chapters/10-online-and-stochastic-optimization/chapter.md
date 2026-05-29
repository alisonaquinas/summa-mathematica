---
title: Online And Stochastic Optimization
status: drafted
sources:
  - convex-optimization-source-notes section-online-and-stochastic-optimization
kg_deps: []
exports:
  - def:convex-optimization-online-and-stochastic-optimization
  - thm:convex-optimization-online-and-stochastic-optimization
---

<!-- markdownlint-disable MD028 -->

## Question

How do regret, online gradient descent, FTRL, and stochastic gradients change
the meaning of solving a convex optimization problem?

## Learning Targets

- Define regret against the best fixed decision in hindsight.
- Run online gradient descent on a bounded convex decision set.
- Distinguish stochastic optimization from adversarial online optimization.
- Recognize FTRL as regularized cumulative-loss minimization.

## Prerequisites

This chapter assumes convex functions, subgradients, projections, and basic
probability expectations. The exposition is clean-room and source-boundary
aware.

## Motivation

Classical optimization sees the objective before choosing the optimizer. Online
optimization chooses before seeing the next loss. Stochastic optimization sees
samples from a distribution and optimizes expected loss. These settings need
different success metrics. Exact minimization of the unknown future is
impossible; low regret or small expected error is the right target.

## Core Definitions

> [!def] Online And Stochastic Optimization Core Object {#def:convex-optimization-online-and-stochastic-optimization}
> Online and stochastic convex optimization study iterative decisions made from
> partial loss information: adversarial sequences are measured by regret, while
> stochastic samples are measured by expected objective error.

> [!def] Regret {#def:convex-optimization-regret}
> For decisions `x_t in C` and losses `f_t`, regret after `T` rounds is
> `sum_t f_t(x_t) - min_{x in C} sum_t f_t(x)`.

> [!def] Online Gradient Descent {#def:convex-optimization-ogd}
> Online gradient descent updates
> `x_{t+1} = projection_C(x_t - eta_t g_t)`, where
> `g_t in partial f_t(x_t)`.

> [!def] Follow The Regularized Leader {#def:convex-optimization-ftrl}
> FTRL chooses `x_{t+1}` by minimizing cumulative past linearized losses plus a
> regularizer, trading fit to past losses against stability.

> [!thm] Online And Stochastic Optimization Working Test {#thm:convex-optimization-online-and-stochastic-optimization}
> Use regret when losses arrive sequentially and may be adversarial. Use
> stochastic-gradient language when gradients are unbiased estimates of the
> gradient of an expected objective.

## Standard Workflow

1. Identify the decision set `C` and its diameter or projection rule.
2. Decide whether losses are adversarial, stochastic, or full-batch.
3. Choose regret, expected error, or high-probability error as the metric.
4. Use gradients or subgradients available at the information time.
5. Compare against the correct benchmark.

## Worked Route: two rounds of online gradient descent

Let `C = [0,1]`, start `x1 = 1/2`, and use fixed step `eta = 1/4`. Suppose the
linear losses are

```text
f1(x) = x,     f2(x) = -2x.
```

For round 1, the subgradient is `g1 = 1`. The update is

```text
x2 = projection_[0,1](1/2 - 1/4) = 1/4.
```

For round 2, the subgradient is `g2 = -2`. The update after observing the loss
would be

```text
x3 = projection_[0,1](1/4 - (1/4)(-2)) = 3/4.
```

The incurred loss is `f1(x1) + f2(x2) = 1/2 - 1/2 = 0`. The best fixed decision
in hindsight minimizes `x - 2x = -x` over `[0,1]`, so it is `x = 1` with loss
`-1`. Regret is `0 - (-1) = 1`.

## Stochastic Contrast

In stochastic gradient descent, the update may look the same, but the model is
different. We assume a random sample produces `g_t` with expectation
`grad F(x_t)` for an expected objective `F`. The benchmark is the minimizer of
`F`, not the best fixed response to an arbitrary sequence.

## Boundary Cases And Nonexamples

Low regret does not mean every individual decision is good. It means cumulative
performance competes with the best fixed decision in hindsight.

An online update that uses `f_{t+1}` before choosing `x_t` is not online. The
information order is part of the model, not a narrative detail.

## Route Selection

| Data regime | Route | Metric |
|---|---|---|
| Full objective known | Deterministic convex optimization | Objective error or KKT residual |
| Fresh iid samples | Stochastic gradient | Expected error or sample complexity |
| Adversarial loss sequence | OGD or FTRL | Regret |
| Simple bounded set | Projected OGD | Projection and diameter |
| Structured regularizer | FTRL | Stability from regularization |

> [!ex] Regret calculation {#ex:convex-optimization-online-regret}
> **Problem.** Compute regret for decisions `x1 = 0`, `x2 = 1` on losses
> `f1(x) = x`, `f2(x) = x` over `[0,1]`.
> **Setup.** Compare against the best fixed decision in hindsight.
> **Steps.**
> 1. The algorithm loss is `f1(0) + f2(1) = 1`.
> 2. The fixed decision loss is `2x`.
> 3. The best fixed decision is `x = 0` with loss `0`.
> 4. Subtract benchmark from algorithm loss.
> **Answer.** Regret is `1`.
> **Check.** The comparison is to one fixed decision, not to changing decisions.

> [!ex] OGD projection {#ex:convex-optimization-online-ogd}
> **Problem.** Run one OGD step on `[0,1]` from `x = 0.1` with gradient `g = 3`
> and step `eta = 0.2`.
> **Setup.** Update then project.
> **Steps.**
> 1. Compute the raw update `0.1 - 0.2*3 = -0.5`.
> 2. Project `-0.5` onto `[0,1]`.
> 3. The nearest feasible point is `0`.
> 4. State the next iterate.
> **Answer.** The next iterate is `0`.
> **Check.** Projection is essential because the raw update left the set.

## Exercises

1. Compute regret for three linear losses `x, -x, x` when the decisions are all
   `1/2` on `[0,1]`.
2. Explain the difference between unbiased stochastic gradients and adversarial
   online gradients.
3. Write the FTRL update for linear losses `g_s x` with regularizer
   `x^2/(2 eta)`.

## Source Notes

- Primary index:
  `convex-optimization-source-notes section-online-and-stochastic-optimization`.
- Source posture: clean-room synthesis from standard online and stochastic
  convex optimization and the repository source boundary; no restricted cache
  prose or examples used.

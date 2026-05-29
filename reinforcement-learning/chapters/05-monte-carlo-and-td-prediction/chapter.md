---
title: Monte Carlo And TD Prediction
status: drafted
sources:
  - reinforcement-learning-source-notes section-monte-carlo-and-td-prediction
kg_deps: []
exports:
  - def:reinforcement-learning-monte-carlo-and-td-prediction
  - thm:reinforcement-learning-monte-carlo-and-td-prediction
---

<!-- markdownlint-disable MD028 -->

## Question

How can an agent estimate the value of a policy from sampled experience rather
than from a known transition model?

## Learning Targets

- Distinguish Monte Carlo returns from temporal-difference bootstrapping.
- Perform a first-visit or every-visit value update.
- Compute a TD(0) error and update.
- Explain eligibility traces as credit assignment between MC and TD.
- Identify bias, variance, and bootstrapping failure modes.

## Prerequisites

This chapter assumes value functions and sample trajectories. It uses the
source notes for value-prediction algorithms and Robbins-Monro style
step-size conditions as boundary guidance.

## Opening Problem

Policy evaluation by dynamic programming requires the transition kernel. A
learner watching episodes often does not have that model. It sees states,
rewards, and next states. Prediction algorithms turn those samples into value
estimates.

Monte Carlo waits for an observed return. TD(0) updates from one reward plus a
current guess about the next state.

## Core Definitions

> [!def] Sample-Based Prediction {#def:reinforcement-learning-monte-carlo-and-td-prediction}
> Monte Carlo prediction updates a state's value toward an observed return
> after a visit. TD(0) updates using the temporal-difference error
> `delta_t = R_{t+1} + gamma V(S_{t+1}) - V(S_t)`. Eligibility traces maintain
> state credits that decay over time, allowing later TD errors to update
> recently visited states.

> [!thm] Prediction Update Test {#thm:reinforcement-learning-monte-carlo-and-td-prediction}
> A sample prediction update is well formed when it names the policy being
> evaluated, uses samples generated under the intended sampling assumptions,
> applies a step size to a defined target, and treats terminal next-state value
> as zero. Monte Carlo targets complete returns; TD targets bootstrapped
> one-step returns.

## Worked Route

Let `gamma = 0.5`. An episode visits `A`, then `B`, then terminates, with
rewards `2` after `A` and `4` after `B`.

The Monte Carlo return for `A` is:

```text
G_A = 2 + 0.5(4) = 4
```

If `V(A) = 1` and the step size is `alpha = 0.25`, the MC update is:

```text
V(A) <- 1 + 0.25(4 - 1) = 1.75
```

Now compare TD(0). Suppose before seeing the terminal reward we have
`V(A) = 1` and `V(B) = 3`. After transition `A -> B` with reward `2`, the TD
error is:

```text
delta = 2 + 0.5(3) - 1 = 2.5
V(A) <- 1 + 0.25(2.5) = 1.625
```

TD updates sooner but bootstraps from a possibly wrong `V(B)`. Monte Carlo uses
the sampled full return, which can be noisy but avoids bootstrapping bias.

## Eligibility Trace Intuition

TD(0) assigns the current TD error only to the current state. Monte Carlo
assigns final return information back across the whole episode. Eligibility
traces interpolate: a visited state receives credit that decays by `gamma
lambda`, so later TD errors still affect it. With `lambda = 0`, the method
resembles TD(0). With `lambda` near `1`, it behaves more like return-based
credit assignment.

## Failure Modes

- Updating from a nonterminal next state as if its value were zero.
- Mixing behavior-policy samples with a target policy without correction.
- Using a constant large step size and mistaking persistent noise for
  convergence.
- Comparing MC and TD without accounting for variance and bias.
- Letting traces grow without reset at episode boundaries.

## Exercises

1. Compute the return for rewards `1, 0, 2` with `gamma = 0.5`.
2. Given `V(S_t) = 4`, `V(S_{t+1}) = 5`, reward `1`, and `gamma = 0.9`,
   compute the TD error.
3. Explain why MC prediction must wait for enough of the trajectory to know
   the return.
4. Give one reason TD can learn online during an episode.
5. Describe what happens to eligibility traces at termination.

## Source Notes

- Primary index: `docs/reinforcement-learning-source-notes.md`.
- Local source family: `sources/reinforcement-learning/`.
- Source-backed targets: Monte Carlo, TD(0), eligibility traces.
- Rights posture: clean-room synthesis from indexed source notes; no restricted
  source cache prose is copied.

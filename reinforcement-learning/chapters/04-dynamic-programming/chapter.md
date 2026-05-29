---
title: Dynamic Programming
status: drafted
sources:
  - reinforcement-learning-source-notes section-dynamic-programming
kg_deps: []
exports:
  - def:reinforcement-learning-dynamic-programming
  - thm:reinforcement-learning-dynamic-programming
---

<!-- markdownlint-disable MD028 -->

## Question

What can be computed when the MDP model is known?

## Learning Targets

- Separate policy evaluation, value iteration, and policy iteration.
- Perform one synchronous Bellman backup.
- Explain policy improvement from action-value comparison.
- Identify the planning-learning split.
- State when dynamic programming is impractical despite being mathematically
  correct.

## Prerequisites

This chapter assumes finite MDPs and Bellman operators. It uses the source
notes for known-model planning and dynamic-programming algorithms.

## Opening Problem

If the transition kernel and rewards are known, the agent does not need to
learn them from trial and error. It can plan. Dynamic programming is the family
of Bellman-based planning methods for known MDPs.

The price is model access and state-space cost. DP is clean mathematics, but it
can be computationally impossible when the state space is large.

## Core Definitions

> [!def] Dynamic Programming for MDPs {#def:reinforcement-learning-dynamic-programming}
> Dynamic programming methods use a known transition kernel and reward function
> to update value functions by Bellman backups. Policy evaluation applies the
> policy Bellman operator to estimate `V^pi`. Value iteration applies the
> optimality operator to approach `V*`. Policy iteration alternates policy
> evaluation with greedy policy improvement.

> [!thm] Policy Improvement Test {#thm:reinforcement-learning-dynamic-programming}
> If a policy `pi'` chooses, in every state, an action whose one-step lookahead
> under `V^pi` is at least as good as the action chosen by `pi`, then `pi'` is
> no worse than `pi`. In finite discounted MDPs, repeated evaluation and greedy
> improvement reaches an optimal stationary policy.

Policy evaluation answers "How good is this policy?" Value iteration answers
"What fixed point would optimal behavior have?" Policy iteration answers "Can
I improve this policy using its current value estimate?"

## Worked Route

Consider two states, `low` and `high`, with `gamma = 0.5`. In `low`, action
`up` gives reward `0` and moves to `high`; action `stay` gives reward `1` and
stays in `low`. In `high`, the only action gives reward `2` and stays in
`high`.

Start value iteration at `V_0(low) = V_0(high) = 0`.

First backup:

```text
V_1(high) = 2 + 0.5(0) = 2
V_1(low) = max{0 + 0.5(0), 1 + 0.5(0)} = 1
```

Second backup:

```text
V_2(high) = 2 + 0.5(2) = 3
V_2(low) = max{0 + 0.5(2), 1 + 0.5(1)} = max{1, 1.5} = 1.5
```

The greedy action in `low` after the second backup is `stay`, but this can
change as `high` approaches its fixed value `4`. With exact `V*(high) = 4`,
the comparison is:

```text
up: 0 + 0.5(4) = 2
stay: 1 + 0.5 V*(low)
```

Solving the optimal equation gives `V*(low) = 2`, where both actions tie. This
tie is not a bug; optimal policies need not be unique.

## Algorithmic Boundaries

Policy evaluation can be exact by solving linear equations or approximate by
iterating Bellman backups. Value iteration does not keep a separate policy
during the updates; the policy is read off greedily afterward. Policy iteration
keeps a policy and improves it.

Asynchronous DP updates one state at a time. Synchronous DP updates all states
from the previous value vector. Both are planning methods when they use the
known model.

## Failure Modes

- Calling a model-free sample update dynamic programming.
- Improving a policy using stale values without knowing whether the method
  allows it.
- Forgetting that ties can produce multiple optimal policies.
- Assuming DP is feasible merely because it is finite.
- Using value iteration when the real issue is missing transition data.

## Exercises

1. Perform one policy-evaluation backup for a fixed policy in a two-state MDP.
2. Perform one value-iteration backup and identify the greedy action.
3. Give an example where policy iteration changes the policy after evaluation.
4. Explain why DP is planning, not model-free learning.
5. Name one reason exact DP is impractical in a large finite MDP.

## Source Notes

- Primary index: `docs/reinforcement-learning-source-notes.md`.
- Local source family: `sources/reinforcement-learning/`.
- Source-backed targets: policy evaluation, value iteration, policy iteration.
- Rights posture: clean-room synthesis from indexed source notes; no restricted
  source cache prose is copied.

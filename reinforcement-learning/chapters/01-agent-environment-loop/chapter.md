---
title: Agent Environment Loop
status: drafted
sources:
  - reinforcement-learning-source-notes section-agent-environment-loop
kg_deps: []
exports:
  - def:reinforcement-learning-agent-environment-loop
  - thm:reinforcement-learning-agent-environment-loop
---

<!-- markdownlint-disable MD028 -->

## Question

What makes a sequential decision problem a reinforcement-learning problem
instead of a supervised prediction problem or a static optimization problem?

## Learning Targets

- Name the agent, environment, state, action, reward, and return in a task.
- Distinguish observations that carry state from labels that only describe data.
- Compute a discounted return from a short trajectory.
- Explain why the same action can be good or bad depending on the future.
- Diagnose failures caused by hiding time, feedback, or termination.

## Prerequisites

This chapter uses elementary probability, finite sequences, and expected value.
It follows the source boundary in `docs/reinforcement-learning-source-notes.md`
without copying restricted source prose.

## Opening Problem

A thermostat chooses `heat` or `wait` every minute. After each choice, the room
temperature changes, the occupant may be comfortable or uncomfortable, and the
controller receives a reward. A static classifier can predict whether the room
is cold now, but that is not enough. The action changes later temperatures, and
the quality of the action is measured by later rewards.

This is the first reinforcement-learning move: replace one-shot prediction by a
loop.

```text
state -> agent -> action -> environment -> next state, reward
```

The loop is load-bearing. If the chosen action does not affect later data, the
problem may still be statistical learning, but it is not using the central RL
structure.

## Core Definitions

> [!def] Agent Environment Loop {#def:reinforcement-learning-agent-environment-loop}
> An agent-environment loop consists of time-indexed states `S_t`, actions
> `A_t`, rewards `R_{t+1}`, and next states `S_{t+1}`. At time `t`, the agent
> chooses an action using its available information. The environment then
> returns the next state and reward. A return is a cumulative score, commonly
> `G_t = R_{t+1} + gamma R_{t+2} + gamma^2 R_{t+3} + ...`, with discount
> `0 <= gamma <= 1` when the infinite sum needs damping.

> [!thm] Loop Recognition Test {#thm:reinforcement-learning-agent-environment-loop}
> A task belongs in this chapter when three tests pass: actions are chosen over
> time, actions influence later states or rewards, and performance is judged by
> a return rather than by one isolated prediction. If any test fails, route the
> task to supervised learning, bandit learning, planning, or ordinary control
> before using RL algorithms.

The word "state" is not decorative. A state should contain enough information
for the next-step distribution relevant to the model. In a fully observed board
game, the board position is a natural state. In a partially observed game, the
visible screen may be only an observation; a history or belief state may be
needed to act Markovianly.

An action is an intervention available to the agent. A temperature reading is
not an action. Setting the heater level is.

A reward is the immediate scalar feedback used by the model. A return is the
time-combined target that the agent actually tries to make large.

## Worked Route

Consider a two-step hallway task. The agent starts at `left`. It can choose
`stay` or `move`. Choosing `move` reaches `right` and gives reward `0`.
Choosing `stay` remains at `left` and gives reward `1`. On the next step,
being at `right` gives reward `4`, while being at `left` gives reward `1`.
The episode then ends. Let `gamma = 1/2`.

If the agent chooses `stay` first, its return from time `0` is
`G_0 = 1 + (1/2)(1) = 3/2`.

If it chooses `move` first, its return is `G_0 = 0 + (1/2)(4) = 2`.

The immediate reward favors `stay`, but the return favors `move`. This is why
RL cannot be reduced to greedy one-step scoring. The right object is not the
largest reward now; it is the best action when future feedback is included.

The boundary case is also instructive. If the episode ended immediately after
the first reward, `stay` would be better. The same reward table changes meaning
when the horizon changes.

## Standard Workflow

1. Choose the time scale.
2. Specify what the agent observes or treats as state.
3. List admissible actions in each state.
4. Define rewards and termination.
5. Decide whether the objective is finite-horizon, discounted, or average
   reward.
6. Only then choose a prediction, planning, or control method.

This order prevents a common error: applying Q-learning or policy gradient to a
problem whose state, action, or reward has not been mathematically defined.

## Failure Modes

- Treating a data row as a state when no action changes later data.
- Optimizing immediate reward while claiming to optimize return.
- Ignoring terminal states, which can add phantom future rewards.
- Calling an observation a state when hidden history changes what should happen
  next.
- Letting reward encode the wrong behavior, so the agent solves the stated
  problem but not the intended one.

## Exercises

1. For a vending-machine restocking problem, identify states, actions, rewards,
   and one terminal condition.
2. Compute `G_0` for rewards `2, -1, 3` with `gamma = 1/2`.
3. Give a task that has actions and rewards but no state beyond the current
   arm choice. Explain why it is closer to a bandit problem.
4. Rewrite a supervised classification task so that it becomes an RL task. Name
   the new feedback loop.
5. Explain why reward design is part of the mathematical model, not a
   cosmetic implementation detail.

## Source Notes

- Primary index: `docs/reinforcement-learning-source-notes.md`.
- Local source family: `sources/reinforcement-learning/`.
- Source-backed targets: states, actions, returns.
- Rights posture: clean-room synthesis from indexed source notes; no restricted
  source cache prose is copied.

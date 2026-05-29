# Aquinas Style QA: Dynamic Programming

score: 17/20

## Scorecard

- Question form: asks what can be computed from a known MDP model.
- Objections: model-free confusion, stale values, ties, scale, and missing
  transition data are handled.
- Contrary: the chapter states DP is planning, not sampled learning.
- Main answer: the DP definition and policy improvement test control the route.
- Replies: the worked backup answers how a Bellman update becomes an algorithm.
- Logical flow: known model, algorithm families, worked backup, boundaries.
- Voice: practical and theorem-aware.
- Term control: evaluation, value iteration, policy iteration, planning, and
  learning remain distinct.

## Remaining Risk

The chapter does not include matrix linear-system policy evaluation; this is a
reasonable omission for the current pass.

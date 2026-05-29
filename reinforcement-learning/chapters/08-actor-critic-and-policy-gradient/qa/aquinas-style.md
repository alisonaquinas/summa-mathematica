# Aquinas Style QA: Actor Critic And Policy Gradient

score: 17/20

## Scorecard

- Question form: asks how to improve parameterized policies directly.
- Objections: deterministic-policy mismatch, variance, critic bias, actor-critic
  timescale, and monotonic-improvement overclaims are included.
- Contrary: the chapter rejects treating a critic as automatically correct.
- Main answer: the policy-gradient routing test controls the chapter.
- Replies: the baseline calculation replies to high-variance updates.
- Logical flow: direct policy need, definitions, REINFORCE update,
  actor-critic update, failures.
- Voice: compact and careful about assumptions.
- Term control: actor, critic, score, return, baseline, and TD error are
  separated.

## Remaining Risk

The chapter previews rather than proves the full policy gradient theorem; this
is acceptable for the current pass.

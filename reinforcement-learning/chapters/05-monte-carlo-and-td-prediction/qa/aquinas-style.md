# Aquinas Style QA: Monte Carlo And TD Prediction

score: 18/20

## Scorecard

- Question form: asks how to estimate values from samples without a model.
- Objections: terminal handling, off-policy samples, step size, bias-variance,
  and trace reset failures are included.
- Contrary: the chapter rejects treating MC and TD as interchangeable.
- Main answer: the sample-based prediction definition and update test answer
  the question.
- Replies: the same trajectory is updated both ways to show the distinction.
- Logical flow: model-free motivation, definitions, worked updates, traces,
  failures.
- Voice: concrete and update-centered.
- Term control: return, TD error, bootstrapping, trace, step size, and terminal
  value are controlled.

## Remaining Risk

No unresolved issue for the current pass.

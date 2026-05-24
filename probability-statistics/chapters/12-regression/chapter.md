---
title: Regression
status: tested
sources:
  - probability-statistics-repo-derived section 12
kg_deps:
  def:probability-statistics-regression: []
  thm:probability-statistics-regression-test:
    - def:probability-statistics-regression
exports:
  - def:probability-statistics-regression
  - thm:probability-statistics-regression-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use regression to solve probability and
statistics problems without reducing the topic to a formula label?

## Objections

One objection says that the chapter title already identifies the method.
Another says that numerical examples are secondary to the rule. A third says
that assumptions can be checked after the calculation.

## On The Contrary

Probability and statistics are model-dependent. A calculation teaches only when
the random mechanism, assumptions, computation, and interpretation are visible.

## Main Answer

> [!def] Probability Statistics Regression {#def:probability-statistics-regression}
> Simple linear regression models a response Y as beta_0+beta_1 x plus random error. Least squares chooses the line that minimizes squared residuals.

> [!thm] Probability Statistics Regression Test {#thm:probability-statistics-regression-test}
> A regression solution is complete when it inspects the data, fits the line, interprets slope and intercept, examines residuals, and limits prediction to a defensible range.
> [!proof]
> The target fixes the object. The object fixes the legal formulas. The
> computation gives a candidate answer, and the interpretation checks that the
> answer still refers to the original random experiment, data design, or
> parameter.

The load-bearing ideas are:

- scatterplots
- correlation
- least squares
- slope
- intercept
- residuals
- prediction
- assumptions

Correlation r measures linear association on a unitless scale. Regression estimates a conditional mean relationship and keeps units: slope is predicted change in Y per unit X.

For simple regression, b_1=S_xy/S_xx and b_0=ybar-b_1 xbar. The residual is e_i=y_i-yhat_i.

Residuals reveal curvature, outliers, changing spread, and model failures. Regression is not causation without design or strong assumptions.

Useful formulas and checks:

- $b_1=sum (x_i-xbar)(y_i-ybar) / sum (x_i-xbar)^2$
- $b_0=ybar-b_1 xbar$
- $residual e_i=y_i-yhat_i$

A compact teaching table:

| x hours studied | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| y quiz score | 55 | 60 | 65 | 75 |

> [!example] Routine computation {#ex:12-regression-routine}
> **Problem.** For data (1,55),(2,60),(3,65),(4,75), fit the least-squares line.
>
> **Setup.** xbar=2.5 and ybar=63.75.
>
> **Steps.**
>
> 1. S_xx=5.
> 2. S_xy=32.5.
> 3. b1=32.5/5=6.5.
> 4. b0=63.75-6.5*2.5=47.5.
>
> **Answer.** The fitted line is yhat=47.5+6.5x.
>
> **Check.** The slope means about 6.5 more quiz points per additional study hour in this dataset.
> [!example] Diagnostic check {#ex:12-regression-diagnostic}
> **Problem.** Using the fitted line, predict at x=10 and explain the risk.
>
> **Setup.** Observed x values range only from 1 to 4.
>
> **Steps.**
>
> 1. The arithmetic prediction is 47.5+6.5*10=112.5.
> 2. This is outside the data range and beyond the quiz-score scale.
> 3. Label it extrapolation.
>
> **Answer.** The numerical extrapolation is 112.5, but it is not credible for a bounded quiz score.
>
> **Check.** Least-squares arithmetic can be correct while the model use is wrong.

## Working Method

1. Plot or inspect paired data.
2. Compute or read slope and intercept.
3. Interpret coefficients with units.
4. Examine residuals for pattern, spread, and outliers.
5. Avoid causal or extrapolated claims unless design supports them.

## Common Failure Mode

The common error is treating a fitted line as causal proof. Association needs design and confounding checks before causal language.

## Replies

To the first objection: the topic label narrows the search, but the model and
assumptions choose the method. To the second: examples make the notation
operational. To the third: assumptions decide whether the answer is about the
stated problem at all.

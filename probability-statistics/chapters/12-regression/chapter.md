---
title: Regression
status: tested
sources:
  - probability-statistics-repo-derived section 12
  - openstax-introductory-statistics-2e regression and ANOVA
  - evans-rosenthal-probability-statistics relationship-model boundary
kg_deps:
  def:probability-statistics-regression: []
  def:probability-statistics-regression-inference:
    - def:probability-statistics-regression
  def:probability-statistics-anova-bridge:
    - def:probability-statistics-regression
  thm:probability-statistics-regression-test:
    - def:probability-statistics-regression
    - def:probability-statistics-regression-inference
    - def:probability-statistics-anova-bridge
exports:
  - def:probability-statistics-regression
  - def:probability-statistics-regression-inference
  - def:probability-statistics-anova-bridge
  - thm:probability-statistics-regression-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use regression as a statistical model rather than as only
a line-fitting formula?

## Objections

One objection says that once the least-squares line is computed, regression is
done. Another says that a high correlation proves causation. A third says that
ANOVA is separate from regression.

## On The Contrary

Regression models conditional means and residual variation. A fitted line is
usable only after coefficient interpretation, uncertainty, and residual checks.

## Main Answer

> [!def] Regression {#def:probability-statistics-regression}
> Simple linear regression models a response Y as beta_0+beta_1 x plus random error. Least squares chooses the line that minimizes squared residuals.

> [!def] Regression Inference {#def:probability-statistics-regression-inference}
> Regression inference uses the residual standard error and coefficient standard errors to test or estimate slopes and predictions under model assumptions.

> [!def] ANOVA Bridge {#def:probability-statistics-anova-bridge}
> ANOVA compares explained variation with residual variation; in regression, the same split measures how much variation the fitted model accounts for.

> [!thm] Regression Modeling Test {#thm:probability-statistics-regression-test}
> A regression solution is complete when it inspects the data, fits the model, interprets coefficients with units, gives uncertainty for the slope or prediction, checks residuals, and states whether causal or extrapolated claims are justified.
> [!proof]
> Least squares gives coefficients. Inference asks how variable those
> coefficients would be under repeated samples. Residuals test whether the
> fitted conditional-mean shape and constant-spread assumptions are plausible.
> ANOVA records the same idea as a variation split: model signal compared with
> leftover noise.

For simple regression, `b1=S_xy/S_xx` and `b0=ybar-b1*xbar`. The residual is
`e_i=y_i-yhat_i`. The residual standard error is
`s_e=sqrt(SSE/(n-2))`, and the slope standard error is `s_e/sqrt(S_xx)`. A slope
test uses `t=b1/SE(b1)` with `n-2` degrees of freedom for H0: beta1=0.

Regression diagnostics are visual and numerical:

| Check | Warning sign | Consequence |
| --- | --- | --- |
| scatterplot | curve or clusters | line may miss the mean pattern |
| residuals vs x | fan shape | changing variance |
| residuals vs x | curve | missing nonlinear term |
| residual size | single huge residual | outlier or data error |
| x range | prediction far outside data | extrapolation |

ANOVA language helps connect regression to grouped means. In a one-way ANOVA,
the F statistic compares between-group variation with within-group variation.
In simple regression, the regression F statistic compares variation explained
by x with residual variation. With one predictor, `F=t^2` for the slope test.

> [!example] Fit and residual table {#ex:12-regression-routine}
> **Problem.** For data (1,55),(2,60),(3,65),(4,75), fit the least-squares line and list residuals.
>
> **Setup.** xbar=2.5 and ybar=63.75.
>
> **Steps.**
>
> 1. S_xx=5 and S_xy=32.5.
> 2. b1=32.5/5=6.5.
> 3. b0=63.75-6.5*2.5=47.5.
> 4. Fitted values are 54.0, 60.5, 67.0, 73.5.
> 5. Residuals are 1.0, -0.5, -2.0, 1.5.
>
> **Answer.** The fitted line is yhat=47.5+6.5x, with residuals that sum to 0.
>
> **Check.** The slope means about 6.5 more quiz points per additional study hour in this dataset.

> [!example] Slope inference {#ex:12-regression-inference}
> **Problem.** For n=20, suppose a fitted slope is b1=2.4, S_xx=90, and residual standard error is s_e=4.0. Test H0: beta1=0.
>
> **Setup.** SE(b1)=s_e/sqrt(S_xx).
>
> **Steps.**
>
> 1. SE(b1)=4/sqrt(90)=0.422.
> 2. t=2.4/0.422=5.69.
> 3. Use df=18.
> 4. A two-sided p-value is very small.
>
> **Answer.** There is strong evidence that the linear slope differs from 0, assuming the regression model checks are acceptable.
>
> **Check.** The test supports association, not causation by itself.

> [!example] ANOVA bridge {#ex:12-regression-anova}
> **Problem.** A one-predictor regression has SSR=180 and SSE=120 with n=18. Compute the regression F statistic.
>
> **Setup.** Use df_model=1 and df_error=n-2=16.
>
> **Steps.**
>
> 1. MSR=SSR/1=180.
> 2. MSE=SSE/16=7.5.
> 3. F=180/7.5=24.
>
> **Answer.** The model explains much more variation per degree of freedom than the residual variation.
>
> **Check.** With one predictor, the corresponding slope t statistic would satisfy t^2=24.

> [!example] Diagnostic check {#ex:12-regression-diagnostic}
> **Problem.** Using yhat=47.5+6.5x, predict at x=10 and explain the risk.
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

1. Inspect a scatterplot or table before fitting.
2. Compute or read slope, intercept, fitted values, and residuals.
3. Interpret coefficients with units and scope.
4. Use standard errors, t tests, intervals, or ANOVA when inference is required.
5. Check residual pattern, spread, outliers, leverage, and extrapolation.

## Common Failure Mode

The common error is reporting only the fitted equation. A regression report must
also include uncertainty and diagnostics. A line with poor residual behavior is
a warning, not a final explanation.

## Replies

To the first objection: fitting is only the first step. To the second:
correlation and slope measure association, not automatic causation. To the
third: ANOVA and regression share the same variation-accounting logic.

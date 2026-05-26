---
title: Linear Models
status: tested
sources:
  - algebra-foundations-repo-derived ch.5
kg_deps:
  def:algebra-foundations-linear-models:
    - def:algebra-foundations-function
    - def:slope-rate-of-change
    - def:linear-model-forms
  thm:algebra-foundations-linear-models-test:
    - def:algebra-foundations-linear-models
    - def:slope-rate-of-change
    - def:interpolation-and-extrapolation
exports:
  - def:algebra-foundations-linear-models
  - def:slope-rate-of-change
  - def:linear-model-forms
  - def:interpolation-and-extrapolation
  - thm:algebra-foundations-linear-models-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner build, interpret, and check a linear model rather than
merely fit numbers into a line formula?

## Learning Targets

- Interpret slope as a constant rate of change with units.
- Interpret an intercept as an initial value, baseline, or coordinate crossing
  only when the context permits it.
- Move among slope-intercept, point-slope, and standard forms of a line.
- Build an exact linear model from two points or a nearly linear model from
  summarized data.
- Use a given line of fit or regression line to predict from scattered data.
- Interpret residuals as vertical prediction errors and use them to judge fit.
- Use parallel and perpendicular slope conditions.
- Distinguish interpolation from extrapolation and state prediction limits.
- Check a proposed model against known points and contextual units.

## Prerequisites

This chapter uses functions, tables, graph reading, domain language, and
function notation from the previous chapter. It also uses one-variable equation
solving, signed arithmetic, and interval notation from earlier chapters.

## Objections

One objection says that all lines are governed by \(y=mx+b\), so there is
little to learn beyond finding \(m\) and \(b\). Another objection says that a
linear model is just an equation; the surrounding units and context are extra
words rather than mathematics.

## On The Contrary

The same equation can make different claims when its variables and units
change. A line is a model only after its inputs, outputs, rate, intercept, and
domain of reasonable use have been named.

## Main Answer

> [!def] Linear Models Anchor {#def:algebra-foundations-linear-models}
> In Algebra Foundations, a linear model is a function whose output changes by
> a constant amount for each one-unit change in the input. A model statement
> must name the input variable, output variable, units, equation, and intended
> range of use.

The useful habit is to separate six questions before using a formula.

| Piece | What to ask |
|-------|-------------|
| Input | What does \(x\) measure, and in what units? |
| Output | What does \(y\) or \(f(x)\) measure, and in what units? |
| Rate | What output change occurs for one input unit? |
| Intercept | What value is predicted when the input is \(0\), and is that meaningful? |
| Form | Which equation form best matches the information given? |
| Check | Does the equation reproduce known data and respect the context? |

> [!def] Slope As Rate Of Change {#def:slope-rate-of-change}
> The slope of a nonvertical line through two points
> \((x_1,y_1)\) and \((x_2,y_2)\), with \(x_1\ne x_2\), is
> \[
> m=\frac{y_2-y_1}{x_2-x_1}.
> \]
> In a model, the units of \(m\) are output units per input unit.

Slope is not merely "rise over run." In a context, it is a rate. If \(x\) is
time in hours and \(y\) is distance in miles, then a slope of \(48\) means
\(48\) miles per hour. If \(x\) is time in weeks and \(y\) is account balance
in dollars, then a slope of \(-35\) means the balance decreases by \(35\)
dollars per week.

The \(y\)-intercept is the output predicted at input \(0\). This may represent
an initial amount, as when \(t=0\) is the start of an experiment. It may also be
only a graph crossing outside the reasonable context, as when \(x=0\) pounds of
material is not part of a pricing agreement that begins at \(10\) pounds.

> [!def] Forms Of A Linear Model {#def:linear-model-forms}
> A nonvertical linear model may be written in several equivalent forms:
> slope-intercept form \(y=mx+b\), point-slope form
> \(y-y_1=m(x-x_1)\), and standard form \(Ax+By=C\), where \(A\),
> \(B\), and \(C\) are constants and \(A\) and \(B\) are not both zero.

Each form emphasizes different information.

| Form | Best use |
|------|----------|
| \(y=mx+b\) | slope and intercept are visible |
| \(y-y_1=m(x-x_1)\) | slope and one data point are known |
| \(Ax+By=C\) | intercepts, comparisons, or integer coefficients are useful |

For a vertical line, the equation has the form \(x=c\). It is not a function of
\(x\), so it is not a linear function model \(y=f(x)\), though it is still a
line in the coordinate plane.

Parallel nonvertical lines have equal slopes. Perpendicular nonvertical lines
have slopes whose product is \(-1\). Thus a line perpendicular to slope
\(3/4\) has slope \(-4/3\). Horizontal and vertical lines are perpendicular to
each other, but the vertical line has no slope.

> [!def] Interpolation And Extrapolation {#def:interpolation-and-extrapolation}
> Interpolation uses a model to predict within the input interval where the
> data or stated assumptions were observed. Extrapolation predicts outside that
> interval. Extrapolation requires a warning because the constant-rate
> assumption may stop being reasonable.

Exact two-point modeling is different from fitting a trend to imperfect data.
When two points are declared exact and have different \(x\)-values, one line
passes through both. When a data set is only approximately linear, an Algebra
Foundations model may use a stated representative rate, but the answer should
say that the line summarizes a trend rather than proves every data point.

> [!def] Line Of Fit And Residual {#def:line-of-fit-residual}
> A line of fit, including a given regression line, summarizes the linear trend
> of scattered data. A residual is
> \[
> \text{actual output}-\text{predicted output}.
> \]
> Small residuals with no clear pattern support a linear summary. Large or
> patterned residuals warn that the line is a weak model.

At this level, a learner does not need to compute a least-squares regression
line by hand. The important algebra-foundations skills are to use a given line,
interpret its slope and intercept, calculate predictions, and compare actual
values with predicted values. A fitted line need not pass through every point.
That is the difference between an exact constraint and a statistical summary.

For example, suppose a scatter plot records hours studied \(h\) and quiz score
\(S\), and a calculator reports the line
\[
S=7.4h+51.
\]
The slope says the fitted score rises by about \(7.4\) points per additional
study hour. If \(h=3\), the fitted prediction is \(73.2\). If the actual score
was \(69\), the residual is \(69-73.2=-4.2\), so the line overpredicted that
student by \(4.2\) points.

### Working Method

1. Define the input and output variables with units.
2. Decide whether the line is exact, contextual, or a trend summary.
3. Compute slope from two points or use the given rate.
4. Choose point-slope form when a known point is available; convert forms only
   after the meaning is clear.
5. Interpret slope and intercept in words.
6. Check the model against known points and state the reasonable prediction
   domain.
7. For scattered data, compute at least one residual and decide whether the
   line is an exact model, a useful fit, or a poor fit.

> [!example] Building a line from two exact points {#ex:linear-model-two-points}
> **Problem.** A water tank contains \(18\) gallons after \(2\) minutes and
> \(42\) gallons after \(8\) minutes. Assume the amount changes linearly. Let
> \(t\) be minutes after measuring begins and let \(W(t)\) be gallons of water.
> Find the model and interpret its slope.
> **Setup.** The two points are \((2,18)\) and \((8,42)\).
> **Steps.**
> 1. Compute the slope:
>    \[
>    m=\frac{42-18}{8-2}=\frac{24}{6}=4.
>    \]
> 2. Use point-slope form with \((2,18)\):
>    \[
>    W-18=4(t-2).
>    \]
> 3. Convert to slope-intercept form:
>    \[
>    W(t)=4t+10.
>    \]
> 4. Check \(t=8\): \(4(8)+10=42\).
> **Answer.** \(W(t)=4t+10\). The tank gains \(4\) gallons per minute, and
> the model predicts \(10\) gallons at \(t=0\).
> **Check.** Both given points satisfy the equation, and the slope units are
> gallons per minute.

> [!example] Interpreting slope, intercept, and prediction domain {#ex:linear-model-context-units}
> **Problem.** A repair service charges a fixed visit fee plus an hourly labor
> charge. A \(2\)-hour job costs \(155\) dollars, and a \(5\)-hour job costs
> \(290\) dollars. Let \(h\) be labor hours and let \(C(h)\) be cost in
> dollars. Build a linear model and say what predictions are reasonable.
> **Setup.** The points are \((2,155)\) and \((5,290)\).
> **Steps.**
> 1. Compute the slope:
>    \[
>    m=\frac{290-155}{5-2}=45.
>    \]
> 2. Write \(C=45h+b\). Use \((2,155)\):
>    \[
>    155=45(2)+b,\quad b=65.
>    \]
> 3. The model is \(C(h)=45h+65\).
> 4. Interpolate at \(h=4\): \(C(4)=245\).
> **Answer.** The hourly labor charge is \(45\) dollars per hour, and the
> fixed visit fee is \(65\) dollars. A \(4\)-hour job is predicted to cost
> \(245\) dollars. Predictions for small positive job lengths near the observed
> values are more justified than predictions for, say, \(80\) hours.
> **Check.** The slope has dollars-per-hour units, the intercept has dollars
> units, and both original costs are reproduced.

> [!example] Choosing a representative line for nearly linear data {#ex:linear-model-trend-summary}
> **Problem.** A student records the following table for a cooling drink.
>
> | minutes | 0 | 5 | 10 | 15 |
> |--------:|--:|--:|---:|---:|
> | degrees Celsius | 82 | 70 | 59 | 49 |
>
> Use the first and last readings to make a simple linear trend model. Then
> predict the temperature at \(12\) minutes and describe one limitation.
> **Setup.** Let \(t\) be minutes and \(T(t)\) be degrees Celsius.
> **Steps.**
> 1. Use \((0,82)\) and \((15,49)\):
>    \[
>    m=\frac{49-82}{15-0}=-\frac{33}{15}=-2.2.
>    \]
> 2. Since \(T(0)=82\), use \(T(t)=82-2.2t\).
> 3. Predict \(T(12)=82-2.2(12)=55.6\).
> **Answer.** The trend model is \(T(t)=82-2.2t\), and it predicts about
> \(55.6^\circ\)C at \(12\) minutes.
> **Check.** This is a trend through the endpoint readings, not proof that the
> drink cools by exactly \(2.2^\circ\)C every minute.

> [!example] Using a given regression line {#ex:linear-model-regression-line}
> **Problem.** A scatter plot compares advertising spend \(x\), in thousands
> of dollars, with weekly sales \(S\), in thousands of dollars. A regression
> line is
> \[
> S=2.8x+41.
> \]
> Interpret the slope, predict sales for \(x=6\), and classify a prediction
> at \(x=30\) if the observed data used \(1\le x\le 10\).
> **Setup.** The line is a fitted trend, not an exact rule through every data
> point.
> **Steps.**
> 1. The slope \(2.8\) means the fitted sales increase by \(2.8\) thousand
>    dollars for each additional thousand dollars of advertising.
> 2. Predict at \(x=6\):
>    \[
>    S=2.8(6)+41=57.8.
>    \]
> 3. Since \(6\) lies between \(1\) and \(10\), that prediction is
>    interpolation.
> 4. Since \(30\) lies outside the observed range, a prediction at \(x=30\) is
>    extrapolation.
> **Answer.** The model predicts \(57.8\) thousand dollars of weekly sales at
> \(6\) thousand dollars of advertising. A prediction at \(30\) thousand
> dollars is extrapolation and needs new evidence.
> **Check.** The slope and output units are both in thousands of dollars, so
> the interpretation must keep the two roles separate.

> [!example] Residuals and fit quality {#ex:linear-model-residual-check}
> **Problem.** A fitted line for delivery time is \(T=4.5d+12\), where \(d\)
> is distance in miles and \(T\) is minutes. For three deliveries the data are
> \((2,22)\), \((6,41)\), and \((9,70)\). Compute residuals and comment on
> fit quality.
> **Setup.** Residual equals actual minus predicted.
> **Steps.**
> 1. At \(d=2\), the line predicts \(4.5(2)+12=21\); residual \(22-21=1\).
> 2. At \(d=6\), the line predicts \(4.5(6)+12=39\); residual \(41-39=2\).
> 3. At \(d=9\), the line predicts \(4.5(9)+12=52.5\); residual
>    \(70-52.5=17.5\).
> 4. The last residual is much larger than the first two.
> **Answer.** The residuals are \(1\), \(2\), and \(17.5\) minutes. The fitted
> line describes the first two deliveries reasonably but underpredicts the
> 9-mile delivery badly, so the fit is questionable for that point or range.
> **Check.** A fitted line can be useful without hitting every point, but a
> large residual is evidence that the model has limits.

> [!thm] Linear Models Test {#thm:algebra-foundations-linear-models-test}
> A solution about a linear model is complete when it defines the variables and
> units, computes or states the constant rate, chooses an equation form suited
> to the data, interprets slope and intercept, checks known points or
> residuals, and states whether the prediction is interpolation,
> extrapolation, or outside the model's reasonable use.
> [!proof]
> The variables and units determine what the equation claims. The constant rate
> is the property that makes the model linear. The equation form is only a
> representation, so converting forms must preserve the same line and the same
> context. Checking known points verifies the algebra. Interpolation and
> extrapolation identify whether the final prediction remains within the
> evidence used to justify the model.

## Common Failure Modes

- Reporting a slope without units.
- Treating every \(y\)-intercept as physically meaningful.
- Using \(y=mx+b\) before defining what \(x\) and \(y\) measure.
- Calling a prediction exact when the data are only approximately linear.
- Expecting a regression line to pass through every scatter-plot point.
- Treating residuals as horizontal errors instead of actual minus predicted
  output.
- Extrapolating far outside the observed domain without a warning.
- Confusing parallel slopes with perpendicular slopes.
- Treating a vertical line as a function of \(x\).

## Practice Directions

- Build a linear model from two exact points and check both points.
- Interpret slope and intercept in complete contextual sentences.
- Convert between slope-intercept, point-slope, and standard forms.
- Decide whether a prediction is interpolation or extrapolation.
- Use a given regression line to make a prediction and compute a residual.
- Decide whether residuals make a linear fit reasonable or suspicious.
- Compare parallel and perpendicular slopes.
- Diagnose a model whose units or domain do not match its context.

## Replies

To the first objection: \(y=mx+b\) is useful, but it is not the whole subject.
The model also requires variables, units, a domain of use, and a check against
the data. To the second: context is mathematical because it fixes the meaning
of the variables and decides which predictions the equation is allowed to make.

---
title: Exponential Models
status: tested
sources:
  - algebra-foundations-repo-derived ch.10
kg_deps:
  def:exponential-function:
    - def:algebra-foundations-exponential-models
  def:exponential-growth-and-decay:
    - def:exponential-function
  def:discrete-exponential-model:
    - def:exponential-growth-and-decay
  def:continuous-exponential-model:
    - def:exponential-growth-and-decay
  def:doubling-time-and-half-life:
    - def:exponential-growth-and-decay
  def:compound-interest-model:
    - def:discrete-exponential-model
    - def:continuous-exponential-model
  def:exponential-transformation:
    - def:exponential-function
  def:exponential-data-fitting:
    - def:exponential-function
    - def:interpolation-and-extrapolation
  thm:two-point-exponential-parameter-test:
    - def:discrete-exponential-model
  thm:exponential-model-verification-test:
    - thm:two-point-exponential-parameter-test
    - def:continuous-exponential-model
  thm:algebra-foundations-exponential-models-test:
    - thm:exponential-model-verification-test
    - def:compound-interest-model
    - def:doubling-time-and-half-life
exports:
  - def:algebra-foundations-exponential-models
  - def:exponential-function
  - def:exponential-growth-and-decay
  - def:discrete-exponential-model
  - def:continuous-exponential-model
  - def:doubling-time-and-half-life
  - def:compound-interest-model
  - def:exponential-transformation
  - def:exponential-data-fitting
  - thm:two-point-exponential-parameter-test
  - thm:exponential-model-verification-test
  - thm:algebra-foundations-exponential-models-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner build and use exponential models without treating every fast-changing quantity as the same formula?

## Learning Targets

- Identify an exponential function by its base, initial value, and constant multiplicative change.
- Classify growth and decay from the base or continuous rate.
- Derive a discrete exponential model from an initial value and one later data point.
- Compare discrete models \(A_0b^t\) with continuous models \(A_0e^{kt}\).
- Use compound interest, doubling time, and half-life formulas with correct units.
- Describe transformations and horizontal asymptotes of exponential graphs.
- Verify that a model reproduces the data used to build it.
- Interpret a given exponential fit or log-transformed trend with residuals and prediction warnings.
- State prediction limits, especially for extrapolation and for data that do not show a constant factor.

## Prerequisites

This chapter uses exponent laws, rational exponents, function notation, graph transformations, percent rates, and equation checking. It does not require logarithm laws as a topic of study. When a time must be found from an exponential equation, the chapter uses exact model forms or states the needed equation without developing logarithmic technique.

## Objections

One objection says that exponential models are just formulas to memorize: \(ab^t\), \(Pe^{rt}\), and compound interest.

Another objection says that if a quantity is increasing, an exponential model is always a reasonable prediction tool.

## On The Contrary

An exponential model is not defined by increase alone. It is defined by constant multiplicative change over equal input intervals.

## Main Answer

> [!def] Exponential Models {#def:algebra-foundations-exponential-models}
> An exponential model represents a quantity whose equal input steps multiply the output by a constant factor. The model must state the initial value, the growth or decay factor, the time unit, and the interval over which predictions are meant to be used.

> [!def] Exponential Function {#def:exponential-function}
> An exponential function has the form \(f(t)=ab^t\), where \(a \ne 0\), \(b>0\), and \(b \ne 1\). The number \(a=f(0)\) is the initial value, and \(b\) is the factor applied for each one-unit increase in \(t\).

The base \(b\) carries the model's meaning. If \(b=1.08\), the quantity is multiplied by \(1.08\) each time unit, so it grows by \(8\%\) per time unit. If \(b=0.72\), the quantity is multiplied by \(0.72\) each time unit, so it loses \(28\%\) of its current amount per time unit.

| Form | Meaning | Growth or decay |
|------|---------|-----------------|
| \(A(t)=A_0b^t\) | discrete factor \(b\) per time unit | growth if \(b>1\), decay if \(0<b<1\) |
| \(A(t)=A_0(1+r)^t\) | rate \(r\) per time unit | growth if \(r>0\), decay if \(-1<r<0\) |
| \(A(t)=A_0e^{kt}\) | continuous rate constant \(k\) | growth if \(k>0\), decay if \(k<0\) |

> [!def] Exponential Growth And Decay {#def:exponential-growth-and-decay}
> Exponential growth multiplies by a factor greater than \(1\) over each equal time step. Exponential decay multiplies by a factor between \(0\) and \(1\) over each equal time step.

### Discrete Models From Data

> [!def] Discrete Exponential Model {#def:discrete-exponential-model}
> A discrete exponential model has the form \(A(t)=A_0b^t\), where \(t\) counts equal time steps and \(b\) is the multiplier for one step.

If \(A(0)=A_0\) and \(A(n)=A_n\), then the factor \(b\) must satisfy \(A_0b^n=A_n\). Thus \(b=(A_n/A_0)^{1/n}\), provided \(A_0 \ne 0\) and the model is meaningful for the data.

> [!thm] Two Point Exponential Parameter Test {#thm:two-point-exponential-parameter-test}
> A two-point discrete exponential model through \((0,A_0)\) and \((n,A_n)\), with positive data and \(n>0\), is \(A(t)=A_0((A_n/A_0)^{1/n})^t\). It is acceptable only when the derived factor is interpreted in the chosen time unit and the model reproduces both data points.
> [!proof]
> Substituting \(t=0\) gives \(A(0)=A_0b^0=A_0\). Substituting \(t=n\) gives \(A(n)=A_0b^n\). Solving the second condition for a positive base gives \(b=(A_n/A_0)^{1/n}\). Checking both substitutions verifies that the parameter came from the data rather than from a memorized pattern.

> [!example] Build a discrete growth model {#ex:build-discrete-growth-model}
> **Problem.** A culture has \(500\) cells at \(t=0\) hours and \(864\) cells after \(3\) hours. Build a discrete exponential model with \(t\) in hours.
> **Setup.** Use \(A(t)=A_0b^t\) because the task asks for a factor per equal hour.
> **Steps.**
> 1. The initial value is \(A_0=500\).
> 2. The later data point gives \(500b^3=864\).
> 3. Divide by \(500\): \(b^3=1.728\).
> 4. Take the positive cube root: \(b=1.2\).
> 5. The model is \(A(t)=500(1.2)^t\).
> **Answer.** \(A(t)=500(1.2)^t\), with growth factor \(1.2\) per hour, meaning \(20\%\) growth per hour.
> **Check.** \(A(0)=500\), and \(A(3)=500(1.2)^3=864\), so the model reproduces the given data.

### Continuous Models

> [!def] Continuous Exponential Model {#def:continuous-exponential-model}
> A continuous exponential model has the form \(A(t)=A_0e^{kt}\). The constant \(k\) is the continuous rate constant per time unit; \(k>0\) gives growth and \(k<0\) gives decay.

The discrete and continuous forms are connected but not identical. A discrete base \(b\) per unit time corresponds to \(b=e^k\). In algebra foundations, it is enough to read the sign and units correctly: \(k=0.04\) means continuous growth at rate constant \(0.04\) per time unit, while \(k=-0.04\) means continuous decay.

> [!example] Interpret a continuous decay model {#ex:continuous-decay-interpretation}
> **Problem.** Interpret \(A(t)=120e^{-0.18t}\), where \(t\) is measured in days.
> **Setup.** This is a continuous exponential model because the base is \(e\).
> **Steps.**
> 1. The initial value is \(A(0)=120e^0=120\).
> 2. The rate constant is \(k=-0.18\) per day.
> 3. Since \(k<0\), the model describes decay.
> 4. The amount stays positive and approaches \(0\) as \(t\) increases.
> **Answer.** The model starts at \(120\) units and continuously decays with rate constant \(-0.18\) per day.
> **Check.** At \(t=0\), the model gives the stated initial amount; the negative exponent makes later values smaller than \(120\).

### Compound Interest

> [!def] Compound Interest Model {#def:compound-interest-model}
> For principal \(P\), annual decimal rate \(r\), compounding \(n\) times per year, and time \(t\) in years, the compound interest model is \(A=P(1+r/n)^{nt}\). Continuous compounding is modeled by \(A=Pe^{rt}\).

The rate \(r\) must be written as a decimal. The exponent \(nt\) counts the number of compounding periods, not the number of years. Monthly compounding has \(n=12\), quarterly compounding has \(n=4\), and annual compounding has \(n=1\).

> [!example] Compare discrete and continuous interest {#ex:compound-interest-comparison}
> **Problem.** Find the amount from \(\$2000\) invested for \(4\) years at \(6\%\) annual interest compounded quarterly, and state the continuous-compounding model for the same \(P,r,t\).
> **Setup.** Quarterly compounding uses \(P=2000\), \(r=0.06\), \(n=4\), and \(t=4\).
> **Steps.**
> 1. Substitute into \(A=P(1+r/n)^{nt}\): \(A=2000(1+0.06/4)^{4\cdot 4}\).
> 2. Simplify the period factor: \(1+0.06/4=1.015\).
> 3. Count periods: \(4\cdot 4=16\).
> 4. The quarterly model gives \(A=2000(1.015)^{16}\), about \(\$2537.97\).
> 5. The continuous model with the same annual rate is \(A=2000e^{0.06\cdot 4}\).
> **Answer.** Quarterly compounding gives about \(\$2537.97\). Continuous compounding is represented by \(A=2000e^{0.24}\), about \(\$2542.50\).
> **Check.** The quarterly exponent is \(16\) periods, while the continuous exponent uses \(rt=0.24\); the two formulas are not interchangeable.

### Doubling Time And Half-Life

> [!def] Doubling Time And Half-Life {#def:doubling-time-and-half-life}
> A doubling-time model multiplies by \(2\) every fixed time interval: \(A(t)=A_0 2^{t/D}\). A half-life model multiplies by \(1/2\) every fixed time interval: \(A(t)=A_0(1/2)^{t/H}\).

Doubling time \(D\) and half-life \(H\) are time units, not rates. A population that doubles every \(5\) hours has factor \(2\) over \(5\) hours, not factor \(5\). A substance with half-life \(8\) years keeps half of its current amount every \(8\) years, not a fixed number of grams.

> [!example] Half-life prediction with units {#ex:half-life-prediction}
> **Problem.** A \(96\)-gram sample has half-life \(6\) years. Model the amount remaining after \(18\) years.
> **Setup.** Use \(A(t)=A_0(1/2)^{t/H}\) with \(A_0=96\), \(H=6\), and \(t\) in years.
> **Steps.**
> 1. Substitute the data: \(A(t)=96(1/2)^{t/6}\).
> 2. Evaluate at \(t=18\): \(A(18)=96(1/2)^{18/6}\).
> 3. Simplify the exponent: \(18/6=3\).
> 4. Three half-lives leave \(96(1/2)^3=12\).
> **Answer.** \(A(t)=96(1/2)^{t/6}\), and \(12\) grams remain after \(18\) years.
> **Check.** The elapsed time is exactly three half-life intervals, so the amount halves from \(96\) to \(48\), then \(24\), then \(12\).

### Transformations And Asymptotes

> [!def] Exponential Transformation {#def:exponential-transformation}
> A transformed exponential function has the form \(g(t)=a b^{t-h}+c\). The graph is shifted horizontally by \(h\), scaled and possibly reflected by \(a\), shifted vertically by \(c\), and has horizontal asymptote \(y=c\).

For \(f(t)=ab^t\), the horizontal asymptote is \(y=0\). The graph approaches this line but does not cross it because \(b^t\) is always positive. A vertical shift changes the asymptote to \(y=c\).

> [!example] Graph features from a transformed model {#ex:transformed-exponential-features}
> **Problem.** Describe the key features of \(g(t)=3(2)^{t-1}-4\).
> **Setup.** Compare with \(g(t)=a b^{t-h}+c\).
> **Steps.**
> 1. The base is \(2\), so the graph has exponential growth shape.
> 2. The shift \(t-1\) moves the basic graph \(1\) unit right.
> 3. The vertical shift is \(-4\), so the horizontal asymptote is \(y=-4\).
> 4. The value at \(t=1\) is \(3(2)^0-4=-1\), giving a convenient point.
> **Answer.** The graph grows, is shifted right \(1\), is shifted down \(4\), has horizontal asymptote \(y=-4\), and passes through \((1,-1)\).
> **Check.** As \(t\) becomes very negative, \(2^{t-1}\) approaches \(0\), so \(g(t)\) approaches \(-4\).

### Fitting And Noisy Data

> [!def] Exponential data fitting {#def:exponential-data-fitting}
> Exponential data fitting uses an exponential model as an approximate trend
> for positive data that are close to constant-ratio behavior. A fitted model
> must be checked with residuals, not merely with the fact that the outputs
> increase.

At this level, the fitting workflow usually starts from given regression
output or from a supplied log-transformed line. If a calculator reports
\(A(t)=a b^t\), read \(a\) as the fitted initial value and \(b\) as the fitted
one-step multiplier. Then compute residuals \(y-\hat y\) at the data points.
Small residuals with no obvious pattern support the model locally; patterned
residuals or changing ratios warn that the exponential formula is only a weak
summary.

> [!example] Read an exponential fit with residuals {#ex:exponential-fit-residuals}
> **Problem.** A data set gives \((t,y)=(0,52),(1,64),(2,81),(3,101)\). A
> calculator reports the exponential fit \(\hat y=51.5(1.25)^t\). Compute
> fitted values and residuals, then state whether this is an exact model.
> **Setup.** Use residual \(y-\hat y\). Exact exponential data would have zero
> residuals at all listed points.
> **Steps.**
> 1. At \(t=0\), \(\hat y=51.5\), so the residual is \(52-51.5=0.5\).
> 2. At \(t=1\), \(\hat y=64.375\), so the residual is \(64-64.375=-0.375\).
> 3. At \(t=2\), \(\hat y\approx 80.47\), so the residual is about \(0.53\).
> 4. At \(t=3\), \(\hat y\approx 100.59\), so the residual is about \(0.41\).
> 5. The residuals are small, but not all zero, so the formula is a fitted
>    trend rather than an exact data law.
> **Answer.** The fit is locally reasonable for these data, with multiplier
> \(1.25\) per time step, but it is approximate and should not be extrapolated
> far without more evidence.
> **Check.** The residual table tests the model against the actual data instead
> of accepting the exponential form by appearance.

### Model Verification And Limits

> [!thm] Exponential Model Verification Test {#thm:exponential-model-verification-test}
> Exponential modeling work is complete only when it identifies the model type, derives parameters from the stated data, interprets the factor or rate with units, and verifies the model against the data before making predictions.
> [!proof]
> Model type determines the formula. The data determine the parameters. Units give the parameters meaning. Substitution into the original data checks whether the chosen parameters actually fit the stated conditions. Without that check, a formula may be exponential in shape but unrelated to the problem.

Exponential prediction is strongest near the data interval and weakest when extrapolated far outside it. If observed outputs have additive changes instead of multiplicative changes, a linear model may be more appropriate. If the multiplier itself changes systematically, a different model may be needed.

> [!example] Diagnose a non-exponential data claim {#ex:diagnose-non-exponential-data}
> **Problem.** A table gives \(t=0,1,2,3\) and \(A=10,16,22,28\). A student claims the data are exponential because the amount increases quickly. Diagnose the claim.
> **Setup.** Exponential data should have a constant ratio over equal time steps.
> **Steps.**
> 1. Compute ratios: \(16/10=1.6\), \(22/16=1.375\), and \(28/22\approx 1.273\).
> 2. The ratios are not constant.
> 3. Compute differences: \(16-10=6\), \(22-16=6\), and \(28-22=6\).
> 4. Constant differences support a linear model over this table, not an exponential one.
> **Answer.** The student's claim is not supported. The table shows constant additive change, not constant multiplicative change.
> **Check.** The model-type test rejects the exponential claim before any exponential formula is chosen.

> [!thm] Exponential Models Test {#thm:algebra-foundations-exponential-models-test}
> Work with exponential models is complete when it states the model type, identifies the base or rate, interprets growth or decay with units, records the asymptote when graphing, verifies the model against the given data, and names any prediction limits.
> [!proof]
> The model type separates discrete, continuous, compound-interest, half-life, and transformed graph tasks. The base or rate determines growth or decay. Units prevent misreading a factor as a time or a time as a rate. The asymptote records the graph's limiting behavior. Data checks confirm the model. Prediction limits prevent the formula from being treated as a universal law outside the supported context.

## Common Failure Modes

- Treating every increasing data set as exponential.
- Calling \(b=0.8\) a \(0.8\%\) decrease instead of a \(20\%\) decrease.
- Confusing \(A_0b^t\) with \(A_0e^{kt}\) without interpreting the base or rate.
- Using percent rates in compound interest without converting to decimals.
- Using \(nt\) as years instead of compounding periods.
- Treating half-life or doubling time as a fixed amount added or subtracted.
- Forgetting the shifted horizontal asymptote \(y=c\) in \(a b^{t-h}+c\).
- Extrapolating far beyond the data without warning that the model may fail.

## Practice Directions

- First decide whether the task is discrete growth/decay, continuous growth/decay, compound interest, half-life or doubling time, or graph transformation.
- Write the general model before substituting numbers.
- Derive the base, rate, or time parameter from the data rather than guessing it.
- Interpret each parameter in its own unit.
- Check the model at the original data points before using it for a new prediction.
- State whether the prediction is interpolation, near-term extrapolation, or unsupported extrapolation.

## Replies

To the first objection: formulas are useful only after the model type is known. The same words "growth" and "rate" can lead to \(A_0b^t\), \(A_0e^{kt}\), \(P(1+r/n)^{nt}\), or \(A_0 2^{t/D}\), and each has different parameters.

To the second objection: increase alone does not define an exponential model. Constant ratios over equal intervals are the algebraic evidence; without them, the model may be linear, logistic, seasonal, noisy, or unsupported.

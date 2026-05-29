---
title: Estimation
status: tested
sources:
  - probability-statistics-repo-derived ch.9
  - evans-rosenthal-probability-statistics likelihood boundary
  - openstax-introductory-statistics-2e standard-error alignment
kg_deps:
  def:probability-statistics-estimation: []
  def:probability-statistics-sufficient-statistic:
    - def:probability-statistics-estimation
  thm:probability-statistics-estimation-test:
    - def:probability-statistics-estimation
    - def:probability-statistics-sufficient-statistic
exports:
  - def:probability-statistics-estimation
  - def:probability-statistics-sufficient-statistic
  - thm:probability-statistics-estimation-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use estimation to solve probability and
statistics problems without reducing the topic to a formula label?

## Objections

One objection says that the chapter title already identifies the method.
Another says that numerical examples are secondary to the rule. A third says
that assumptions can be checked after the calculation.

## On The Contrary

Probability and statistics are model-dependent. A calculation teaches only when
the random mechanism, assumptions, computation, and interpretation are visible.

## Main Answer

> [!def] Probability Statistics Estimation {#def:probability-statistics-estimation}
> Estimation uses a statistic computed from data to learn an unknown parameter. Quality is judged by bias, variance, mean squared error, likelihood behavior, and standard error.

> [!def] Sufficient Statistic {#def:probability-statistics-sufficient-statistic}
> A sufficient statistic captures all sample information about a parameter within a chosen model.

> [!thm] Probability Statistics Estimation Test {#thm:probability-statistics-estimation-test}
> An estimation solution is complete when it states the parameter, defines the estimator, computes or approximates sampling behavior, and interprets uncertainty rather than only reporting a point estimate.
> [!proof]
> The target fixes the object. The object fixes the legal formulas. The
> computation gives a candidate answer, and the interpretation checks that the
> answer still refers to the original random experiment, data design, or
> parameter.

The load-bearing ideas are:

- parameters
- statistics
- bias
- variance
- MSE
- likelihood
- MLE
- standard error

A parameter is fixed inside the model; a statistic varies from sample to sample. For Bernoulli data, p is unknown while phat=X/n is the observed sample proportion.

Bias is E[thetahat]-theta. Mean squared error is Var(thetahat)+Bias(thetahat)^2, so an unbiased estimator can still be noisy.

Likelihood treats observed data as fixed and the parameter as variable. Maximum likelihood chooses the value that makes the observed data most probable. For Bernoulli data, the count of successes is sufficient because the likelihood depends on the sample only through x=sum observations. Method of moments instead equates sample moments to model moments; for a normal model it gives mean xbar and variance average squared deviation from xbar.

Standard error is a property of the estimator's sampling distribution, usually estimated from data. It is not the same as the sample standard deviation: the sample standard deviation describes observations, while the standard error describes how the estimator would vary across repeated samples.

Useful formulas and checks:

- $Bias(thetahat)=E[thetahat]-theta$
- $MSE(thetahat)=Var(thetahat)+Bias(thetahat)^2$
- $Bernoulli likelihood L(p)=p^x(1-p)^(n-x)$

A compact teaching table:

| Object | Bernoulli sample meaning |
| --- | --- |
| p | unknown parameter |
| X | number of successes |
| phat=X/n | estimator and observed estimate |
| sqrt(phat(1-phat)/n) | estimated standard error |

> [!example] Routine computation {#ex:09-estimation-routine}
> **Problem.** In 40 Bernoulli trials, 14 successes are observed. Find the MLE of p and estimate its standard error.
>
> **Setup.** The likelihood is L(p)=p^14(1-p)^26.
>
> **Steps.**
>
> 1. Maximize log L=14 log p+26 log(1-p).
> 2. Set derivative 14/p-26/(1-p)=0.
> 3. Solve p=14/40.
> 4. Estimate SE with sqrt(phat(1-phat)/n).
>
> **Answer.** phat=0.35 and SE approx sqrt(0.35*0.65/40)=0.075.
>
> **Check.** The estimate is the sample proportion; the SE describes sampling variation.
> [!example] Diagnostic check {#ex:09-estimation-diagnostic}
> **Problem.** For iid data with variance sigma^2, compare Var(Xbar) with Var(X_1) as estimators of mu.
>
> **Setup.** Both estimators are unbiased for mu, but their variances differ.
>
> **Steps.**
>
> 1. E[Xbar]=mu and E[X_1]=mu.
> 2. Var(Xbar)=sigma^2/n.
> 3. Var(X_1)=sigma^2.
>
> **Answer.** The sample mean has lower variance by a factor of n.
>
> **Check.** Unbiasedness alone does not identify the better estimator.
> [!example] Bias and MSE comparison {#ex:09-estimation-mse}
> **Problem.** Estimator A has bias 0 and variance 9. Estimator B has bias 1 and variance 4. Compare MSE.
>
> **Setup.** Use MSE=variance+bias^2.
>
> **Steps.**
>
> 1. MSE(A)=9+0^2=9.
> 2. MSE(B)=4+1^2=5.
> 3. Smaller MSE means smaller expected squared error under the model.
>
> **Answer.** B has lower MSE despite being biased.
>
> **Check.** Bias alone is not the full quality criterion.
> [!example] Method of moments and likelihood summary {#ex:09-estimation-mom-likelihood}
> **Problem.** Data from an exponential model have sample mean 5. Estimate the rate lambda by method of moments, then state the sufficient statistic for likelihood estimation.
>
> **Setup.** For Exponential(lambda), E[X]=1/lambda and the likelihood depends on the sample through sum X_i.
>
> **Steps.**
>
> 1. Set sample mean equal to 1/lambda.
> 2. Solve lambdahat=1/5=0.2.
> 3. The likelihood is proportional to lambda^n exp(-lambda sum X_i).
> 4. Therefore sum X_i is the data reduction needed for lambda.
>
> **Answer.** The method-of-moments estimate is 0.2, and sum X_i is sufficient under the exponential model.
>
> **Check.** The conclusion is model-conditional; a different sampling model changes the likelihood.

## Working Method

1. Name the parameter and estimator.
2. Separate estimator as random variable from observed estimate as number.
3. Compute bias, variance, or MSE when possible.
4. Set up likelihood from the sampling model and identify valid data reductions.
5. Attach a standard error, MSE, or uncertainty measure.

## Common Failure Mode

The common error is reporting a point estimate without saying what parameter it estimates or how variable the estimator is.

## Replies

To the first objection: the topic label narrows the search, but the model and
assumptions choose the method. To the second: examples make the notation
operational. To the third: assumptions decide whether the answer is about the
stated problem at all.

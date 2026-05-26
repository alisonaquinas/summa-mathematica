---
title: Common Distributions
status: tested
sources:
  - probability-statistics-repo-derived section 5
  - openstax-introductory-statistics-2e sampling distributions
  - probabilitycourse-web distribution routing
kg_deps:
  def:probability-statistics-common-distributions: []
  def:probability-statistics-sampling-distributions:
    - def:probability-statistics-common-distributions
  thm:probability-statistics-common-distributions-test:
    - def:probability-statistics-common-distributions
    - def:probability-statistics-sampling-distributions
exports:
  - def:probability-statistics-common-distributions
  - def:probability-statistics-sampling-distributions
  - thm:probability-statistics-common-distributions-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use common distributions to solve probability and
statistics problems without reducing the topic to a formula label?

## Objections

One objection says that the chapter title already identifies the method.
Another says that numerical examples are secondary to the rule. A third says
that assumptions can be checked after the calculation.

## On The Contrary

Probability and statistics are model-dependent. A calculation teaches only when
the random mechanism, assumptions, computation, and interpretation are visible.

## Main Answer

> [!def] Probability Statistics Common Distributions {#def:probability-statistics-common-distributions}
> A named distribution is a probability model with specified support, parameters, mass or density formula, and assumptions about the data-generating process.

> [!def] Sampling Distributions {#def:probability-statistics-sampling-distributions}
> Sampling distributions describe statistics such as means, variances, and test statistics under repeated sampling.

> [!thm] Probability Statistics Common Distributions Test {#thm:probability-statistics-common-distributions-test}
> A distribution choice is complete when it states support, parameters, formula, mean/variance when useful, and the modeling reason the family applies.
> [!proof]
> The target fixes the object. The object fixes the legal formulas. The
> computation gives a candidate answer, and the interpretation checks that the
> answer still refers to the original random experiment, data design, or
> parameter.

The load-bearing ideas are:

- Bernoulli
- binomial
- geometric
- Poisson
- uniform
- exponential
- normal
- t chi-square and F

Bernoulli(p) is one success/failure trial. Binomial(n,p) counts successes in n independent identical Bernoulli trials. Geometric(p) waits for the first success.

Poisson(lambda) counts rare events in fixed exposure under a constant-rate model. Uniform, exponential, and normal distributions describe common continuous models.

The t, chi-square, and F families are sampling distributions used when estimating variance, testing means, or comparing regression and ANOVA variation. They are not interchangeable with the normal distribution:

| Family | Shape/use | Main parameters |
| --- | --- | --- |
| normal | symmetric measurement or large-sample approximation | mean mu, sd sigma |
| t | symmetric but heavier-tailed mean inference with unknown sigma | degrees of freedom |
| chi-square | right-skewed variance and count-test reference | degrees of freedom |
| F | right-skewed ratio of variances or mean squares | numerator and denominator df |

Useful formulas and checks:

- $Binomial: P(X=k)=C(n,k)p^k(1-p)^(n-k)$
- $Poisson: P(X=k)=e^(-lambda)lambda^k/k!$
- $Exponential survival: P(X>t)=e^(-lambda t)$

A compact teaching table:

| Family | Support | Mean | Variance |
| --- | --- | --- | --- |
| Bernoulli(p) | 0,1 | p | p(1-p) |
| Binomial(n,p) | 0,...,n | np | np(1-p) |
| Poisson(lambda) | 0,1,... | lambda | lambda |
| Exponential(lambda) | x>=0 | 1/lambda | 1/lambda^2 |

> [!example] Routine computation {#ex:05-common-distributions-routine}
> **Problem.** A machine has independent defect probability 0.02 per item. In 50 items, find the probability of exactly 3 defects.
>
> **Setup.** The count is binomial with n=50 and p=0.02.
>
> **Steps.**
>
> 1. Use P(X=3)=C(50,3)(0.02)^3(0.98)^47.
> 2. C(50,3)=19600.
> 3. Compute approximately 19600*0.000008*0.387.
>
> **Answer.** P(X=3) approx 0.0607.
>
> **Check.** The model needs fixed n, independent trials, and constant p.
> [!example] Diagnostic check {#ex:05-common-distributions-diagnostic}
> **Problem.** Calls arrive at rate 4 per hour. Under a Poisson model, find P(no calls in 30 minutes).
>
> **Setup.** For half an hour, lambda=4*0.5=2.
>
> **Steps.**
>
> 1. Let X be the number of calls.
> 2. Use P(X=0)=e^(-2)2^0/0!.
> 3. Evaluate e^(-2).
>
> **Answer.** P(X=0)=e^(-2) approx 0.135.
>
> **Check.** Using lambda=4 would answer a one-hour question.
> [!example] Inference distribution choice {#ex:05-common-distributions-inference}
> **Problem.** A sample of n=16 has unknown population sigma. Which reference family belongs to a one-mean test, and why not z?
>
> **Setup.** Unknown sigma is replaced by sample s.
>
> **Steps.**
>
> 1. The statistic is (xbar-mu0)/(s/sqrt(n)).
> 2. Replacing sigma by s adds uncertainty.
> 3. Under normal population assumptions, use t with n-1=15 df.
>
> **Answer.** Use the t family with 15 degrees of freedom.
>
> **Check.** z is the known-sigma or large-sample approximation, not the exact small-sample reference here.

## Working Method

1. Identify whether the variable counts, waits, measures, or standardizes.
2. State the support and parameters.
3. Check independence, fixed-trial, constant-rate, support, or normality assumptions.
4. Apply the pmf/pdf/cdf formula.
5. Connect mean and variance to the context.

## Common Failure Mode

The common error is matching by vocabulary alone. A count is not binomial unless fixed n, independent trials, and constant p are plausible.

## Replies

To the first objection: the topic label narrows the search, but the model and
assumptions choose the method. To the second: examples make the notation
operational. To the third: assumptions decide whether the answer is about the
stated problem at all.

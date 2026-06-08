---
title: Common Distributions
status: tested
sources:
  - probability-statistics-repo-derived ch.5
  - openstax-introductory-statistics-2e sampling distributions
  - probabilitycourse-web distribution routing
kg_deps:
  def:probability-statistics-common-distributions: []
  def:probability-statistics-sampling-distributions:
    - def:probability-statistics-common-distributions
  def:probability-statistics-reference-family:
    - def:probability-statistics-sampling-distributions
  def:probability-statistics-distribution-assumptions:
    - def:probability-statistics-common-distributions
  thm:probability-statistics-common-distributions-test:
    - def:probability-statistics-common-distributions
    - def:probability-statistics-sampling-distributions
    - def:probability-statistics-distribution-assumptions
  thm:probability-statistics-distribution-routing:
    - def:probability-statistics-reference-family
exports:
  - def:probability-statistics-common-distributions
  - def:probability-statistics-sampling-distributions
  - def:probability-statistics-reference-family
  - def:probability-statistics-distribution-assumptions
  - thm:probability-statistics-common-distributions-test
  - thm:probability-statistics-distribution-routing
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

> [!def] Reference Family {#def:probability-statistics-reference-family}
> A reference family is a distribution used for a standardized statistic under stated assumptions, such as t, chi-square, or F.

> [!def] Distribution Assumptions {#def:probability-statistics-distribution-assumptions}
> Distribution assumptions are the fixed-trial, independence, constant-rate, support, shape, and sampling conditions that make a named family apply.

> [!thm] Probability Statistics Common Distributions Test {#thm:probability-statistics-common-distributions-test}
> A distribution choice is complete when it states support, parameters, formula, mean/variance when useful, and the modeling reason the family applies.
> [!proof]
> The target fixes the object. The object fixes the legal formulas. The
> computation gives a candidate answer, and the interpretation checks that the
> answer still refers to the original random experiment, data design, or
> parameter.

> [!thm] Distribution Routing Principle {#thm:probability-statistics-distribution-routing}
> Counts, waits, measurements, standardized means, variance statistics, and variance ratios require different named families even when their formulas all contain probabilities.
> [!proof]
> The random object determines its support first. The support and data-generating
> mechanism restrict legal families. The selected formula is valid only after
> those restrictions are met.

The load-bearing ideas are:

- Bernoulli
- binomial
- geometric
- Poisson
- uniform
- exponential
- normal
- t, chi-square, and F

Bernoulli(p) is one success/failure trial. Binomial(n,p) counts successes in n independent identical Bernoulli trials. Geometric(p) waits for the first success.

Poisson(lambda) counts rare events in fixed exposure under a constant-rate model. Uniform, exponential, and normal distributions describe common continuous models. Uniform models constant density on a fixed interval. Exponential models waiting time under a constant hazard. Normal models symmetric measurement error or large-sample standardized behavior, not arbitrary bell-shaped data.

The t, chi-square, and F families are sampling distributions used when estimating variance, testing means, or comparing regression and ANOVA variation. They are not interchangeable with the normal distribution:

| Family | Shape/use | Main parameters |
| --- | --- | --- |
| normal | symmetric measurement or large-sample approximation | mean mu, sd sigma |
| t | symmetric but heavier-tailed mean inference with unknown sigma | degrees of freedom |
| chi-square | right-skewed variance and count-test reference | degrees of freedom |
| F | right-skewed ratio of variances or mean squares | numerator and denominator df |

Useful formulas and checks:

- $Binomial: P(X=k)=C(n,k)p^k(1-p)^(n-k)$
- $Geometric: P(X=k)=(1-p)^(k-1)p$ for the first success on trial k
- $Poisson: P(X=k)=e^(-lambda)lambda^k/k!$
- $Uniform(a,b): P(c<X<d)=(d-c)/(b-a)$ for a<=c<d<=b
- $Exponential survival: P(X>t)=e^(-lambda t)$
- $Normal standardization: Z=(X-mu)/sigma$
- $Chi-square variance statistic: (n-1)S^2/sigma_0^2$
- $F ratio: F=MS_1/MS_2$ or explained mean square divided by residual mean square

A compact teaching table:

| Family | Support | Mean | Variance |
| --- | --- | --- | --- |
| Bernoulli(p) | 0,1 | p | p(1-p) |
| Binomial(n,p) | 0,...,n | np | np(1-p) |
| Geometric(p) | 1,2,... | 1/p | (1-p)/p^2 |
| Poisson(lambda) | 0,1,... | lambda | lambda |
| Uniform(a,b) | a<=x<=b | (a+b)/2 | (b-a)^2/12 |
| Exponential(lambda) | x>=0 | 1/lambda | 1/lambda^2 |
| Normal(mu,sigma) | all real x | mu | sigma^2 |

![Distribution shape comparison](../../figures/src/distribution-shapes.svg)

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
> [!example] Normal calculation {#ex:05-common-distributions-normal}
> **Problem.** Measurement errors are modeled as X~Normal(70,8). Approximate P(62<X<78).
>
> **Setup.** Standardize both cutoffs with mean 70 and standard deviation 8.
>
> **Steps.**
>
> 1. For 62, z=(62-70)/8=-1.
> 2. For 78, z=(78-70)/8=1.
> 3. Use the standard normal area P(-1<Z<1) approx 0.683.
>
> **Answer.** P(62<X<78) approx 0.683.
>
> **Check.** The normal model is symmetric on the real line; it would be a poor model for strongly skewed waiting times or impossible negative values.
> [!example] Waiting and interval models {#ex:05-common-distributions-geometric-uniform}
> **Problem.** A sensor independently detects a signal on each scan with probability 0.25. Find the probability that the first detection occurs on scan 4. Then, for a uniformly chosen time between 0 and 10 minutes, find P(2<T<5).
>
> **Setup.** The first question is geometric. The second has constant density on [0,10].
>
> **Steps.**
>
> 1. Geometric probability: P(X=4)=(0.75)^3(0.25).
> 2. This gives 0.1055 approximately.
> 3. Uniform probability: P(2<T<5)=(5-2)/(10-0)=0.3.
>
> **Answer.** First detection on scan 4 has probability about 0.106. The uniform interval probability is 0.3.
>
> **Check.** Geometric counts trials until first success. Uniform probability is interval length divided by total length.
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
> [!example] Chi-square variance reference {#ex:05-common-distributions-chi-square}
> **Problem.** A normal population is tested against sigma_0^2=10. A sample of n=12 has s^2=18. Find the chi-square test statistic and reference family.
>
> **Setup.** For normal data, (n-1)S^2/sigma_0^2 follows a chi-square distribution with n-1 degrees of freedom under the null.
>
> **Steps.**
>
> 1. Degrees of freedom are 12-1=11.
> 2. The statistic is (11)(18)/10=19.8.
> 3. A larger-than-expected sample variance uses the right tail of chi-square_11.
>
> **Answer.** Use statistic 19.8 with chi-square reference distribution on 11 df.
>
> **Check.** This routing depends on a normal-population variance model; chi-square is not a generic count of any squared number.
> [!example] F reference in ANOVA {#ex:05-common-distributions-f}
> **Problem.** A one-way ANOVA summary gives between-group mean square 24 and within-group mean square 6, with df 2 and 27. Find the F statistic and reference family.
>
> **Setup.** ANOVA compares explained variation per degree of freedom to residual variation per degree of freedom.
>
> **Steps.**
>
> 1. Compute F=MS_between/MS_within=24/6=4.
> 2. Numerator df is 2.
> 3. Denominator df is 27.
>
> **Answer.** Compare F=4 to an F distribution with (2,27) degrees of freedom.
>
> **Check.** F is a ratio reference; swapping numerator and denominator changes the statistic and the tail.

## Working Method

1. Identify whether the variable counts, waits, measures, or standardizes.
2. State the support and parameters.
3. Check independence, fixed-trial, constant-rate, support, or normality assumptions.
4. Apply the pmf/pdf/cdf formula.
5. Connect mean and variance to the context.

## Common Failure Mode

The common error is matching by vocabulary alone. A count is not binomial unless fixed n, independent trials, and constant p are plausible.


## Notebook Figures

![Binomial distribution by simulation](../../figures/src/notebook-05-common-distributions-01.png)

*Figure 1. Generated by `probability-statistics/notebooks/built/05-common-distributions.ipynb` to visualize the chapter's computational companion.*

## Replies

To the first objection: the topic label narrows the search, but the model and
assumptions choose the method. To the second: examples make the notation
operational. To the third: assumptions decide whether the answer is about the
stated problem at all.

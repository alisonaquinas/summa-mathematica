---
title: Limit Theorems
status: tested
sources:
  - probability-statistics-repo-derived section 7
kg_deps:
  def:probability-statistics-limit-theorems: []
  thm:probability-statistics-limit-theorems-test:
    - def:probability-statistics-limit-theorems
exports:
  - def:probability-statistics-limit-theorems
  - thm:probability-statistics-limit-theorems-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use limit theorems to solve probability and
statistics problems without reducing the topic to a formula label?

## Objections

One objection says that the chapter title already identifies the method.
Another says that numerical examples are secondary to the rule. A third says
that assumptions can be checked after the calculation.

## On The Contrary

Probability and statistics are model-dependent. A calculation teaches only when
the random mechanism, assumptions, computation, and interpretation are visible.

## Main Answer

> [!def] Probability Statistics Limit Theorems {#def:probability-statistics-limit-theorems}
> Limit theorems describe statistics as sample size grows. The law of large numbers says averages stabilize near the mean; the central limit theorem says standardized sums or means are often approximately normal.

> [!thm] Probability Statistics Limit Theorems Test {#thm:probability-statistics-limit-theorems-test}
> A limit-theorem argument is complete when it states independence and moment hypotheses, identifies the statistic, computes center and standard error, and checks whether the approximation is responsible.
> [!proof]
> The target fixes the object. The object fixes the legal formulas. The
> computation gives a candidate answer, and the interpretation checks that the
> answer still refers to the original random experiment, data design, or
> parameter.

The load-bearing ideas are:

- law of large numbers
- central limit theorem
- sampling distributions
- standard error
- normal approximation

For iid observations with mean mu, the sample mean stabilizes near mu under law-of-large-numbers conditions. This justifies long-run stability, not exact equality in a small sample.

With finite variance sigma^2, (Xbar-mu)/(sigma/sqrt(n)) is approximately standard normal for large n. The denominator is the standard error of Xbar.

For binomial counts, mean np and variance np(1-p) support normal approximation when expected successes and failures are not tiny.

Useful formulas and checks:

- $SE(Xbar)=sigma/sqrt(n)$
- $(Xbar-mu)/(sigma/sqrt(n)) approx N(0,1)$
- $For X~Binomial(n,p), mean np and sd sqrt(np(1-p))$

A compact teaching table:

| Quantity | Binomial normal approximation |
| --- | --- |
| center | np |
| standard deviation | sqrt(np(1-p)) |
| continuity correction | use c+0.5 or c-0.5 at a count boundary |

> [!example] Routine computation {#ex:07-limit-theorems-routine}
> **Problem.** A population has mean 50 and standard deviation 12. For n=64 iid observations, approximate P(Xbar>53).
>
> **Setup.** Use the CLT for the sample mean. The standard error is 12/sqrt(64)=1.5.
>
> **Steps.**
>
> 1. Standardize: z=(53-50)/1.5=2.
> 2. P(Xbar>53) approx P(Z>2).
> 3. Use P(Z>2) approx 0.0228.
>
> **Answer.** The approximate probability is 0.023.
>
> **Check.** This concerns the sampling distribution of the mean, not one observation.
> [!example] Diagnostic check {#ex:07-limit-theorems-diagnostic}
> **Problem.** Approximate P(X>=60) for X~Binomial(100,0.5).
>
> **Setup.** Use normal approximation with continuity correction: mean 50 and sd 5.
>
> **Steps.**
>
> 1. Convert X>=60 to X>59.5.
> 2. z=(59.5-50)/5=1.9.
> 3. P(X>=60) approx P(Z>1.9).
>
> **Answer.** The approximation is about 0.029.
>
> **Check.** Both np and n(1-p) equal 50, so the approximation is plausible.

## Working Method

1. State iid or dependence assumptions.
2. Identify whether the statistic is a sum, mean, or count.
3. Compute mean and standard error.
4. Standardize to a z-score when using CLT.
5. Check finite-sample skew and boundary limitations.

## Common Failure Mode

The common error is saying the raw data become normal. The CLT concerns sums or averages, not the population distribution itself.

## Replies

To the first objection: the topic label narrows the search, but the model and
assumptions choose the method. To the second: examples make the notation
operational. To the third: assumptions decide whether the answer is about the
stated problem at all.

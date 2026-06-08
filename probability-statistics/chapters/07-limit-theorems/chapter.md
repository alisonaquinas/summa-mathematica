---
title: Limit Theorems
status: tested
sources:
  - probability-statistics-repo-derived ch.7
  - evans-rosenthal-probability-statistics limit-theorem boundary
  - probabilitycourse-web simulation and CLT routing
kg_deps:
  def:probability-statistics-limit-theorems: []
  def:probability-statistics-convergence-mode:
    - def:probability-statistics-limit-theorems
  thm:probability-statistics-limit-theorems-test:
    - def:probability-statistics-limit-theorems
    - def:probability-statistics-convergence-mode
exports:
  - def:probability-statistics-limit-theorems
  - def:probability-statistics-convergence-mode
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

> [!def] Convergence Mode {#def:probability-statistics-convergence-mode}
> A convergence mode states what kind of limiting claim is made: in probability for stabilization, almost surely for pathwise stabilization, or in distribution for limiting laws.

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
- convergence in probability
- convergence in distribution
- Monte Carlo error

For iid observations with mean mu, the sample mean stabilizes near mu under law-of-large-numbers conditions. This justifies long-run stability, not exact equality in a small sample.

With finite variance sigma^2, (Xbar-mu)/(sigma/sqrt(n)) is approximately standard normal for large n. This is convergence in distribution after standardization. The denominator is the standard error of Xbar.

The law of large numbers is a stabilization statement. Weak LLN says Xbar gets close to mu in probability. Strong LLN says Xbar converges to mu almost surely under stronger conditions. A Monte Carlo estimate uses the same idea: averaging many simulated outputs reduces standard error at rate 1/sqrt(n).

Simulation helps separate the claims. LLN simulation shows running averages settling; CLT simulation shows a histogram of standardized averages becoming bell-shaped. Neither claim says one raw sample has become normal or that simulation removes model error.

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
> [!example] Monte Carlo error bridge {#ex:07-limit-theorems-monte-carlo}
> **Problem.** A simulation estimates a probability by the average of 10,000 Bernoulli indicators and gets phat=0.37. Approximate the Monte Carlo standard error.
>
> **Setup.** Treat the simulated indicators as iid Bernoulli outputs.
>
> **Steps.**
>
> 1. Estimate variance by phat(1-phat)=0.37*0.63.
> 2. Divide by n=10,000 for the variance of the average.
> 3. MCSE=sqrt(0.37*0.63/10000)=0.0048.
>
> **Answer.** The simulation noise is about 0.005.
>
> **Check.** More simulation replications reduce Monte Carlo error, not model bias.
> [!example] LLN versus CLT simulation plan {#ex:07-limit-theorems-lln-clt-simulation}
> **Problem.** A Bernoulli(0.3) simulation uses 400 trials per run and 2000 repeated runs. What should be plotted to illustrate LLN and CLT?
>
> **Setup.** One long run shows stabilization; many run means show a sampling distribution.
>
> **Steps.**
>
> 1. For LLN, plot the running success proportion across the 400 trials in one run.
> 2. For CLT, compute 2000 sample proportions from runs of size 400.
> 3. Center at 0.3 and scale by sqrt(0.3*0.7/400).
> 4. Compare the standardized histogram with an N(0,1) curve.
>
> **Answer.** LLN uses a path plot of running averages; CLT uses the distribution of standardized sample proportions.
>
> **Check.** The first plot concerns convergence in probability along sample size; the second concerns convergence in distribution across repeated samples.

## Working Method

1. State iid or dependence assumptions.
2. Identify whether the statistic is a sum, mean, or count.
3. Compute mean and standard error.
4. Standardize to a z-score when using CLT.
5. Distinguish stabilization in probability from normal approximation in distribution.
6. Check finite-sample skew, dependence, and boundary limitations.

## Common Failure Mode

The common error is saying the raw data become normal. The CLT concerns sums or averages, not the population distribution itself.


## Notebook Figures

![Limit theorem: standardized sample means](../../figures/src/notebook-07-limit-theorems-01.png)

*Figure 1. Generated by `probability-statistics/notebooks/built/07-limit-theorems.ipynb` to visualize the chapter's computational companion.*

## Replies

To the first objection: the topic label narrows the search, but the model and
assumptions choose the method. To the second: examples make the notation
operational. To the third: assumptions decide whether the answer is about the
stated problem at all.

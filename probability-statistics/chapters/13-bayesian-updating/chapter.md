---
title: Bayesian Updating
status: tested
sources:
  - probability-statistics-repo-derived section 13
  - evans-rosenthal-probability-statistics Bayesian boundary
  - probabilitycourse-web Bayesian routing
kg_deps:
  def:probability-statistics-bayesian-updating: []
  def:probability-statistics-prior-sensitivity:
    - def:probability-statistics-bayesian-updating
  thm:probability-statistics-bayesian-updating-test:
    - def:probability-statistics-bayesian-updating
    - def:probability-statistics-prior-sensitivity
exports:
  - def:probability-statistics-bayesian-updating
  - def:probability-statistics-prior-sensitivity
  - thm:probability-statistics-bayesian-updating-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use bayesian updating to solve probability and
statistics problems without reducing the topic to a formula label?

## Objections

One objection says that the chapter title already identifies the method.
Another says that numerical examples are secondary to the rule. A third says
that assumptions can be checked after the calculation.

## On The Contrary

Probability and statistics are model-dependent. A calculation teaches only when
the random mechanism, assumptions, computation, and interpretation are visible.

## Main Answer

> [!def] Probability Statistics Bayesian Updating {#def:probability-statistics-bayesian-updating}
> Bayesian updating combines prior uncertainty about a parameter with the likelihood of observed data to produce a posterior distribution: posterior is proportional to likelihood times prior.

> [!def] Prior Sensitivity {#def:probability-statistics-prior-sensitivity}
> Prior sensitivity compares posterior conclusions under reasonable alternate priors to identify which claims are data-driven and which depend on prior choice.

> [!thm] Probability Statistics Bayesian Updating Test {#thm:probability-statistics-bayesian-updating-test}
> A Bayesian solution is complete when it states the prior, likelihood, posterior, normalization or conjugate update, and interprets posterior probabilities as conditional on model and prior.
> [!proof]
> The target fixes the object. The object fixes the legal formulas. The
> computation gives a candidate answer, and the interpretation checks that the
> answer still refers to the original random experiment, data design, or
> parameter.

The load-bearing ideas are:

- prior
- likelihood
- posterior
- posterior predictive distribution
- conjugacy
- credible intervals

Bayesian inference treats unknown parameters as uncertain quantities. The prior encodes information before current data; the likelihood brings in data; the posterior is the updated distribution.

For Bernoulli data, Beta(alpha,beta) is conjugate. After x successes in n trials, the posterior is Beta(alpha+x,beta+n-x).

Credible intervals are posterior probability statements, unlike frequentist confidence intervals. They are easier to state but depend on the prior and model.
Posterior predictive checks use the posterior to generate future data and compare those generated summaries with what was observed. A Bayes factor compares how well two models predict the data through their marginal likelihoods; it is not the same as a posterior probability unless prior model probabilities are also supplied.

Useful formulas and checks:

- $p(theta | data) proportional to L(theta; data)p(theta)$
- $Beta update: alpha_post=alpha+x, beta_post=beta+n-x$
- $posterior predictive success probability = alpha_post/(alpha_post+beta_post)$
- $posterior proportional to likelihood times prior$

A compact teaching table:

| Quantity | Beta-binomial value |
| --- | --- |
| prior | Beta(alpha,beta) |
| data | x successes in n trials |
| posterior | Beta(alpha+x,beta+n-x) |
| predictive success | (alpha+x)/(alpha+beta+n) |

> [!example] Routine computation {#ex:13-bayesian-updating-routine}
> **Problem.** Start with prior p~Beta(2,2). Observe 8 successes in 10 Bernoulli trials. Find the posterior and posterior mean.
>
> **Setup.** Use beta-binomial conjugacy with alpha=2, beta=2, x=8, n=10.
>
> **Steps.**
>
> 1. alpha_post=2+8=10.
> 2. beta_post=2+(10-8)=4.
> 3. The posterior is Beta(10,4).
> 4. Posterior mean=10/(10+4).
>
> **Answer.** p | data ~ Beta(10,4), with posterior mean 0.714.
>
> **Check.** The posterior mean is pulled below sample proportion 0.8 by the prior.
> [!example] Diagnostic check {#ex:13-bayesian-updating-diagnostic}
> **Problem.** A medical prior has P(D)=0.01 and likelihoods P(+|D)=0.95, P(+|not D)=0.05. Compute posterior odds.
>
> **Setup.** Posterior odds equal prior odds times likelihood ratio.
>
> **Steps.**
>
> 1. Prior odds are 0.01/0.99.
> 2. Likelihood ratio is 0.95/0.05=19.
> 3. Posterior odds are 19/99.
> 4. Convert to probability: (19/99)/(1+19/99).
>
> **Answer.** P(D | +)=19/118 approx 0.161.
>
> **Check.** Base rates enter through the prior odds.
> [!example] Prior sensitivity {#ex:13-bayesian-updating-sensitivity}
> **Problem.** Observe 8 successes in 10 trials. Compare posterior means under Beta(2,2) and Beta(20,20).
>
> **Setup.** Use beta-binomial updates.
>
> **Steps.**
>
> 1. Beta(2,2) updates to Beta(10,4), mean 10/14=0.714.
> 2. Beta(20,20) updates to Beta(28,22), mean 28/50=0.560.
> 3. The stronger prior pulls harder toward 0.5.
>
> **Answer.** The direction remains above 0.5, but the magnitude depends strongly on the prior.
>
> **Check.** Sensitivity is largest when data are few or priors are strong.

## Working Method

1. State parameter and prior.
2. Write likelihood from the sampling model.
3. Multiply likelihood by prior.
4. Normalize directly or use conjugacy.
5. Report posterior summaries, predictive quantities, credible intervals or approximations, and prior sensitivity.

## Common Failure Mode

The common error is hiding the prior. Bayesian conclusions are conditional on both likelihood model and prior distribution.

## Replies

To the first objection: the topic label narrows the search, but the model and
assumptions choose the method. To the second: examples make the notation
operational. To the third: assumptions decide whether the answer is about the
stated problem at all.

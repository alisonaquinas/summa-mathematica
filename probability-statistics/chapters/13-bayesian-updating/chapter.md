---
title: Bayesian Updating
status: tested
sources:
  - probability-statistics-repo-derived ch.13
  - evans-rosenthal-probability-statistics Bayesian boundary
  - probabilitycourse-web Bayesian routing
kg_deps:
  def:probability-statistics-bayesian-updating: []
  def:probability-statistics-prior-sensitivity:
    - def:probability-statistics-bayesian-updating
  def:probability-statistics-credible-interval:
    - def:probability-statistics-bayesian-updating
  def:probability-statistics-posterior-predictive:
    - def:probability-statistics-bayesian-updating
  def:probability-statistics-bayes-factor:
    - def:probability-statistics-bayesian-updating
  thm:probability-statistics-bayesian-updating-test:
    - def:probability-statistics-bayesian-updating
    - def:probability-statistics-prior-sensitivity
    - def:probability-statistics-credible-interval
    - def:probability-statistics-posterior-predictive
  thm:probability-statistics-bayes-factor-caution:
    - def:probability-statistics-bayes-factor
exports:
  - def:probability-statistics-bayesian-updating
  - def:probability-statistics-prior-sensitivity
  - def:probability-statistics-credible-interval
  - def:probability-statistics-posterior-predictive
  - def:probability-statistics-bayes-factor
  - thm:probability-statistics-bayesian-updating-test
  - thm:probability-statistics-bayes-factor-caution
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

> [!def] Credible Interval {#def:probability-statistics-credible-interval}
> A credible interval is an interval assigned a specified posterior probability under the chosen prior, likelihood, and model.

> [!def] Posterior Predictive Distribution {#def:probability-statistics-posterior-predictive}
> A posterior predictive distribution gives probabilities for future data after averaging over posterior uncertainty in the unknown parameter.

> [!def] Bayes Factor {#def:probability-statistics-bayes-factor}
> A Bayes factor is the ratio of marginal likelihoods for two models; it updates model odds but is not itself a posterior model probability.

> [!thm] Probability Statistics Bayesian Updating Test {#thm:probability-statistics-bayesian-updating-test}
> A Bayesian solution is complete when it states the prior, likelihood, posterior, normalization or conjugate update, and interprets posterior probabilities as conditional on model and prior.
> [!proof]
> The target fixes the object. The object fixes the legal formulas. The
> computation gives a candidate answer, and the interpretation checks that the
> answer still refers to the original random experiment, data design, or
> parameter.

> [!thm] Bayes Factor Caution {#thm:probability-statistics-bayes-factor-caution}
> A Bayes factor becomes posterior model odds only after multiplication by prior model odds.
> [!proof]
> Bayes rule for model indicators has numerator P(data | M_i)P(M_i). Dividing
> two model posteriors gives posterior odds = Bayes factor times prior odds.

The load-bearing ideas are:

- prior
- likelihood
- posterior
- posterior predictive distribution
- conjugacy
- credible intervals
- Bayes factors and model-comparison cautions

Bayesian inference treats unknown parameters as uncertain quantities. The prior encodes information before current data; the likelihood brings in data; the posterior is the updated distribution.

For Bernoulli data, Beta(alpha,beta) is conjugate. After x successes in n trials, the posterior is Beta(alpha+x,beta+n-x).

Credible intervals are posterior probability statements, unlike frequentist confidence intervals. They are easier to state but depend on the prior and model.
For a beta posterior, exact interval endpoints usually come from beta quantiles. A quick teaching approximation uses posterior mean plus or minus a normal critical value times the posterior standard deviation, then checks whether the interval stays inside [0,1].

Posterior predictive checks use the posterior to generate future data and compare those generated summaries with what was observed. For beta-binomial models, predictive distributions integrate over parameter uncertainty, so they are wider than predictions made by plugging in a single posterior mean.

A Bayes factor compares how well two models predict the data through their marginal likelihoods; it is not the same as a posterior probability unless prior model probabilities are also supplied. Bayes factors are sensitive to the model menu and to prior mass under the alternative.

Useful formulas and checks:

- $p(theta | data) proportional to L(theta; data)p(theta)$
- $Beta update: alpha_post=alpha+x, beta_post=beta+n-x$
- $posterior predictive success probability = alpha_post/(alpha_post+beta_post)$
- $Beta posterior variance = alpha beta / ((alpha+beta)^2(alpha+beta+1))$
- $Beta-binomial predictive: P(K=k)=C(m,k)B(alpha+k,beta+m-k)/B(alpha,beta)$
- $Bayes factor BF_10=P(data | M_1)/P(data | M_0)$
- $posterior proportional to likelihood times prior$

A compact teaching table:

| Quantity | Beta-binomial value |
| --- | --- |
| prior | Beta(alpha,beta) |
| data | x successes in n trials |
| posterior | Beta(alpha+x,beta+n-x) |
| predictive success | (alpha+x)/(alpha+beta+n) |

![Bayesian posterior and predictive flow](../../figures/src/bayesian-updating-flow.svg)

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
> [!example] Credible interval approximation {#ex:13-bayesian-updating-credible}
> **Problem.** For posterior Beta(10,4), approximate a central 95 percent credible interval using a normal approximation.
>
> **Setup.** Use posterior mean alpha/(alpha+beta) and posterior variance alpha beta / ((alpha+beta)^2(alpha+beta+1)).
>
> **Steps.**
>
> 1. Mean =10/14=0.714.
> 2. Variance =40/((14)^2(15))=40/2940 approx 0.0136.
> 3. Posterior sd approx 0.117.
> 4. Approximate interval: 0.714 plus or minus 1.96(0.117).
>
> **Answer.** A rough central 95 percent credible interval is about [0.486,0.943].
>
> **Check.** This is an approximation. Exact beta quantiles are preferred for reporting, especially near 0 or 1.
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
> [!example] Posterior predictive distribution {#ex:13-bayesian-updating-predictive}
> **Problem.** With posterior Beta(10,4), find the predictive distribution for the number K of successes in the next 3 Bernoulli trials.
>
> **Setup.** Use the beta-binomial predictive distribution. Equivalently, update sequentially while averaging over p.
>
> **Steps.**
>
> 1. P(K=0)=(4/14)(5/15)(6/16)=120/3360 approx 0.036.
> 2. P(K=1)=3(10/14)(4/15)(5/16)=600/3360 approx 0.179.
> 3. P(K=2)=3(10/14)(11/15)(4/16)=1320/3360 approx 0.393.
> 4. P(K=3)=(10/14)(11/15)(12/16)=1320/3360 approx 0.393.
>
> **Answer.** The predictive probabilities for K=0,1,2,3 are about 0.036, 0.179, 0.393, and 0.393.
>
> **Check.** The mean prediction is 3(10/14)=2.14 successes, but the distribution shows uncertainty around that mean.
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
> [!example] Bayes factor calculation {#ex:13-bayesian-updating-bayes-factor}
> **Problem.** Compare two coin models after observing 8 heads in 10 tosses: M0 fixes p=0.5, while M1 uses p~Beta(1,1). Use the unordered count likelihood.
>
> **Setup.** Under M0, X~Binomial(10,0.5). Under M1 with a uniform beta prior, the beta-binomial predictive probability for each count x=0,...,10 is 1/11.
>
> **Steps.**
>
> 1. P(X=8 | M0)=C(10,8)(0.5)^10=45/1024 approx 0.0439.
> 2. P(X=8 | M1)=1/11 approx 0.0909.
> 3. BF_10=(1/11)/(45/1024)=1024/495 approx 2.07.
>
> **Answer.** The count data give Bayes factor about 2.07 in favor of M1 over M0.
>
> **Check.** This is modest evidence, not a posterior probability. Posterior model odds also need prior model odds.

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

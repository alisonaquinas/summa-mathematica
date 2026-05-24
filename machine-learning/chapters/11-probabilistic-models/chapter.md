---
title: Probabilistic Models
status: tested
sources:
  - machine-learning-repo-derived ch.teaching-synthesis
  - docs/machine-learning-source-notes.md
  - docs/machine-learning-cross-index.md
  - Barber Ch 1
  - Barber Ch 3
  - Barber Ch 11
kg_deps:
  def:machine-learning-probabilistic-models:
    - def:machine-learning-loss-and-risk
  thm:machine-learning-probabilistic-models-test:
    - def:machine-learning-probabilistic-models
exports:
  - def:machine-learning-probabilistic-models
  - thm:machine-learning-probabilistic-models-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do probabilistic models turn assumptions into likelihoods, posteriors, and latent-variable learning?

## Answer

> [!def] Machine Learning Probabilistic Models {#def:machine-learning-probabilistic-models}
> A probabilistic model specifies random variables and a joint distribution. Learning fits parameters by likelihood, posterior inference, or latent-variable procedures. Bayes' rule gives $p(\theta\mid D)\propto p(D\mid\theta)p(\theta)$.

A directed graphical model factorizes according to parents:

$$
p(x_1,\ldots,x_m)=\prod_{j=1}^m p(x_j\mid \mathrm{pa}(x_j)).
$$

For iid data, likelihood is:

$$
L(\theta)=p(D\mid\theta)=\prod_{i=1}^n p(x_i\mid\theta),
\qquad
\log L(\theta)=\sum_i\log p(x_i\mid\theta).
$$

With latent variables $z_i$, EM alternates expected latent assignments and parameter refits: E-step compute responsibilities under current parameters; M-step maximize expected complete-data log likelihood.

> [!thm] Machine Learning Probabilistic Models Test {#thm:machine-learning-probabilistic-models-test}
> A probabilistic-model answer is complete when it states variables, factorization, observed versus latent quantities, likelihood or posterior, and inference or learning algorithm.
> [!proof]
> Probability calculations depend on the factorization and on what is observed. Hidden variables require inference before parameter updates can be interpreted.

> [!example] Bayes update {#ex:11-probabilistic-models-routine}
> **Problem.** A disease has prior $P(D)=0.01$. A test has sensitivity $0.9$ and false-positive rate $0.05$. Compute $P(D\mid +)$.
>
> **Setup.** Use Bayes' rule.
>
> **Steps.**
> 1. Numerator is $0.9(0.01)=0.009$.
> 2. Evidence is $0.009+0.05(0.99)=0.0585$.
> 3. Posterior is $0.009/0.0585\approx0.154$.
>
> **Answer.** Positive test probability of disease is about $15.4\%$.
>
> **Check.** High sensitivity does not overcome a low base rate by itself.

> [!example] EM diagnostic {#ex:11-probabilistic-models-diagnostic}
> **Problem.** In a two-component mixture, a point has responsibilities $(0.8,0.2)$, but a student assigns it fully to component 1 during the E-step.
>
> **Setup.** Soft EM uses expected assignments.
>
> **Steps.**
> 1. Keep fractional weights in sufficient statistics.
> 2. Use $0.8$ of the point for component 1 and $0.2$ for component 2.
> 3. Hard assignment is a different algorithm.
>
> **Answer.** The student's update is not standard soft EM.
>
> **Check.** Latent uncertainty should be carried into the M-step.

## Working Method

1. List variables and observed data.
2. Draw or write factorization.
3. Write likelihood, posterior, or predictive distribution.
4. Choose exact inference, EM, variational inference, or sampling.
5. Check normalization and conditioning.

## Common Failure Mode

The common failure is conditioning on the wrong event. Repair by writing numerator and evidence explicitly before simplifying.

---
title: Generative Models
status: tested
sources:
  - machine-learning-repo-derived ch.teaching-synthesis; detailed alignment references are in source-map.md
kg_deps:
  def:machine-learning-generative-models:
    - def:machine-learning-probabilistic-models
    - def:machine-learning-neural-networks
  thm:machine-learning-generative-models-test:
    - def:machine-learning-generative-models
exports:
  - def:machine-learning-generative-models
  - thm:machine-learning-generative-models-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does a survey-level generative-model chapter compare likelihood, latent variables, denoising chains, and sample quality?

## Answer

> [!def] Machine Learning Generative Models {#def:machine-learning-generative-models}
> A generative model learns a distribution over data, either explicitly as $p_\theta(x)$ or implicitly through a sampling procedure $x=g_\theta(z)$ with latent noise $z$.

This chapter is a survey and routing chapter, not a full modern generative-model monograph. The direct source lanes support density modeling, latent-variable thinking, neural generative framing, GAN context, and practical evaluation. Diffusion and score models are clean-room continuation material taught at mechanism level: forward corruption, learned denoising, iterative reverse sampling, and evaluation limits.

Density models optimize likelihood. VAEs use latent variables and maximize an evidence lower bound:

$$
\log p_\theta(x)\ge
\mathbb E_{q_\phi(z\mid x)}[\log p_\theta(x\mid z)]-
\mathrm{KL}(q_\phi(z\mid x)\|p(z)).
$$

GANs train a generator and discriminator with an adversarial objective:

$$
\min_G\max_D \mathbb E_{x\sim p_{\text{data}}}\log D(x)+
\mathbb E_z\log(1-D(G(z))).
$$

Normalizing flows use invertible maps and exact likelihood:

$$
\log p_X(x)=\log p_Z(f^{-1}(x))+\log\left|\det {d f^{-1}\over dx}\right|.
$$

Diffusion/score models learn denoising or score fields across noise levels. They often sample well but may be computationally expensive because sampling repeats many denoising steps.

> [!thm] Machine Learning Generative Models Test {#thm:machine-learning-generative-models-test}
> A generative-model comparison is complete when it states sampling rule, training objective, likelihood tractability, latent variables, evaluation metric, and failure modes such as mode collapse or blurry samples.
> [!proof]
> Generative families trade likelihood, sample fidelity, diversity, and training stability. Comparing only pictures or only likelihood hides these trade-offs.

> [!example] VAE ELBO terms {#ex:13-generative-models-routine}
> **Problem.** A VAE example has reconstruction term $-12$ and KL term $3$. Compute the ELBO.
>
> **Setup.** ELBO is reconstruction expectation minus KL.
>
> **Steps.**
> 1. Substitute: $\mathrm{ELBO}=-12-3$.
> 2. The result is $-15$.
> 3. A larger ELBO is better.
>
> **Answer.** The ELBO is $-15$.
>
> **Check.** Reducing KL can help only if reconstruction does not degrade too much.

> [!example] GAN diagnostic {#ex:13-generative-models-diagnostic}
> **Problem.** A GAN produces sharp images but only three kinds of samples.
>
> **Setup.** Sharpness and diversity are different.
>
> **Steps.**
> 1. Diagnose mode collapse.
> 2. Compare sample diversity to data diversity.
> 3. Try objective, architecture, regularization, or minibatch diversity fixes.
>
> **Answer.** The model has good local fidelity but poor coverage.
>
> **Check.** A likelihood or diversity metric is needed in addition to visual inspection.


## Likelihood, Samples, And Diffusion

Generative families answer different questions:

| Family | Training signal | Likelihood status | Common strength | Common failure |
| --- | --- | --- | --- | --- |
| Autoregressive or density model | exact log likelihood | exact or tractable | calibrated density | slow sampling or rigid factorization |
| VAE | ELBO | lower bound | latent structure | blurry reconstructions |
| GAN | discriminator game | usually unavailable | sharp samples | mode collapse |
| Flow | change of variables | exact | invertible density | architectural constraints |
| Diffusion or score model | denoising/score matching | estimated or indirect | high-fidelity samples | expensive iterative sampling |

Diffusion models teach a useful generative principle even in a compact survey. Add noise through a forward process, then train a network to reverse the corruption. A common clean-room abstraction writes a noisy example as

$$
x_t=\sqrt{\bar\alpha_t}x_0+\sqrt{1-\bar\alpha_t}\epsilon,\qquad \epsilon\sim N(0,I),
$$

where $t$ indexes noise level. The model receives $(x_t,t)$ and predicts either the noise, the clean signal, or a score direction. A simple denoising target is

$$
\min_\theta \mathbb E_{x,\epsilon,t}\|\epsilon-\epsilon_\theta(x_t,t)\|^2,
$$

where $x_t$ is a noisy version of data and the model predicts the noise to remove. Sampling starts from noise and repeatedly applies the learned reverse step until a clean sample is reached. Score-based language describes the same direction as learning gradients of log density across noise levels.

> [!example] One denoising target calculation {#ex:13-generative-models-diffusion-step}
> **Problem.** At one noise level, true noise for a scalar example is $\epsilon=0.8$ and the model predicts $\epsilon_\theta(x_t,t)=0.5$. Compute squared denoising loss.
>
> **Setup.** Loss is $(\epsilon-\epsilon_\theta)^2$ for this scalar case.
>
> **Steps.**
> 1. Error is $0.8-0.5=0.3$.
> 2. Squared loss is $0.3^2=0.09$.
> 3. Training reduces expected denoising error across data and noise levels.
>
> **Answer.** The scalar denoising loss is $0.09$.
>
> **Check.** This is a training target for one reverse-step predictor, not a complete likelihood calculation.

## Evaluation Trade-Offs

Generative evaluation must specify the axis being protected. Held-out likelihood rewards probability assigned to observed data, but it may not guarantee visually useful or diverse samples. Visual fidelity rewards local realism, but it may hide memorization or mode collapse. Diversity rewards coverage, but it may permit low-quality samples if used alone.

> [!example] Likelihood versus diversity comparison {#ex:13-generative-models-likelihood-diversity}
> **Problem.** Model A has better held-out negative log likelihood $(1.2)$ but produces many near-duplicates. Model B has worse negative log likelihood $(1.8)$ but covers all visible subtypes in validation samples. Which is better?
>
> **Setup.** Lower negative log likelihood is better for density scoring; subtype coverage is better for sample diversity.
>
> **Steps.**
> 1. If the deployment task is anomaly scoring, Model A has the stronger likelihood evidence, but duplicate-like sampling should still be investigated.
> 2. If the task is ideation or data augmentation, Model B may be preferable because coverage is load-bearing.
> 3. The report must state the selected axis and the axis sacrificed.
>
> **Answer.** Neither dominates. Model choice depends on whether likelihood or sample coverage is the deployment requirement.
>
> **Check.** A single metric is not a universal certificate of distribution learning.

> [!example] Choosing a generative family {#ex:13-generative-models-tradeoff}
> **Problem.** A medical-density task needs anomaly likelihoods, while a design task needs diverse realistic samples. Which model-family property matters first in each case?
>
> **Setup.** Likelihood and sample fidelity are different evaluation axes.
>
> **Steps.**
> 1. For anomaly scoring, prefer an explicit density, flow, or calibrated latent-variable model because likelihood is load-bearing.
> 2. For design samples, compare fidelity and diversity; a GAN or diffusion model may be appropriate even without exact likelihood.
> 3. Report the missing axis as a limitation.
>
> **Answer.** The medical task prioritizes likelihood; the design task prioritizes fidelity/diversity with diversity checks.
>
> **Check.** No family dominates all axes, so the evaluation metric must match the use case.

A chapter-level comparison should always name the target object: $p_\theta(x)$, $p_\theta(x,z)$, $x=g_\theta(z)$, an invertible map, or a denoising chain. Without that object, the training objective cannot be interpreted.

## Working Method

1. State explicit density, latent-variable model, flow, GAN, or diffusion.
2. Write objective.
3. State whether likelihood is exact, bounded, estimated, or unavailable.
4. For diffusion or score models, state forward corruption, learned denoising target, and iterative sampling cost.
5. Evaluate likelihood, fidelity, diversity, memorization risk, and downstream risk.
6. Report known failure modes and continuation-source boundary.

## Common Failure Mode

The common failure is treating sample quality as proof of distribution learning. Repair by measuring diversity, likelihood or proxy metrics, and held-out behavior.

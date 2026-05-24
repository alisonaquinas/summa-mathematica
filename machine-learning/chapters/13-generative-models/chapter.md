---
title: Generative Models
status: tested
sources:
  - machine-learning-repo-derived ch.teaching-synthesis
  - docs/machine-learning-source-notes.md
  - docs/machine-learning-cross-index.md
  - d2l.ai generative models
  - Goodfellow Deep Learning Part III
  - Barber Ch 20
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

How do generative models differ by likelihood tractability, latent variables, and sample quality?

## Answer

> [!def] Machine Learning Generative Models {#def:machine-learning-generative-models}
> A generative model learns a distribution over data, either explicitly as $p_\theta(x)$ or implicitly through a sampling procedure $x=g_\theta(z)$ with latent noise $z$.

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

Diffusion/score models learn denoising or score fields across noise levels. They often sample well but may be computationally expensive.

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

## Working Method

1. State explicit density, latent-variable model, flow, GAN, or diffusion.
2. Write objective.
3. State whether likelihood is exact, bounded, estimated, or unavailable.
4. Evaluate fidelity, diversity, and downstream risk.
5. Report known failure modes.

## Common Failure Mode

The common failure is treating sample quality as proof of distribution learning. Repair by measuring diversity, likelihood or proxy metrics, and held-out behavior.

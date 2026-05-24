---
title: Representation Learning
status: tested
sources:
  - machine-learning-repo-derived ch.teaching-synthesis
  - docs/machine-learning-source-notes.md
  - docs/machine-learning-cross-index.md
  - MML Ch 10
  - Barber Ch 15
  - Goodfellow Deep Learning Part III
kg_deps:
  def:machine-learning-representation-learning:
    - def:machine-learning-linear-models
    - def:machine-learning-neural-networks
  thm:machine-learning-representation-learning-test:
    - def:machine-learning-representation-learning
exports:
  - def:machine-learning-representation-learning
  - thm:machine-learning-representation-learning-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

When is a learned representation better than the original features?

## Answer

> [!def] Machine Learning Representation Learning {#def:machine-learning-representation-learning}
> A representation is a map $r=g_\phi(x)$ used in place of raw input. Representation learning chooses $g_\phi$ so that distances, linear separation, reconstruction, invariances, or downstream task performance improve.

PCA learns a linear representation. With centered data and unit vector $u$, the one-dimensional projection is $z_i=u^\top x_i$, chosen to maximize variance:

$$
\max_{\|u\|=1}\sum_i (u^\top x_i)^2.
$$

An autoencoder learns an encoder $z=g_\phi(x)$ and decoder $\hat x=h_\psi(z)$ by minimizing reconstruction loss $\sum_i\|x_i-h_\psi(g_\phi(x_i))\|^2$. Deep hidden layers learn task-directed representations through supervised loss. Transfer learning reuses a representation trained on one source task, then adapts a head or later layers to a target task.

Representation quality depends on use. Good reconstruction may preserve irrelevant details. Good classification may discard information.

> [!thm] Machine Learning Representation Learning Test {#thm:machine-learning-representation-learning-test}
> A representation claim is complete only when it states the map $g_\phi$, the criterion used to learn it, the invariances or information kept, and the downstream evaluation.
> [!proof]
> A representation is not good in isolation. It is good relative to a criterion and a task. The same map can help one task and harm another.

> [!example] PCA projection {#ex:10-representation-learning-routine}
> **Problem.** Points $(2,0)$ and $(-2,0)$ are centered. Project onto $u=(1,0)$ and $v=(0,1)$. Which one-dimensional representation has higher variance?
>
> **Setup.** Projection scores are dot products.
>
> **Steps.**
> 1. Onto $u$, scores are $2$ and $-2$, variance average is $(4+4)/2=4$.
> 2. Onto $v$, scores are $0$ and $0$, variance is $0$.
> 3. PCA chooses $u$.
>
> **Answer.** The first coordinate is the useful one-dimensional representation.
>
> **Check.** PCA used variance, not labels; a supervised criterion could choose differently.

> [!example] Representation diagnostic {#ex:10-representation-learning-diagnostic}
> **Problem.** An autoencoder reconstructs background pixels perfectly but classifier accuracy is poor.
>
> **Setup.** Reconstruction is not the same as task relevance.
>
> **Steps.**
> 1. Compare reconstruction loss with downstream validation accuracy.
> 2. Inspect whether the latent code separates labels.
> 3. Add supervised fine-tuning or contrastive/task loss if labels matter.
>
> **Answer.** The learned representation preserves information, but not necessarily discriminative information.
>
> **Check.** Representation quality must be measured by the declared goal.

## Working Method

1. Define raw input and candidate representation.
2. State criterion: variance, reconstruction, contrastive, or supervised loss.
3. Name invariances expected.
4. Evaluate with a downstream model or reconstruction metric.
5. Compare to raw features and simple baselines.

## Common Failure Mode

The common failure is using embedding plots as proof. Repair by measuring performance, neighborhood purity, reconstruction, or retrieval quality on held-out data.

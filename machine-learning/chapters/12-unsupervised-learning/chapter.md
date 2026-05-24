---
title: Unsupervised Learning
status: tested
sources:
  - machine-learning-repo-derived ch.teaching-synthesis
  - docs/machine-learning-source-notes.md
  - docs/machine-learning-cross-index.md
  - MML Ch 10
  - MML Ch 11
  - Barber Ch 20
kg_deps:
  def:machine-learning-unsupervised-learning:
    - def:machine-learning-representation-learning
    - def:machine-learning-probabilistic-models
  thm:machine-learning-unsupervised-learning-test:
    - def:machine-learning-unsupervised-learning
exports:
  - def:machine-learning-unsupervised-learning
  - thm:machine-learning-unsupervised-learning-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

What can be learned when there are inputs but no labels?

## Answer

> [!def] Machine Learning Unsupervised Learning {#def:machine-learning-unsupervised-learning}
> Unsupervised learning uses data $\{x_i\}_{i=1}^n$ without target labels to discover clusters, lower-dimensional structure, density estimates, anomalies, or representations.

K-means chooses assignments $c_i\in\{1,\ldots,K\}$ and centers $\mu_k$ to minimize:

$$
\sum_{i=1}^n\|x_i-\mu_{c_i}\|^2.
$$

It alternates assignment to nearest center and center recomputation. Gaussian mixture models replace hard clusters by probabilities:

$$
p(x)=\sum_{k=1}^K \pi_k \mathcal N(x\mid \mu_k,\Sigma_k),
$$

usually fit by EM. PCA seeks low-dimensional projections with maximal variance or minimal reconstruction error. Choosing $K$ can use validation likelihood, AIC/BIC, silhouette, stability, or domain usefulness.

> [!thm] Machine Learning Unsupervised Learning Test {#thm:machine-learning-unsupervised-learning-test}
> An unsupervised-learning result is complete only when it states the discovered object, objective, algorithm, choice of dimension or $K$, and interpretation limits.
> [!proof]
> Without labels, "correctness" must come from an objective and an external use case. Different unsupervised objectives can find different structures in the same data.

> [!example] K-means update {#ex:12-unsupervised-learning-routine}
> **Problem.** Points $0,2,10,12$ start with centers $\mu_1=0$ and $\mu_2=10$. Run one K-means iteration.
>
> **Setup.** Use squared Euclidean distance on the line.
>
> **Steps.**
> 1. Assign $0,2$ to center $0$ and $10,12$ to center $10$.
> 2. Recompute centers: $\mu_1=(0+2)/2=1$, $\mu_2=(10+12)/2=11$.
> 3. Objective after update is $(0-1)^2+(2-1)^2+(10-11)^2+(12-11)^2=4$.
>
> **Answer.** New centers are $1$ and $11$.
>
> **Check.** Labels such as "low" and "high" are interpretations, not learned targets.

> [!example] Choosing K diagnostic {#ex:12-unsupervised-learning-diagnostic}
> **Problem.** Increasing $K$ from 3 to 20 lowers K-means objective.
>
> **Setup.** The objective always weakly decreases as $K$ grows.
>
> **Steps.**
> 1. Do not pick $K$ only by training objective.
> 2. Check silhouette, stability, interpretability, or downstream use.
> 3. Penalize complexity with AIC/BIC for likelihood models when appropriate.
>
> **Answer.** Lower within-cluster error alone does not justify $K=20$.
>
> **Check.** With $K=n$, training objective can be zero but gives no useful grouping.

## Working Method

1. State no labels are used.
2. Choose clustering, density, projection, anomaly, or representation goal.
3. Write objective.
4. Run algorithm with initialization recorded.
5. Validate with stability, held-out likelihood, reconstruction, or downstream task.

## Common Failure Mode

The common failure is treating clusters as ground-truth classes. Repair by calling them model-derived groups and validating against external evidence before acting on them.

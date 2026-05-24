---
title: Optimization
status: tested
sources:
  - machine-learning-repo-derived ch.teaching-synthesis
  - docs/machine-learning-source-notes.md
  - docs/machine-learning-cross-index.md
  - MML Ch 7
  - Smola Ch 3
  - d2l.ai optimization
kg_deps:
  def:machine-learning-optimization:
    - def:machine-learning-loss-and-risk
  thm:machine-learning-optimization-test:
    - def:machine-learning-optimization
exports:
  - def:machine-learning-optimization
  - thm:machine-learning-optimization-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does training turn a loss into parameter updates?

## Answer

> [!def] Machine Learning Optimization {#def:machine-learning-optimization}
> Optimization in machine learning is the procedure for choosing parameters $\theta$ that reduce an objective $J(\theta)$, usually empirical risk plus optional penalties. Gradient descent updates parameters by $\theta_{t+1}=\theta_t-\eta_t\nabla J(\theta_t)$.

For a dataset $D$, empirical-risk training often uses:

$$
J(\theta)={1\over n}\sum_{i=1}^n \ell(f_\theta(x_i),y_i).
$$

Full-batch gradient descent uses every example per update. Stochastic gradient descent uses one example or a minibatch $B_t$:

$$
\theta_{t+1}=\theta_t-\eta_t {1\over |B_t|}\sum_{i\in B_t}\nabla_\theta \ell(f_\theta(x_i),y_i).
$$

Convex objectives have no bad local minima. Nonconvex neural objectives can have saddles, flat regions, and many local minima; training diagnostics matter more than exact global optimality.

> [!thm] Machine Learning Optimization Test {#thm:machine-learning-optimization-test}
> A training loop is specified only when it states objective, gradient estimate, step-size rule, stopping rule, and monitored split.
> [!proof]
> The objective defines the target. The gradient estimate and step size define the update. The stopping rule and monitored split distinguish optimization progress from overfitting.

> [!example] One gradient step {#ex:04-optimization-routine}
> **Problem.** Minimize $J(w)=(w-3)^2$ from $w_0=1$ with learning rate $\eta=0.25$.
>
> **Setup.** Gradient is $J'(w)=2(w-3)$.
>
> **Steps.**
> 1. At $w_0=1$, $J'(1)=-4$.
> 2. Update $w_1=1-0.25(-4)=2$.
> 3. New objective is $J(2)=1$, down from $J(1)=4$.
>
> **Answer.** One step moves $w$ from $1$ to $2$ and reduces loss.
>
> **Check.** A step size of $1$ would give $w_1=5$ and the same loss as the start, showing why step size matters.

> [!example] Minibatch loop diagnostic {#ex:04-optimization-diagnostic}
> **Problem.** A validation loss rises while training loss falls for ten epochs.
>
> **Setup.** The optimizer is still reducing empirical risk on the training split.
>
> **Steps.**
> 1. Keep the update rule fixed.
> 2. Compare train and validation curves.
> 3. Stop at the epoch with lowest validation loss or add regularization.
>
> **Answer.** This is overfitting, not necessarily an optimizer bug.
>
> **Check.** Optimization success on training data can harm generalization after the validation minimum.

## Algorithm

1. Initialize $\theta$.
2. Repeat: sample minibatch $B_t$.
3. Compute $\hat g_t=|B_t|^{-1}\sum_{i\in B_t}\nabla_\theta\ell(f_\theta(x_i),y_i)$.
4. Update $\theta\leftarrow\theta-\eta_t\hat g_t$.
5. Monitor training loss, validation metric, and gradient scale.

## Common Failure Mode

The common failure is increasing model complexity or epochs when the real issue is learning rate. Repair by checking whether loss decreases smoothly, oscillates, explodes, or stalls.

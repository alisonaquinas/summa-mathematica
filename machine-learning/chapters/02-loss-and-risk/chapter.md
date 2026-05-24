---
title: Loss And Risk
status: tested
sources:
  - machine-learning-repo-derived ch.teaching-synthesis
  - docs/machine-learning-source-notes.md
  - docs/machine-learning-cross-index.md
  - MML Ch 8
  - Smola App 3
kg_deps:
  def:machine-learning-loss-and-risk:
    - def:machine-learning-supervised-learning
  thm:machine-learning-loss-and-risk-test:
    - def:machine-learning-loss-and-risk
exports:
  - def:machine-learning-loss-and-risk
  - thm:machine-learning-loss-and-risk-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

What does a loss measure, and why is empirical risk not the same as generalization?

## Answer

> [!def] Machine Learning Loss And Risk {#def:machine-learning-loss-and-risk}
> A loss $\ell(\hat y,y)$ assigns a cost to one prediction. Empirical risk averages that cost on observed data, $\hat R_n(f)={1\over n}\sum_{i=1}^n\ell(f(x_i),y_i)$. Expected risk averages over the data-generating distribution, $R(f)=\mathbb E_{(X,Y)}[\ell(f(X),Y)]$.

Training usually minimizes empirical risk because $R(f)$ is unknown. Evaluation estimates expected risk with held-out data. Different losses encode different mistakes. Squared loss punishes large regression errors heavily. Absolute loss is less sensitive to outliers. Cross-entropy trains probabilistic classifiers. Hinge loss trains margin classifiers.

For binary labels $y\in\{-1,1\}$ and score $s=f(x)$:

$$
\ell_{\text{hinge}}(s,y)=\max(0,1-ys).
$$

For class probability $p_y$ assigned to the true class:

$$
\ell_{\text{ce}}(p,y)=-\log p_y.
$$

> [!thm] Machine Learning Loss And Risk Test {#thm:machine-learning-loss-and-risk-test}
> A risk calculation is interpretable only when it names the prediction scale, target scale, loss formula, averaging set, and comparison baseline.
> [!proof]
> Loss formulas are not interchangeable across scales. Averaging over training data answers a fitting question; averaging over validation or test data answers a generalization question. The baseline fixes the practical meaning of the number.

> [!example] Compare regression losses {#ex:02-loss-and-risk-routine}
> **Problem.** True values are $y=(3,5,10)$ and predictions are $\hat y=(2,7,6)$. Compute mean squared error and mean absolute error.
>
> **Setup.** Errors are $e=\hat y-y=(-1,2,-4)$.
>
> **Steps.**
> 1. Squared errors are $(1,4,16)$.
> 2. Absolute errors are $(1,2,4)$.
> 3. Average each list.
>
> **Answer.** $\mathrm{MSE}=(1+4+16)/3=7$. $\mathrm{MAE}=(1+2+4)/3=7/3$.
>
> **Check.** The large error $-4$ dominates MSE more than MAE, so MSE favors models that avoid large misses.

> [!example] Classification-loss diagnostic {#ex:02-loss-and-risk-diagnostic}
> **Problem.** For the true class, model A assigns probability $0.8$ and model B assigns $0.4$. Compare cross-entropy loss.
>
> **Setup.** Use $\ell=-\log p_y$.
>
> **Steps.**
> 1. Model A loss is $-\log(0.8)\approx 0.223$.
> 2. Model B loss is $-\log(0.4)\approx 0.916$.
> 3. Lower loss means better calibrated confidence on this case.
>
> **Answer.** Model A has smaller loss.
>
> **Check.** Accuracy alone would miss this distinction if both models predicted the same class.

## Working Method

1. State the target and prediction scale.
2. Choose a loss compatible with the task.
3. Compute per-example losses.
4. Average on the declared split.
5. Compare with baseline and explain what the loss rewards.

## Common Failure Mode

The common failure is optimizing one loss and reporting another metric as if they meant the same thing. Repair it by explaining the training loss, the evaluation metric, and why the mismatch is acceptable.

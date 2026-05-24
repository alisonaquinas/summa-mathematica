---
title: Supervised Learning
status: tested
sources:
  - machine-learning-repo-derived ch.teaching-synthesis
  - docs/machine-learning-source-notes.md
  - docs/machine-learning-cross-index.md
  - MML Ch 8
  - Barber Ch 13
kg_deps:
  def:machine-learning-supervised-learning: []
  thm:machine-learning-supervised-learning-test:
    - def:machine-learning-supervised-learning
exports:
  - def:machine-learning-supervised-learning
  - thm:machine-learning-supervised-learning-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How is a supervised learning problem specified before choosing an algorithm?

## Answer

> [!def] Machine Learning Supervised Learning {#def:machine-learning-supervised-learning}
> A supervised learning problem is a sample $D=\{(x_i,y_i)\}_{i=1}^n$ of input-output pairs, a hypothesis class $\mathcal H=\{f_\theta:\mathcal X\to\mathcal Y\}$, a loss interface $\ell(f_\theta(x),y)$, and a train/test goal: choose $\theta$ from training data so predictions remain accurate on unseen examples from the same task distribution.

The object is not "data" in the abstract. It is a typed table. Each $x_i$ is a feature vector or structured input; each $y_i$ is the target. Regression uses numeric targets, such as price or temperature. Classification uses labels, such as spam/not-spam. A baseline is part of the specification because it tells whether learning added value. For regression, a mean predictor $\hat y=\bar y_{\text{train}}$ is a common baseline. For classification, a majority-class predictor is a common baseline.

The mathematical contract is:

$$
\hat \theta \in \arg\min_{\theta} {1\over n}\sum_{i=1}^n \ell(f_\theta(x_i),y_i),
\qquad
\text{report performance on held-out data.}
$$

This chapter follows the source split in MML Ch 8 and Barber Ch 13: first define data, model, loss, and generalization; later chapters refine the loss, optimizer, and model family.

> [!thm] Machine Learning Supervised Learning Test {#thm:machine-learning-supervised-learning-test}
> A supervised-learning specification is complete only when it states inputs, targets, task type, hypothesis class, loss, baseline, and held-out evaluation rule.
> [!proof]
> Without typed inputs and targets, prediction is undefined. Without a hypothesis class and loss, fitting is undefined. Without a baseline and held-out rule, a low training error cannot be interpreted as useful learning.

> [!example] Labeled dataset specification {#ex:01-supervised-learning-routine}
> **Problem.** Four apartments have feature $x=(\text{size in 1000 sq ft},\text{bedrooms})$ and target $y=\text{rent in dollars}$: $((0.7,1),1400)$, $((1.0,2),1900)$, $((1.2,2),2100)$, $((1.5,3),2700)$. Specify the supervised task and a baseline.
>
> **Setup.** Inputs are two-dimensional real vectors. Targets are real numbers, so the task is regression.
>
> **Steps.**
> 1. Write $D=\{(x_i,y_i)\}_{i=1}^4$ with $x_i\in\mathbb R^2$ and $y_i\in\mathbb R$.
> 2. Choose a simple class, for example $f_w(x)=w_0+w_1x_1+w_2x_2$.
> 3. Use squared loss $\ell(\hat y,y)=(\hat y-y)^2$.
> 4. Baseline: predict the training mean $(1400+1900+2100+2700)/4=2025$.
>
> **Answer.** This is supervised regression with linear hypotheses and mean baseline $\hat y=2025$.
>
> **Check.** The target is not an input feature; bedrooms and size may be used to predict rent, but rent cannot be leaked into $x$.

> [!example] Task-boundary diagnostic {#ex:01-supervised-learning-diagnostic}
> **Problem.** A student has customer records with no churn labels and proposes "supervised classification."
>
> **Setup.** Classification requires pairs $(x_i,y_i)$ where $y_i$ is a class label.
>
> **Steps.**
> 1. Inspect the table: it has demographics and usage features but no churn column.
> 2. Note that $D=\{x_i\}$, not $\{(x_i,y_i)\}$.
> 3. Reclassify the immediate task as unsupervised segmentation, or collect labels before training a classifier.
>
> **Answer.** The proposed supervised task is invalid until labels exist.
>
> **Check.** A model cannot learn a mapping to a target that is absent from the training data.

## Working Method

1. Identify each $x_i$ and $y_i$.
2. Decide regression, binary classification, multiclass classification, or structured prediction.
3. Name $\mathcal H$, $\ell$, and a baseline.
4. Split train/validation/test before model selection.
5. Report whether test performance beats the baseline.

## Common Failure Mode

The common failure is leakage: a feature contains the answer, future information, or a duplicate of the target. Repair it by writing the prediction-time feature list and deleting any column unavailable when the prediction is made.

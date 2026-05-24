---
title: Regularization
status: tested
sources:
  - machine-learning-repo-derived ch.teaching-synthesis
  - docs/machine-learning-source-notes.md
  - docs/machine-learning-cross-index.md
  - MML Ch 8
  - Goodfellow Deep Learning Part II
  - d2l.ai MLP chapters
kg_deps:
  def:machine-learning-regularization:
    - def:machine-learning-loss-and-risk
    - def:machine-learning-optimization
  thm:machine-learning-regularization-test:
    - def:machine-learning-regularization
exports:
  - def:machine-learning-regularization
  - thm:machine-learning-regularization-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does regularization control capacity rather than merely lower training loss?

## Answer

> [!def] Machine Learning Regularization {#def:machine-learning-regularization}
> Regularization modifies training or model selection to improve generalization, usually by penalizing complexity, adding noise, stopping early, or selecting by validation performance.

Ridge regression uses:

$$
\min_w {1\over n}\|Xw-y\|_2^2+\lambda\|w\|_2^2.
$$

Lasso uses $\lambda\|w\|_1$ and can set coefficients exactly to zero. Neural weight decay is the same L2 idea applied inside gradient updates. Dropout randomly masks hidden units during training, forcing redundant representations. Early stopping treats the validation curve as a regularizer: keep the parameters from the epoch before validation loss starts rising.

Bias-variance language: too little capacity underfits with high train and validation error. Too much capacity can overfit with low train error and high validation error. Regularization chooses a useful middle.

> [!thm] Machine Learning Regularization Test {#thm:machine-learning-regularization-test}
> A regularization claim is valid only when it compares training error, validation error, complexity setting, and selected model.
> [!proof]
> A penalty can raise training loss while lowering validation loss. Without both curves and the complexity setting, the word "regularized" has no measurable content.

> [!example] Ridge objective value {#ex:05-regularization-routine}
> **Problem.** Two one-parameter models have squared-error averages $0.20$ and $0.18$ with weights $w=1$ and $w=3$. With $\lambda=0.05$, compare ridge objectives.
>
> **Setup.** Objective is training loss plus $\lambda w^2$.
>
> **Steps.**
> 1. Model A: $0.20+0.05(1)^2=0.25$.
> 2. Model B: $0.18+0.05(3)^2=0.63$.
> 3. Lower penalized objective selects A.
>
> **Answer.** Ridge chooses the smaller-weight model even though its raw training loss is higher.
>
> **Check.** This is intentional capacity control, not a fitting mistake.

> [!example] Validation-curve diagnostic {#ex:05-regularization-diagnostic}
> **Problem.** Polynomial degrees $1,3,9$ have train MSE $8,2,0.1$ and validation MSE $9,3,12$.
>
> **Setup.** Select by validation, not training.
>
> **Steps.**
> 1. Degree $1$ underfits: both errors high.
> 2. Degree $9$ overfits: train low, validation high.
> 3. Degree $3$ has lowest validation MSE.
>
> **Answer.** Choose degree $3$.
>
> **Check.** More complex is not better once validation error rises.

## Working Method

1. Pick a complexity knob: $\lambda$, depth, dropout rate, epochs, or feature count.
2. Train candidates on training data only.
3. Select by validation metric.
4. Report final test performance once.
5. Explain the bias-variance trade-off observed.

## Common Failure Mode

The common failure is tuning regularization on the test set. Repair by reserving test data until final reporting.

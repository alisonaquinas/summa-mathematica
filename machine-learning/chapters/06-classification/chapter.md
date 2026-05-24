---
title: Classification
status: tested
sources:
  - machine-learning-repo-derived ch.teaching-synthesis
  - docs/machine-learning-source-notes.md
  - docs/machine-learning-cross-index.md
  - Barber Ch 10
  - Barber Ch 14
  - Smola Ch 1
kg_deps:
  def:machine-learning-classification:
    - def:machine-learning-loss-and-risk
  thm:machine-learning-classification-test:
    - def:machine-learning-classification
exports:
  - def:machine-learning-classification
  - thm:machine-learning-classification-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

What must be specified when predictions are class labels?

## Answer

> [!def] Machine Learning Classification {#def:machine-learning-classification}
> Classification learns a map from inputs to a finite label set. A classifier may output scores $s_k(x)$, probabilities $p(y=k\mid x)$, or labels $\hat y$. A decision rule converts scores or probabilities to labels, for example $\hat y=\arg\max_k p(y=k\mid x)$.

Binary classification often uses a threshold: predict positive when $p(y=1\mid x)\ge \tau$. Changing $\tau$ changes false positives and false negatives. Multiclass classification uses one score per class. Nearest neighbor predicts from nearby labeled examples. Naive Bayes predicts by proportional posterior:

$$
p(y=k\mid x)\propto p(y=k)\prod_j p(x_j\mid y=k),
$$

with the conditional independence assumption made explicit.

Core metrics come from the confusion matrix: TP, FP, TN, FN.

$$
\text{precision}={TP\over TP+FP},\quad
\text{recall}={TP\over TP+FN},\quad
\text{accuracy}={TP+TN\over TP+FP+TN+FN}.
$$

> [!thm] Machine Learning Classification Test {#thm:machine-learning-classification-test}
> A classification result is complete only when it states label set, score/probability meaning, decision rule, threshold if any, confusion matrix, and task metric.
> [!proof]
> Scores alone are not decisions. Decisions alone hide threshold trade-offs. Metrics without a confusion matrix hide which error type dominates.

> [!example] Confusion-matrix metrics {#ex:06-classification-routine}
> **Problem.** On 20 cases, a model has TP=8, FP=2, TN=7, FN=3. Compute accuracy, precision, and recall.
>
> **Setup.** Use the positive class as the event of interest.
>
> **Steps.**
> 1. Accuracy is $(8+7)/20=0.75$.
> 2. Precision is $8/(8+2)=0.80$.
> 3. Recall is $8/(8+3)\approx 0.727$.
>
> **Answer.** Accuracy $0.75$, precision $0.80$, recall about $0.73$.
>
> **Check.** High precision does not imply high recall; three positives were missed.

> [!example] Threshold diagnostic {#ex:06-classification-diagnostic}
> **Problem.** A cancer-screening model uses threshold $0.9$ and misses many true cases.
>
> **Setup.** Missing a positive is a false negative.
>
> **Steps.**
> 1. Lowering the threshold predicts positive more often.
> 2. Recall tends to increase.
> 3. False positives also tend to increase, so precision may fall.
>
> **Answer.** The threshold is a policy choice tied to error costs, not just model accuracy.
>
> **Check.** A single default threshold can be irresponsible when FN and FP costs differ.

## Working Method

1. Name classes and positive class if binary.
2. State model output: score, probability, or label.
3. Choose decision rule and threshold.
4. Compute the confusion matrix.
5. Pick metrics that match the cost of errors.

## Common Failure Mode

The common failure is reporting accuracy on imbalanced data. Repair by adding class balance, precision, recall, F1, ROC/PR curves, or cost-weighted evaluation.

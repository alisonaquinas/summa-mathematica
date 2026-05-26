---
title: Trees And Ensembles
status: tested
sources:
  - machine-learning-repo-derived ch.teaching-synthesis; detailed alignment references are in source-map.md
kg_deps:
  def:machine-learning-trees-and-ensembles:
    - def:machine-learning-classification
    - def:machine-learning-loss-and-risk
  thm:machine-learning-trees-and-ensembles-test:
    - def:machine-learning-trees-and-ensembles
exports:
  - def:machine-learning-trees-and-ensembles
  - thm:machine-learning-trees-and-ensembles-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do trees and ensembles make decisions from splits?

## Answer

> [!def] Machine Learning Trees And Ensembles {#def:machine-learning-trees-and-ensembles}
> A decision tree recursively partitions feature space with rules such as $x_j\le c$ and predicts a leaf value. Ensembles combine many weak or unstable predictors through averaging, voting, bagging, random feature selection, or boosting.

This chapter is continuation-derived: the first-wave sources support online learning and boosting in Smola Ch 4, while the broader tree vocabulary is standard ML syllabus material. Source alignment therefore treats trees as a practical model-family extension, not as one of the five core source lanes.

For classification, Gini impurity is:

$$
G(S)=1-\sum_k p_k^2.
$$

A split is useful when weighted child impurity is lower than parent impurity. Bagging trains trees on bootstrap samples and votes. Random forests add feature randomness. Boosting fits new weak learners to correct previous errors or gradients.

> [!thm] Machine Learning Trees And Ensembles Test {#thm:machine-learning-trees-and-ensembles-test}
> A tree or ensemble explanation is complete when it states split candidates, impurity or loss reduction, stopping/pruning rule, aggregation rule, and validation metric.
> [!proof]
> Split quality explains the local tree. Stopping controls overfit. Aggregation explains why an ensemble is not one tree. Validation checks whether variance or bias improved.

> [!example] Gini split calculation {#ex:08-trees-and-ensembles-routine}
> **Problem.** A node has 6 positives and 4 negatives. Split A gives left $(5+,1-)$ and right $(1+,3-)$. Compute weighted Gini.
>
> **Setup.** Parent Gini is $1-(0.6^2+0.4^2)=0.48$.
>
> **Steps.**
> 1. Left Gini is $1-((5/6)^2+(1/6)^2)=10/36$.
> 2. Right Gini is $1-((1/4)^2+(3/4)^2)=6/16$.
> 3. Weighted child Gini is $(6/10)(10/36)+(4/10)(6/16)\approx0.317$.
>
> **Answer.** The split reduces impurity from $0.48$ to about $0.317$.
>
> **Check.** The calculation uses class proportions in each child, not raw counts alone.

> [!example] Ensemble diagnostic {#ex:08-trees-and-ensembles-diagnostic}
> **Problem.** One deep tree has training accuracy $1.00$ and validation accuracy $0.70$; a random forest has training $0.96$ and validation $0.82$.
>
> **Setup.** The single tree likely has high variance.
>
> **Steps.**
> 1. Compare validation, not training.
> 2. Bagging reduces variance by averaging unstable trees.
> 3. Choose the forest unless another constraint dominates.
>
> **Answer.** The forest generalizes better.
>
> **Check.** Lower training accuracy can be a feature when it buys lower variance.


## Split, Pruning, And Boosting Mechanics

A tree split is a local optimization problem. For each candidate rule, compute the weighted child impurity and choose the greatest decrease:

$$
\Delta(S,\text{split})=G(S)-{n_L\over n}G(S_L)-{n_R\over n}G(S_R).
$$

A large decrease on a tiny leaf is not automatically useful. A replacement-quality tree report names both the split criterion and the stopping rule: maximum depth, minimum leaf size, minimum impurity decrease, or a post-hoc pruning penalty. Cost-complexity pruning uses the idea

$$
\text{score}(T)=\text{training loss}(T)+\alpha |T|,
$$

so a deeper tree must buy enough validation-supported error reduction to justify its extra leaves.

Bagging and random forests attack variance. Bootstrap samples make different trees; feature subsampling prevents the same dominant predictor from controlling every split. Boosting attacks bias by adding learners sequentially. In squared-error gradient boosting, the next tree fits residuals $r_i=y_i-\hat y_i$ and updates

$$
\hat f_{m+1}(x)=\hat f_m(x)+\nu h_m(x),
$$

where $\nu$ is a shrinkage rate.

> [!example] One boosting residual step {#ex:08-trees-and-ensembles-boosting}
> **Problem.** Current predictions for three regression examples are $(2,2,2)$ and labels are $(3,1,4)$. A shallow tree predicts residuals $(1,-1,2)$. With shrinkage $\nu=0.2$, update predictions.
>
> **Setup.** Residual boosting adds $0.2h_m(x)$ to the current prediction.
>
> **Steps.**
> 1. Residual tree contribution is $(0.2,-0.2,0.4)$.
> 2. Add to current predictions: $(2.2,1.8,2.4)$.
> 3. The update moves toward the labels without fully fitting the residual tree.
>
> **Answer.** Updated predictions are $(2.2,1.8,2.4)$.
>
> **Check.** Shrinkage makes boosting slower but often improves validation behavior.

Feature importance is predictive, not causal. A split on ZIP code, device type, or customer ID can be strong because of leakage or proxy structure. The model card should report validation evidence, leakage review, and whether importance is stable under resampling.

## Working Method

1. List candidate splits.
2. Compute impurity or loss reduction.
3. Grow recursively with stopping constraints.
4. Prune or tune depth/min-leaf size by validation.
5. For ensembles, state vote/average/boosting rule.

## Common Failure Mode

The common failure is reading feature importance causally. Repair by calling it predictive split utility unless a causal design supports stronger claims.

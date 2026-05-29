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

How does a survey-level tree chapter explain split search, pruning, and ensemble aggregation without overstating source support?

## Answer

> [!def] Machine Learning Trees And Ensembles {#def:machine-learning-trees-and-ensembles}
> A decision tree recursively partitions feature space with rules such as $x_j\le c$ and predicts a leaf value. Ensembles combine many weak or unstable predictors through averaging, voting, bagging, random feature selection, or boosting.

This chapter is a clean-room survey extension. The first-wave sources support online learning, boosting vocabulary, validation, and generalization diagnosis. CART split search, pruning, bagging, and random forests are standard-syllabus continuation topics. They are taught here for model-family literacy, not claimed as fully source-backed by a normalized external tree text.

For classification, Gini impurity is:

$$
G(S)=1-\sum_k p_k^2.
$$

A split is useful when weighted child impurity is lower than parent impurity. For a numeric feature, sort the distinct observed values and test thresholds between adjacent values; for each candidate threshold, compute left and right impurities and choose the largest reduction. Bagging trains trees on bootstrap samples and votes. Random forests add feature randomness. Boosting fits new weak learners to correct previous errors or gradients.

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

> [!example] Threshold search {#ex:08-trees-and-ensembles-threshold-search}
> **Problem.** Four one-dimensional examples are sorted as $(x,y)=(1,0),(2,0),(4,1),(7,1)$. Test candidate thresholds $c=1.5,3,5.5$ using Gini impurity.
>
> **Setup.** A threshold sends $x\le c$ left and $x>c$ right.
>
> **Steps.**
> 1. At $c=1.5$, left is pure $(0)$ and right has $(0,1,1)$, so weighted Gini is $(1/4)0+(3/4)(4/9)=1/3$.
> 2. At $c=3$, both children are pure, so weighted Gini is $0$.
> 3. At $c=5.5$, left has $(0,0,1)$ and right is pure, so weighted Gini is $(3/4)(4/9)+(1/4)0=1/3$.
>
> **Answer.** The best threshold among these candidates is $c=3$.
>
> **Check.** Split search compares all candidate reductions, not just the first visually plausible cut.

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

Pre-pruning stops growth before a branch is created. Post-pruning first grows a larger tree, then removes branches whose validation or penalized score is not worth their complexity. A student report should say which knob was tuned and on which split of the data. Tuning depth on the final test set leaks model-selection information.

Bagging and random forests attack variance. Bootstrap samples make different trees; feature subsampling prevents the same dominant predictor from controlling every split. Boosting attacks bias by adding learners sequentially. In squared-error gradient boosting, the next tree fits residuals $r_i=y_i-\hat y_i$ and updates

$$
\hat f_{m+1}(x)=\hat f_m(x)+\nu h_m(x),
$$

where $\nu$ is a shrinkage rate.

For a random forest classifier with $B$ trees, the prediction is usually a majority vote or averaged class probability:

$$
\hat p(y=k\mid x)={1\over B}\sum_{b=1}^B \mathbf 1\{h_b(x)=k\}.
$$

This aggregation is the teaching point: one unstable tree may change greatly under small data perturbations, while the forest averages many such changes. If all trees see the same dominant leakage feature, however, averaging does not repair the design.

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

For differentiable losses, gradient boosting generalizes the residual idea: fit the next weak learner to the negative gradient of the current objective. For squared error, that negative gradient is exactly the residual. For classification, the same principle is applied to a probabilistic or margin-based loss, so the report should name the loss instead of saying only "boosting."

Feature importance is predictive, not causal. A split on ZIP code, device type, or customer ID can be strong because of leakage or proxy structure. The model card should report validation evidence, leakage review, and whether importance is stable under resampling.

## Source Scope

The chapter's replacement claim is intentionally narrow: it teaches the mechanics needed to read and compare trees, forests, and boosting inside an introductory ML survey. It does not replace a full CART or ensemble monograph. The clean-room source spine supplies the teaching plan; the chapter-level source map marks the tree-specific pieces as continuation-derived.

## Working Method

1. List candidate splits.
2. Compute impurity or loss reduction.
3. Grow recursively with stopping constraints.
4. Prune or tune depth/min-leaf size by validation.
5. For ensembles, state vote, average, or boosting rule.
6. State the source boundary when tree-specific claims are survey continuation material.

## Common Failure Mode

The common failure is reading feature importance causally. Repair by calling it predictive split utility unless a causal design supports stronger claims.

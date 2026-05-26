---
title: Linear Models
status: tested
sources:
  - machine-learning-repo-derived ch.teaching-synthesis; detailed alignment references are in source-map.md
kg_deps:
  def:machine-learning-linear-models:
    - def:machine-learning-loss-and-risk
  thm:machine-learning-linear-models-test:
    - def:machine-learning-linear-models
exports:
  - def:machine-learning-linear-models
  - thm:machine-learning-linear-models-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do linear models connect features, geometry, and fitting?

## Answer

> [!def] Machine Learning Linear Models {#def:machine-learning-linear-models}
> A linear model predicts with an affine function of features. For regression, with design matrix $X\in\mathbb R^{n\times p}$ and weights $w\in\mathbb R^p$, predictions are $\hat y=Xw$ or $\hat y=Xw+b\mathbf 1$. For classification, class scores are linear functions before a threshold, softmax, or margin rule.

Linear regression with squared loss solves:

$$
\min_w \|Xw-y\|_2^2.
$$

When $X^\top X$ is invertible, the normal equations give:

$$
X^\top Xw=X^\top y,\qquad \hat w=(X^\top X)^{-1}X^\top y.
$$

The geometric view from MML Ch 9: $X\hat w$ is the projection of $y$ onto the column space of $X$. The residual $r=y-X\hat w$ is orthogonal to every column of $X$.

> [!thm] Machine Learning Linear Models Test {#thm:machine-learning-linear-models-test}
> A fitted linear-regression answer is complete when it states $X$, $y$, parameter shape, objective, fitting equation, residuals, and prediction rule for new inputs.
> [!proof]
> These pieces identify the vector space, the optimization target, and the map used after training. Omitting any one confuses fitting with prediction or hides a dimension error.

> [!example] Fit one-feature regression {#ex:03-linear-models-routine}
> **Problem.** Fit $y=w_0+w_1x$ to points $(0,1),(1,3),(2,5)$.
>
> **Setup.** Use $X=\begin{bmatrix}1&0\\1&1\\1&2\end{bmatrix}$ and $y=(1,3,5)^\top$.
>
> **Steps.**
> 1. The points lie exactly on $y=1+2x$.
> 2. Thus $w=(w_0,w_1)=(1,2)$ satisfies $Xw=y$.
> 3. Residuals are $(0,0,0)$.
>
> **Answer.** The fitted model is $\hat y=1+2x$.
>
> **Check.** For $x=3$, prediction is $7$; this uses the learned rule, not another row from training data.

> [!example] Residual diagnostic {#ex:03-linear-models-diagnostic}
> **Problem.** A student fits $y=w_1x$ to $(0,1),(1,3),(2,5)$ and reports slope $3$ because the middle point has $y/x=3$.
>
> **Setup.** The model omitted an intercept.
>
> **Steps.**
> 1. At $x=0$, every model $w_1x$ predicts $0$.
> 2. The first target is $1$, so residual cannot be zero.
> 3. Add an intercept or accept misspecification.
>
> **Answer.** The ratio shortcut is invalid; it changes the hypothesis class.
>
> **Check.** Linear in parameters does not mean "line through the origin" unless the intercept is excluded deliberately.


> [!example] Linear classification bridge {#ex:03-linear-models-classification}
> **Problem.** A linear classifier uses score $s(x)=w^T x+b$ with $w=(2,-1)$ and $b=-1$. Classify $x=(2,1)$ by the sign rule.
>
> **Setup.** Compute the affine score, then threshold at zero.
>
> **Steps.**
> 1. Form the dot product: $w^T x=2\cdot2+(-1)\cdot1=3$.
> 2. Add the intercept: $s(x)=3-1=2$.
> 3. Since $2>0$, assign the positive class.
>
> **Answer.** The point is classified as positive.
>
> **Check.** The same linear algebra supports regression predictions and margin-style classification; only the loss and decision rule change.

## Working Method

1. Build $X$ with one row per example and one column per feature.
2. Confirm shapes of $X$, $w$, and $y$.
3. Choose squared, logistic, hinge, or another compatible loss.
4. Fit by normal equations or gradient method.
5. Inspect residuals, coefficients, and held-out error.

## Common Failure Mode

The common failure is treating coefficient size as importance when features have different units. Repair by standardizing features or interpreting coefficients in original units.

---
title: Kernels
status: tested
sources:
  - machine-learning-repo-derived ch.teaching-synthesis; detailed alignment references are in source-map.md
kg_deps:
  def:machine-learning-kernels:
    - def:machine-learning-linear-models
  thm:machine-learning-kernels-test:
    - def:machine-learning-kernels
exports:
  - def:machine-learning-kernels
  - thm:machine-learning-kernels-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How can a model use nonlinear features without writing them explicitly?

## Answer

> [!def] Machine Learning Kernels {#def:machine-learning-kernels}
> A kernel is a symmetric positive semidefinite function $k(x,z)$ that acts like an inner product $k(x,z)=\langle \phi(x),\phi(z)\rangle$ in a feature space. The Gram matrix $K$ has entries $K_{ij}=k(x_i,x_j)$.

The kernel trick replaces explicit features by similarities. A polynomial kernel $k(x,z)=(1+xz)^2$ corresponds to nonlinear features. An RBF kernel

$$
k(x,z)=\exp\left(-{\|x-z\|^2\over 2\sigma^2}\right)
$$

compares points by distance. For SVMs, margins and support vectors are expressed through dot products, so kernels can create nonlinear decision boundaries while the optimization still uses $K$.

A valid Gram matrix must be positive semidefinite: for all vectors $a$, $a^\top K a\ge 0$.

> [!thm] Machine Learning Kernels Test {#thm:machine-learning-kernels-test}
> A kernel-method solution is complete when it gives the kernel formula, Gram matrix, PSD justification or known valid family, and the role of similarities in prediction or margin fitting.
> [!proof]
> Kernel methods operate through pairwise similarities. If the similarity is not PSD, it may not be an inner product and the standard convex margin machinery no longer applies.

> [!example] Polynomial Gram matrix {#ex:07-kernels-routine}
> **Problem.** For points $x=(0,1,2)$ and kernel $k(x,z)=(1+xz)^2$, compute $K$.
>
> **Setup.** Fill $K_{ij}=k(x_i,x_j)$.
>
> **Steps.**
> 1. With $x=0$, entries are $(1,1,1)$.
> 2. With $x=1$, entries are $(1,4,9)$.
> 3. With $x=2$, entries are $(1,9,25)$.
>
> **Answer.** $K=\begin{bmatrix}1&1&1\\1&4&9\\1&9&25\end{bmatrix}$.
>
> **Check.** The matrix is symmetric, as any valid kernel Gram matrix must be.

> [!example] Feature-map diagnostic {#ex:07-kernels-diagnostic}
> **Problem.** A student says an RBF SVM is "just linear in the original input."
>
> **Setup.** The separating hyperplane is linear in feature space, not usually in input space.
>
> **Steps.**
> 1. Identify the kernel as an implicit feature inner product.
> 2. Note that prediction depends on $k(x_i,x)$ to support vectors.
> 3. Explain that level sets can be nonlinear in original coordinates.
>
> **Answer.** The model is linear in $\phi(x)$ but can be nonlinear in $x$.
>
> **Check.** This distinction is the point of kernel methods.


> [!example] Support-vector prediction form {#ex:07-kernels-support-vector-prediction}
> **Problem.** A kernel classifier has two support vectors with coefficients $\alpha_1y_1=0.8$, $\alpha_2y_2=-0.3$, bias $b=-0.1$, and kernel values $K(x_1,x)=0.5$, $K(x_2,x)=0.2$. Predict the sign.
>
> **Setup.** Use $f(x)=\sum_i \alpha_i y_i K(x_i,x)+b$.
>
> **Steps.**
> 1. Weighted kernel sum is $0.8\cdot0.5+(-0.3)\cdot0.2=0.40-0.06=0.34$.
> 2. Add bias: $f(x)=0.34-0.10=0.24$.
> 3. The sign is positive.
>
> **Answer.** The classifier predicts the positive class.
>
> **Check.** Only support vectors with nonzero coefficients appear in the prediction.

## Working Method

1. Pick a kernel matched to data geometry.
2. Compute or reason about $K$.
3. Verify PSD by known kernel family or direct check for small cases.
4. Fit the dual/margin model.
5. Interpret support vectors and similarity scale.

## Common Failure Mode

The common failure is choosing a very small RBF bandwidth, making each point similar only to itself. Repair by tuning $\sigma$ with validation and inspecting the Gram matrix.

---
title: Eigenvalue Computation
status: tested
sources:
  - numerical-analysis-repo-derived section 8
kg_deps:
  def:numerical-analysis-shifted-inverse-iteration:
    - def:numerical-analysis-eigenvalue-computation
  def:numerical-analysis-eigen-residual:
    - def:numerical-analysis-eigenvalue-computation
  thm:numerical-analysis-eigenvalue-computation-test:
    - def:numerical-analysis-eigenvalue-computation
    - def:numerical-analysis-shifted-inverse-iteration
    - def:numerical-analysis-eigen-residual
exports:
  - def:numerical-analysis-eigenvalue-computation
  - def:numerical-analysis-shifted-inverse-iteration
  - def:numerical-analysis-eigen-residual
  - thm:numerical-analysis-eigenvalue-computation-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How are eigenvalues approximated in practice, and how should an approximate eigenpair be verified?

## Objections

One objection says that the method is only a computational recipe, so definitions and hypotheses can wait until after the answer is computed.

Another objection says that a small printed residual or a plausible graph is enough evidence of correctness.

A third objection says that error analysis is optional once a standard algorithm has been selected.

## On The Contrary

Numerical eigenvalue work usually uses iteration, transformations, and eigen-residuals rather than roots of characteristic polynomials.

## Main Answer

> [!def] Power method {#def:numerical-analysis-eigenvalue-computation}
> The power method repeatedly applies `A` and normalizes, aiming at a dominant eigenvector when a dominant eigenvalue is separated.

> [!def] Shifted inverse iteration {#def:numerical-analysis-shifted-inverse-iteration}
> Shifted inverse iteration solves `(A-sigma I)y=x` repeatedly to emphasize eigenvalues near the shift `sigma`.

> [!def] Eigen-residual {#def:numerical-analysis-eigen-residual}
> For an approximate eigenpair `(lambda_hat,v_hat)`, the eigen-residual is `Av_hat-lambda_hat v_hat`.

The characteristic polynomial is usually a poor numerical route because coefficients and roots can be sensitive.
Power-method convergence depends on a starting component in the dominant eigendirection and on the ratio of subdominant to dominant eigenvalue magnitudes.
QR iteration uses orthogonal transformations, often after Hessenberg reduction, to reveal eigenvalues while preserving numerical stability.
Residual interpretation is clearest for normal matrices; nonnormal eigenproblems can be much more sensitive.

### Working Method

1. State the exact mathematical target and the available numerical data.
2. Choose a method whose hypotheses match the target.
3. State the relevant scale: norm, tolerance, step size, mesh, or residual.
4. Carry out the computation while tracking conditioning and stability limits.
5. Verify the result with a residual, perturbation, refinement, or invariant check.

> [!example] Power method on a diagonal matrix {#ex:numerical-analysis-power-diagonal}
> **Problem.** Power method on a diagonal matrix.
> **Setup.** Let `A=diag(3,1)` and start with `(1,1)`.
> **Steps.**
> 1. After one multiplication and normalization, get `(1,1/3)`.
> 2. After a second, get `(1,1/9)`.
> 3. The second component shrinks by a factor of `1/3`.
> **Answer.** The vector approaches the dominant eigendirection.
> **Check.** The observed rate matches the spectral ratio.

> [!example] Check an eigenpair {#ex:numerical-analysis-eigen-residual-check}
> **Problem.** Check an eigenpair.
> **Setup.** Suppose `||Av-lambda v||=2e-8` with `||v||=1`.
> **Steps.**
> 1. Report the residual norm.
> 2. Compare it with `||A||` and the desired tolerance.
> 3. Add a sensitivity warning for nonnormal matrices.
> **Answer.** The residual is necessary evidence.
> **Check.** The interpretation names normalization and structure.

> [!thm] Eigenvalue Computation Test {#thm:numerical-analysis-eigenvalue-computation-test}
> A solution using eigenvalue computation is complete when it states the target, names the method, checks the hypotheses, reports the error scale, and verifies the computed result against the original numerical question.
> [!proof]
> The target fixes what the computation is supposed to approximate. The method and hypotheses say when the approximation is legitimate. The error scale prevents unqualified digit claims. The final check connects the computed object back to the original problem rather than to a copied pattern.

## Teaching Expansion

The characteristic polynomial is a poor numerical path because coefficient perturbations can move roots badly. Iterative matrix methods use multiplication, orthogonal transformations, and linear solves instead. The Rayleigh quotient `rho(x)=x^T A x / x^T x` is the natural eigenvalue estimate for a trial vector; for symmetric matrices it gives a best scalar fit in the direction `x`.

Power iteration converges at a rate controlled by `|lambda_2/lambda_1|` when there is a unique dominant eigenvalue and the starting vector has a component in its eigenvector direction. For `A=diag(4,2)` and `x0=(1,1)`, repeated multiplication gives `(4,2)`, then `(16,4)`. After normalization, the second component shrinks by about `1/2` each step.

Shifted inverse iteration solves `(A-sigma I)y=x` and normalizes. It targets the eigenvalue nearest `sigma`; convergence improves when the shift is close, but each step requires a linear solve. Rayleigh quotient iteration updates the shift from the current vector and can converge very fast for symmetric problems, but it is a local method.

QR iteration repeatedly factors `A_k=Q_k R_k` and sets `A_{k+1}=R_k Q_k`. This is an orthogonal similarity transformation, so eigenvalues are preserved while the matrix tends toward triangular or diagonal form under appropriate conditions. Production QR first reduces a dense matrix to Hessenberg form, then uses shifts for speed.

Residual interpretation depends on normality. If `r=A x - mu x`, then for a symmetric or normal matrix, a small residual means `mu` is close to some eigenvalue. For nonnormal matrices, small residuals can coexist with sensitive eigenvectors and misleading eigenvalue estimates; pseudospectral behavior matters.

Pseudocode for inverse iteration:

```text
choose shift sigma and normalized x
factor A - sigma I once if sigma is fixed
repeat
  solve (A - sigma I) y = x
  x = y / ||y||
  mu = Rayleigh quotient of x
  stop when ||A x - mu x|| is small on the chosen scale
```

## Common Failure Mode

The common failure is to report a number or formula without the assumptions and verification evidence that make it numerically meaningful. The repair is to write the target, method, error scale, and check before interpreting the result.

## Practice Directions

- Work one routine computation with all hypotheses named.
- Work one near-miss where a method assumption fails.
- Include one residual, refinement, perturbation, conditioning, or stability check.
- Explain what the computed answer does and does not prove.

## Replies

To the first objection: a recipe becomes numerical analysis only when the object and hypotheses are visible.

To the second objection: residuals and plots are useful evidence only after scale and conditioning have been stated.

To the third objection: standard algorithms still require an error model and a verification check for the problem at hand.

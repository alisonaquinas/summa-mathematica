---
title: Least Squares
status: tested
sources:
  - numerical-analysis-repo-derived ch.9
kg_deps:
  def:numerical-analysis-normal-equations:
    - def:numerical-analysis-least-squares
  def:numerical-analysis-qr-least-squares:
    - def:numerical-analysis-least-squares
  def:numerical-analysis-svd-rank-diagnostic:
    - def:numerical-analysis-least-squares
  def:numerical-analysis-scaled-least-squares:
    - def:numerical-analysis-least-squares
  thm:numerical-analysis-least-squares-test:
    - def:numerical-analysis-least-squares
    - def:numerical-analysis-normal-equations
    - def:numerical-analysis-qr-least-squares
    - def:numerical-analysis-svd-rank-diagnostic
    - def:numerical-analysis-scaled-least-squares
exports:
  - def:numerical-analysis-least-squares
  - def:numerical-analysis-normal-equations
  - def:numerical-analysis-qr-least-squares
  - def:numerical-analysis-svd-rank-diagnostic
  - def:numerical-analysis-scaled-least-squares
  - thm:numerical-analysis-least-squares-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should an overdetermined system be approximated and interpreted?

## Objections

One objection says that the method is only a computational recipe, so definitions and hypotheses can wait until after the answer is computed.

Another objection says that a small printed residual or a plausible graph is enough evidence of correctness.

A third objection says that error analysis is optional once a standard algorithm has been selected.

## On The Contrary

Least squares is an approximation problem: the residual is generally nonzero but orthogonal to the fitting space at the optimum.

## Main Answer

> [!def] Least-squares problem {#def:numerical-analysis-least-squares}
> For `Ax approx b`, least squares seeks `x` minimizing `||Ax-b||_2`.

> [!def] Normal equations {#def:numerical-analysis-normal-equations}
> The normal equations `A^T A x=A^T b` express residual orthogonality to the column space of `A`.

> [!def] QR least squares {#def:numerical-analysis-qr-least-squares}
> QR least squares factors `A=QR` and solves `R x=Q^T b`, avoiding the condition-number squaring of normal equations.

> [!def] SVD rank diagnostic {#def:numerical-analysis-svd-rank-diagnostic}
> An SVD rank diagnostic reads singular values to decide which coefficient directions are well determined, nearly undetermined, or rank deficient.

> [!def] Scaled least squares {#def:numerical-analysis-scaled-least-squares}
> Scaled least squares rescales columns or variables before solving so unit choices do not masquerade as mathematical sensitivity.

The residual need not vanish. The optimality condition is `A^T(b-Ax)=0`.
Normal equations show geometry but can square the condition number and damage coefficient accuracy.
QR is a standard stable route for full-rank least squares. SVD gives rank and sensitivity diagnostics.
A small residual does not imply stable coefficients when columns are nearly dependent.

### Working Method

1. State the exact mathematical target and the available numerical data.
2. Choose a method whose hypotheses match the target.
3. State the relevant scale: norm, tolerance, step size, mesh, or residual.
4. Carry out the computation while tracking conditioning and stability limits.
5. Verify the result with a residual, perturbation, refinement, or invariant check.

> [!example] Fit a line to three points {#ex:numerical-analysis-line-fit}
> **Problem.** Fit a line to three points.
> **Setup.** Fit `y=a+bt` to `(0,1)`, `(1,2)`, `(2,2)`.
> **Steps.**
> 1. Use `A=[[1,0],[1,1],[1,2]]` and `b=(1,2,2)`.
> 2. Normal equations are `[[3,3],[3,5]](a,b)=(5,6)`.
> 3. Solving gives `a=7/6`, `b=1/2`.
> 4. The residual is orthogonal to both columns.
> **Answer.** The fitted line is `y=7/6+(1/2)t`.
> **Check.** Residual orthogonality verifies optimality.

> [!example] Normal equations warning {#ex:numerical-analysis-normal-warning}
> **Problem.** Normal equations warning.
> **Setup.** Consider nearly dependent columns.
> **Steps.**
> 1. Many coefficient vectors may predict similar data.
> 2. `A^T A` magnifies conditioning.
> 3. QR or SVD gives safer diagnostics.
> **Answer.** The method choice affects coefficient reliability.
> **Check.** Residual size and coefficient sensitivity are separated.

> [!thm] Least Squares Test {#thm:numerical-analysis-least-squares-test}
> A solution using least squares is complete when it states the target, names the method, checks the hypotheses, reports the error scale, and verifies the computed result against the original numerical question.
> [!proof]
> The target fixes what the computation is supposed to approximate. The method and hypotheses say when the approximation is legitimate. The error scale prevents unqualified digit claims. The final check connects the computed object back to the original problem rather than to a copied pattern.

## Teaching Expansion

Least squares solves `min ||A x-b||_2`. At the minimizer, the residual is orthogonal to the column space: `A^T(b-Ax)=0`. The normal equations `A^T A x=A^T b` express that condition, but forming `A^T A` squares the condition number and can turn a marginal problem into an unreliable one.

QR least squares avoids that squaring. If `A=Q R` with orthonormal columns in `Q`, then `min ||A x-b||` becomes `min ||R x - Q^T b||` plus an unchanged orthogonal residual component. Solve the triangular system `R x=Q^T b`. Householder QR is the standard dense stable method; modified Gram-Schmidt is easier to teach but less robust unless reorthogonalized.

SVD gives the diagnostic route. If `A=U Sigma V^T`, then small singular values reveal directions in parameter space that are poorly determined by the data. In rank-deficient or nearly rank-deficient problems, the minimum-norm solution discards or regularizes directions with tiny singular values. Scaling columns before solving can also reduce misleading coefficient sensitivity.

Worked QR-sized example: fitting `y=a+b x` to `(0,1),(1,2),(2,2)` uses design rows `(1,0),(1,1),(1,2)`. The normal equations are `3a+3b=5` and `3a+5b=6`, so `b=0.5`, `a=7/6`, and residuals are `-1/6, 1/3, -1/6`. Their sum and weighted sum by `x` are zero, confirming residual orthogonality.

Explicit QR computation for the same fit. With
`A=[[1,0],[1,1],[1,2]]`, the thin QR columns are
`q1=(1,1,1)/sqrt(3)` and `q2=(-1,0,1)/sqrt(2)`. Then
`R=[[sqrt(3),sqrt(3)],[0,sqrt(2)]]` and
`Q^T b=(5/sqrt(3),1/sqrt(2))`. Back substitution gives
`sqrt(2)b_slope=1/sqrt(2)`, so `b_slope=1/2`; then
`sqrt(3)a+sqrt(3)/2=5/sqrt(3)`, so `a=7/6`. This reaches the normal-equation answer without forming `A^T A`.

SVD rank diagnostic trace:

| singular values | tolerance | numerical rank | coefficient policy |
|---|---:|---:|---|
| `(10, 1, 1e-8)` | `1e-12` | `3` | keep all directions but warn sensitivity |
| `(10, 1, 1e-8)` | `1e-6` | `2` | drop or regularize tiny direction |
| `(10, 1, 0)` | any positive tol | `2` | report minimum-norm rank-deficient solution |

Rank choice is part of the model report. A tiny residual with a tiny singular value can still mean the coefficients are not trustworthy.

Pseudocode for stable dense least squares:

```text
scale columns if units differ strongly
compute Householder QR of A
solve R x = Q^T b
compute residual r = b - A x
inspect rank or singular values if coefficients are unstable
```

Parameter accuracy and residual size are not the same. A small residual says the model fits the data; a large condition number says many coefficient vectors may fit almost equally well.

2026-05-29 rank and scaling diagnostic:

| diagnostic | numeric evidence | risk found | reporting certificate |
|---|---:|---|---|
| residual orthogonality | residuals `(-1/6,1/3,-1/6)` sum to `0` and weighted sum to `0` | fit optimality, not coefficient stability | report residual norm separately |
| normal equations | `A^T A` used | condition number squared | prefer QR for dense full-rank solve |
| SVD tolerance | singular values `(10,1,1e-8)` with tol `1e-6` | numerical rank `2` | state rank policy before coefficients |
| column scaling | strongly different units | coefficients can reflect units, not signal | scale columns and map coefficients back |

The least-squares certificate includes solver route, residual, rank tolerance, and scaling policy. Without those, fitted coefficients are not audit-ready.

## Common Failure Mode

The common failure is to solve normal equations, print coefficients, and ignore rank. The repair is to use QR for stable full-rank solves, inspect SVD when sensitivity appears, and report residuals separately from coefficient reliability.

## Practice Directions

- Work one routine computation with all hypotheses named.
- Work one near-miss where a method assumption fails.
- Include one residual, refinement, perturbation, conditioning, or stability check.
- Explain what the computed answer does and does not prove.

## Replies

To the first objection: a recipe becomes numerical analysis only when the object and hypotheses are visible.

To the second objection: residuals and plots are useful evidence only after scale and conditioning have been stated.

To the third objection: standard algorithms still require an error model and a verification check for the problem at hand.

---
title: Least Squares
status: tested
sources:
  - numerical-analysis-repo-derived section 9
kg_deps:
  def:numerical-analysis-normal-equations:
    - def:numerical-analysis-least-squares
  def:numerical-analysis-qr-least-squares:
    - def:numerical-analysis-least-squares
  thm:numerical-analysis-least-squares-test:
    - def:numerical-analysis-least-squares
    - def:numerical-analysis-normal-equations
    - def:numerical-analysis-qr-least-squares
exports:
  - def:numerical-analysis-least-squares
  - def:numerical-analysis-normal-equations
  - def:numerical-analysis-qr-least-squares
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

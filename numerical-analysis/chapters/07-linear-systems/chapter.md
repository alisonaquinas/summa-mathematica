---
title: Linear Systems
status: tested
sources:
  - numerical-analysis-repo-derived section 7
kg_deps:
  def:numerical-analysis-pivoting:
    - def:numerical-analysis-linear-systems
  def:numerical-analysis-lu-factorization:
    - def:numerical-analysis-linear-systems
  thm:numerical-analysis-linear-systems-test:
    - def:numerical-analysis-linear-systems
    - def:numerical-analysis-pivoting
    - def:numerical-analysis-lu-factorization
exports:
  - def:numerical-analysis-linear-systems
  - def:numerical-analysis-pivoting
  - def:numerical-analysis-lu-factorization
  - thm:numerical-analysis-linear-systems-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a numerical solution of `Ax=b` be computed and interpreted?

## Objections

One objection says that the method is only a computational recipe, so definitions and hypotheses can wait until after the answer is computed.

Another objection says that a small printed residual or a plausible graph is enough evidence of correctness.

A third objection says that error analysis is optional once a standard algorithm has been selected.

## On The Contrary

A linear solve must control elimination growth, conditioning, residuals, and the relation between backward and forward error.

## Main Answer

> [!def] Gaussian elimination {#def:numerical-analysis-linear-systems}
> Gaussian elimination uses row operations to reduce a system to triangular form and then uses back substitution.

> [!def] Pivoting {#def:numerical-analysis-pivoting}
> Pivoting permutes rows or columns during elimination to avoid small pivots and reduce numerical growth.

> [!def] LU factorization {#def:numerical-analysis-lu-factorization}
> An LU factorization writes a matrix, often after permutation, as lower and upper triangular factors for efficient solves.

With partial pivoting, the practical factorization is `PA=LU`, where `P` records row exchanges.
Cholesky factorization applies to symmetric positive definite matrices and should not be used without those hypotheses.
Iterative solvers trade exact factorization for repeated approximation and need residual stopping rules and often preconditioning.
A small residual is interpreted through conditioning before it becomes a forward-error statement.

### Working Method

1. State the exact mathematical target and the available numerical data.
2. Choose a method whose hypotheses match the target.
3. State the relevant scale: norm, tolerance, step size, mesh, or residual.
4. Carry out the computation while tracking conditioning and stability limits.
5. Verify the result with a residual, perturbation, refinement, or invariant check.

> [!example] Why pivoting matters {#ex:numerical-analysis-pivoting-warning}
> **Problem.** Why pivoting matters.
> **Setup.** Suppose the first pivot is tiny compared with a lower entry in the same column.
> **Steps.**
> 1. Elimination without row exchange creates large multipliers.
> 2. Swap rows so the larger entry is used as pivot.
> 3. Record the permutation in `PA=LU`.
> 4. Check the residual after back substitution.
> **Answer.** Pivoting improves finite-precision behavior without changing the solution set.
> **Check.** The permutation is part of the method.

> [!example] Residual scale {#ex:numerical-analysis-residual-conditioning}
> **Problem.** Residual scale.
> **Setup.** A solve has relative residual `1e-12` and condition estimate `1e10`.
> **Steps.**
> 1. Multiply scales to estimate possible forward-error amplification.
> 2. The crude warning scale is `1e-2`.
> 3. The residual is excellent but not a full accuracy certificate.
> **Answer.** Conditioning limits the interpretation of the residual.
> **Check.** The forward-error warning is explicit.

> [!thm] Linear Systems Test {#thm:numerical-analysis-linear-systems-test}
> A solution using linear systems is complete when it states the target, names the method, checks the hypotheses, reports the error scale, and verifies the computed result against the original numerical question.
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

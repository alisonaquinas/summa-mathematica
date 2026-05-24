---
title: Quadrature
status: tested
sources:
  - numerical-analysis-repo-derived section 6
kg_deps:
  def:numerical-analysis-composite-rule:
    - def:numerical-analysis-quadrature
  def:numerical-analysis-degree-of-exactness:
    - def:numerical-analysis-quadrature
  thm:numerical-analysis-quadrature-test:
    - def:numerical-analysis-quadrature
    - def:numerical-analysis-composite-rule
    - def:numerical-analysis-degree-of-exactness
exports:
  - def:numerical-analysis-quadrature
  - def:numerical-analysis-composite-rule
  - def:numerical-analysis-degree-of-exactness
  - thm:numerical-analysis-quadrature-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a definite integral be approximated and checked when exact integration is unavailable?

## Objections

One objection says that the method is only a computational recipe, so definitions and hypotheses can wait until after the answer is computed.

Another objection says that a small printed residual or a plausible graph is enough evidence of correctness.

A third objection says that error analysis is optional once a standard algorithm has been selected.

## On The Contrary

A quadrature rule is reliable only through its smoothness assumptions, degree of exactness, error behavior, and refinement checks.

## Main Answer

> [!def] Quadrature rule {#def:numerical-analysis-quadrature}
> A quadrature rule approximates an integral by a weighted sum of function values.

> [!def] Composite rule {#def:numerical-analysis-composite-rule}
> A composite rule applies a basic quadrature rule on subintervals and sums the contributions.

> [!def] Degree of exactness {#def:numerical-analysis-degree-of-exactness}
> The degree of exactness is the largest polynomial degree integrated exactly by the rule for all polynomials up to that degree.

Midpoint samples panel centers, trapezoid connects endpoints by lines, and Simpson fits a quadratic through paired panels.
Composite midpoint and trapezoid rules have second-order behavior for smooth functions; composite Simpson has fourth-order behavior under its usual hypotheses.
Gaussian quadrature chooses nodes and weights to maximize polynomial exactness for a fixed number of samples.
Refinement compares related meshes and looks for the expected shrinkage in differences.

### Working Method

1. State the exact mathematical target and the available numerical data.
2. Choose a method whose hypotheses match the target.
3. State the relevant scale: norm, tolerance, step size, mesh, or residual.
4. Carry out the computation while tracking conditioning and stability limits.
5. Verify the result with a residual, perturbation, refinement, or invariant check.

> [!example] Simpson on a quadratic {#ex:numerical-analysis-simpson-quadratic}
> **Problem.** Simpson on a quadratic.
> **Setup.** Approximate `int_0^2 x^2 dx` with one Simpson panel.
> **Steps.**
> 1. Use nodes `0`, `1`, and `2`.
> 2. Compute `(2/6)(0+4*1+4)`.
> 3. The value is `8/3`.
> **Answer.** Simpson is exact on this quadratic.
> **Check.** The example demonstrates degree of exactness, not universal exactness.

> [!example] Composite trapezoid refinement {#ex:numerical-analysis-trapezoid-refinement}
> **Problem.** Composite trapezoid refinement.
> **Setup.** Compare trapezoid results at `h` and `h/2`.
> **Steps.**
> 1. Compute both sums.
> 2. Compare `|T_{h/2}-T_h|`.
> 3. For a smooth second-order range, another halving should reduce the difference by about four.
> **Answer.** Refinement gives evidence of convergence.
> **Check.** One mesh alone is not enough.

> [!thm] Quadrature Test {#thm:numerical-analysis-quadrature-test}
> A solution using quadrature is complete when it states the target, names the method, checks the hypotheses, reports the error scale, and verifies the computed result against the original numerical question.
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

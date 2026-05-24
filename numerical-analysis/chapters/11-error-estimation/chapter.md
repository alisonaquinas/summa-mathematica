---
title: Error Estimation
status: tested
sources:
  - numerical-analysis-repo-derived section 11
kg_deps:
  def:numerical-analysis-a-posteriori-check:
    - def:numerical-analysis-error-estimation
  def:numerical-analysis-observed-order:
    - def:numerical-analysis-error-estimation
  thm:numerical-analysis-error-estimation-test:
    - def:numerical-analysis-error-estimation
    - def:numerical-analysis-a-posteriori-check
    - def:numerical-analysis-observed-order
exports:
  - def:numerical-analysis-error-estimation
  - def:numerical-analysis-a-posteriori-check
  - def:numerical-analysis-observed-order
  - thm:numerical-analysis-error-estimation-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How can error be estimated across numerical methods without confusing unrelated mechanisms?

## Objections

One objection says that the method is only a computational recipe, so definitions and hypotheses can wait until after the answer is computed.

Another objection says that a small printed residual or a plausible graph is enough evidence of correctness.

A third objection says that error analysis is optional once a standard algorithm has been selected.

## On The Contrary

Reliable numerical verification separates truncation, roundoff, conditioning, stability, residuals, and refinement evidence before recombining them.

## Main Answer

> [!def] Error budget {#def:numerical-analysis-error-estimation}
> An error budget lists the main error sources, their scales, and how each source is estimated or bounded.

> [!def] A posteriori check {#def:numerical-analysis-a-posteriori-check}
> An a posteriori check uses computed quantities such as residuals or refinement differences to assess an approximation after it has been produced.

> [!def] Observed order {#def:numerical-analysis-observed-order}
> Observed order estimates convergence rate from multiple refinements by comparing error or difference ratios.

Start by naming the exact target and the computed quantity.
Separate truncation, roundoff, data error, conditioning amplification, and algorithmic stability.
Residuals test equation mismatch; they become error estimates only through conditioning or problem-specific theory.
Observed convergence requires related refinements, not one lucky computation.

### Working Method

1. State the exact mathematical target and the available numerical data.
2. Choose a method whose hypotheses match the target.
3. State the relevant scale: norm, tolerance, step size, mesh, or residual.
4. Carry out the computation while tracking conditioning and stability limits.
5. Verify the result with a residual, perturbation, refinement, or invariant check.

> [!example] Observed order {#ex:numerical-analysis-observed-rate}
> **Problem.** Observed order.
> **Setup.** Errors at `h`, `h/2`, and `h/4` are `0.04`, `0.010`, and `0.0025`.
> **Steps.**
> 1. Each halving reduces error by a factor of four.
> 2. Solve `2^p=4`.
> 3. The observed order is `p=2`.
> **Answer.** The data support second-order behavior in this range.
> **Check.** Two refinement ratios are better evidence than one point.

> [!example] Build an error budget {#ex:numerical-analysis-error-budget}
> **Problem.** Build an error budget.
> **Setup.** A quadrature computation uses smooth function evaluations in double precision.
> **Steps.**
> 1. List truncation from the rule.
> 2. List roundoff from summing many values.
> 3. List data error if values are measured.
> 4. Add a refinement comparison.
> **Answer.** The final error statement has named components.
> **Check.** Each component has its own scale.

> [!thm] Error Estimation Test {#thm:numerical-analysis-error-estimation-test}
> A solution using error estimation is complete when it states the target, names the method, checks the hypotheses, reports the error scale, and verifies the computed result against the original numerical question.
> [!proof]
> The target fixes what the computation is supposed to approximate. The method and hypotheses say when the approximation is legitimate. The error scale prevents unqualified digit claims. The final check connects the computed object back to the original problem rather than to a copied pattern.

## Teaching Expansion

Error estimation is method-specific. In root finding, a bracket gives a certified location interval; Newton needs residual plus derivative scale. In interpolation, the derivative bound and node product give an a priori bound, while node refinement gives an observed warning. In quadrature, halving `h` should reduce trapezoid error by about `4` and Simpson error by about `16` only in the smooth asymptotic range.

Linear algebra uses computable residuals, but residuals become forward statements only after conditioning. For a least-squares fit, report residual norm, residual orthogonality, rank or singular-value warning, and coefficient scaling. For eigenpairs of a symmetric matrix, `||A x - mu x||` bounds nearness to some eigenvalue; for nonnormal matrices, the same residual is weaker evidence.

ODE error estimates are local until propagated. Embedded pairs estimate one-step local error and control step size, but global accuracy also depends on stability and problem stiffness. A step-rejection history is evidence: frequent rejection at small `h` may indicate stiffness, discontinuity, or wrong tolerance scaling.

Observed order is useful but fragile. If errors at `h`, `h/2`, `h/4` are available, estimate `p = log(E_h/E_{h/2})/log(2)`. This requires comparable error measures and an asymptotic range. Unknown exact solutions require surrogate estimates such as Richardson differences. Roundoff plateaus, nonsmooth data, and adaptive meshes can invalidate the simple ratio.

Pseudocode for an error budget:

```text
list data error, truncation error, roundoff error, and solver residual
attach each item to a computable bound or diagnostic
amplify input and residual terms by conditioning when needed
check observed refinement against expected order
state which terms are estimates, bounds, or unknown risks
```

Example: a quadrature computation with estimates `0.375`, `0.34375`, and extrapolated `0.333333` has a visible truncation story. If the integrand values came from noisy sensors with noise `1e-3`, the final digits beyond that scale should not be claimed even if extrapolation looks high order.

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

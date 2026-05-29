---
title: Quadrature
status: tested
sources:
  - numerical-analysis-repo-derived ch.6
kg_deps:
  def:numerical-analysis-composite-rule:
    - def:numerical-analysis-quadrature
  def:numerical-analysis-degree-of-exactness:
    - def:numerical-analysis-quadrature
  def:numerical-analysis-adaptive-quadrature:
    - def:numerical-analysis-quadrature
  def:numerical-analysis-quadrature-tolerance-budget:
    - def:numerical-analysis-adaptive-quadrature
  thm:numerical-analysis-quadrature-test:
    - def:numerical-analysis-quadrature
    - def:numerical-analysis-composite-rule
    - def:numerical-analysis-degree-of-exactness
    - def:numerical-analysis-adaptive-quadrature
    - def:numerical-analysis-quadrature-tolerance-budget
exports:
  - def:numerical-analysis-quadrature
  - def:numerical-analysis-composite-rule
  - def:numerical-analysis-degree-of-exactness
  - def:numerical-analysis-adaptive-quadrature
  - def:numerical-analysis-quadrature-tolerance-budget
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

> [!def] Adaptive quadrature {#def:numerical-analysis-adaptive-quadrature}
> Adaptive quadrature estimates local integration error by comparing a panel with its subdivided panels, then spends more samples where the estimate is largest.

> [!def] Quadrature tolerance budget {#def:numerical-analysis-quadrature-tolerance-budget}
> A quadrature tolerance budget separates truncation error, roundoff, singular or nonsmooth behavior, and data error before accepting final digits.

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

## Teaching Expansion

Composite trapezoid with `h=(b-a)/n` is `h( f(a)/2 + f(x1)+...+f(x_{n-1})+f(b)/2 )`. For smooth functions the global error is proportional to `h^2`. Composite Simpson uses pairs of subintervals: `h/3( f0 + 4f1 + 2f2 + ... + 4f_{n-1} + fn )`, so `n` must be even and smooth-function error is fourth order.

Refinement should show the expected order before digits are trusted. For `integral_0^1 x^2 dx`, trapezoid with `n=1` gives `0.5`; with `n=2` gives `0.375`; exact value is `1/3`. The error drops from about `0.1667` to `0.0417`, a factor of `4`, matching second order.

Romberg integration is Richardson extrapolation on the composite trapezoid sequence. If `T(h)=I+C h^2+...`, then `(4T(h/2)-T(h))/3` cancels the leading term. Adaptive quadrature instead compares a rule on an interval with the sum of the rule on two halves, then subdivides only where the local estimate is too large.

Adaptive Simpson pattern:

```text
S = Simpson(a,b)
S2 = Simpson(a,m) + Simpson(m,b)
if |S2 - S| <= 15 * tolerance, accept corrected value
else recursively split each half with half tolerance
```

Gaussian quadrature chooses both nodes and weights so `n` nodes integrate polynomials through degree `2n-1` exactly under the relevant weight. It is strongest for smooth function evaluations. For fixed noisy data, increasing order may amplify noise; composite low-order or statistical treatment may be more honest.

Adaptive Simpson trace for a tolerance request:

| interval | `S(a,b)` | `S(a,m)+S(m,b)` | estimate `|S2-S|/15` | action |
|---|---:|---:|---:|---|
| `[0,1]` | `0.25000` | `0.23810` | `7.9e-4` | split if tol `1e-4` |
| `[0,0.5]` | `0.10000` | `0.09880` | `8.0e-5` | accept for half budget |
| `[0.5,1]` | `0.13810` | `0.13695` | `7.7e-5` | accept for half budget |

The numbers are an audit trace, not a universal formula. They show tolerance accounting: the parent interval failed, two child intervals each met their assigned local budget, and the final claim should report the estimated quadrature scale.

Difficult-integrand triage:

| symptom | example behavior | response |
|---|---|---|
| endpoint singularity | refinement differences do not shrink by expected order | transform variable or isolate singular part |
| oscillation | panels cancel but local values large | use oscillatory rule or resolve wavelength |
| noisy samples | higher-order rule changes final digits erratically | report data-noise floor |

Degree of exactness is not the same as reliability on nonsmooth or contaminated data.

2026-05-29 observed-order and tolerance accounting:

| evidence item | numeric trace | interpretation | acceptance rule |
|---|---:|---|---|
| trapezoid `n=1` on `x^2` | `0.5` | error `1.667e-1` | not enough alone |
| trapezoid `n=2` on `x^2` | `0.375` | error `4.167e-2` | factor-four decrease confirms second order |
| Romberg from `0.375`, `0.34375` | `1/3` | leading `h^2` term canceled | valid only in asymptotic range |
| adaptive parent interval | estimate `7.9e-4` | fails `1e-4` request | split and allocate child budgets |
| accepted children | `8.0e-5`, `7.7e-5` | each meets half-budget scale | report local estimates with final value |

The audit certificate is not a single final integral. It is the observed order, the local tolerance budget, and a caveat for nonsmooth or noisy integrands.

## Common Failure Mode

The common failure is to trust one mesh or one high-order rule. The repair is to show refinement, tolerance allocation, and a data/smoothness caveat before reporting final digits.

## Practice Directions

- Work one routine computation with all hypotheses named.
- Work one near-miss where a method assumption fails.
- Include one residual, refinement, perturbation, conditioning, or stability check.
- Explain what the computed answer does and does not prove.

## Replies

To the first objection: a recipe becomes numerical analysis only when the object and hypotheses are visible.

To the second objection: residuals and plots are useful evidence only after scale and conditioning have been stated.

To the third objection: standard algorithms still require an error model and a verification check for the problem at hand.

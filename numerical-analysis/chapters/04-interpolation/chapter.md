---
title: Interpolation
status: tested
sources:
  - numerical-analysis-repo-derived ch.4
kg_deps:
  def:numerical-analysis-divided-differences:
    - def:numerical-analysis-interpolation
  def:numerical-analysis-interpolation-error:
    - def:numerical-analysis-interpolation
  def:numerical-analysis-barycentric-evaluation:
    - def:numerical-analysis-interpolation
  def:numerical-analysis-noisy-data-boundary:
    - def:numerical-analysis-interpolation
  thm:numerical-analysis-interpolation-test:
    - def:numerical-analysis-interpolation
    - def:numerical-analysis-divided-differences
    - def:numerical-analysis-interpolation-error
    - def:numerical-analysis-barycentric-evaluation
    - def:numerical-analysis-noisy-data-boundary
exports:
  - def:numerical-analysis-interpolation
  - def:numerical-analysis-divided-differences
  - def:numerical-analysis-interpolation-error
  - def:numerical-analysis-barycentric-evaluation
  - def:numerical-analysis-noisy-data-boundary
  - thm:numerical-analysis-interpolation-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does one build an interpolating polynomial while controlling node choice and data error?

## Objections

One objection says that the method is only a computational recipe, so definitions and hypotheses can wait until after the answer is computed.

Another objection says that a small printed residual or a plausible graph is enough evidence of correctness.

A third objection says that error analysis is optional once a standard algorithm has been selected.

## On The Contrary

Interpolation is exact at the nodes, but behavior between nodes depends on representation, node placement, and smoothness.

## Main Answer

> [!def] Lagrange interpolant {#def:numerical-analysis-interpolation}
> The Lagrange interpolant through distinct nodes is `p_n(x)=sum f(x_j)L_j(x)`, where each basis polynomial is one at its own node and zero at the others.

> [!def] Divided differences {#def:numerical-analysis-divided-differences}
> Divided differences are recursive coefficients used to build the same interpolating polynomial in Newton nested form.

> [!def] Interpolation error {#def:numerical-analysis-interpolation-error}
> For smooth `f`, the error has the form `f^(n+1)(xi)/(n+1)!` times the node product `prod (x-x_j)`.

> [!def] Barycentric evaluation {#def:numerical-analysis-barycentric-evaluation}
> Barycentric evaluation computes the Lagrange interpolant from node weights without first converting to ill-conditioned monomial coefficients.

> [!def] Noisy-data boundary {#def:numerical-analysis-noisy-data-boundary}
> The noisy-data boundary is the point where exact interpolation stops being the right contract because it reproduces measurement error rather than the underlying relation.

The Lagrange form makes the interpolation property visible. The Newton form makes updating by adding nodes visible.
The remainder term separates function smoothness from node placement.
Runge behavior warns that high-degree interpolation at equally spaced nodes can oscillate near endpoints.
Chebyshev-style nodes reduce the maximum size of the node product and motivate better high-degree interpolation.

### Working Method

1. State the exact mathematical target and the available numerical data.
2. Choose a method whose hypotheses match the target.
3. State the relevant scale: norm, tolerance, step size, mesh, or residual.
4. Carry out the computation while tracking conditioning and stability limits.
5. Verify the result with a residual, perturbation, refinement, or invariant check.

> [!example] A quadratic interpolant {#ex:numerical-analysis-three-point-lagrange}
> **Problem.** A quadratic interpolant.
> **Setup.** Interpolate `(0,1)`, `(1,3)`, `(2,2)`.
> **Steps.**
> 1. Use `L_0=(x-1)(x-2)/2`, `L_1=-x(x-2)`, and `L_2=x(x-1)/2`.
> 2. Form `p=1L_0+3L_1+2L_2`.
> 3. Simplify to `1+(7/2)x-(3/2)x^2`.
> **Answer.** The polynomial is `1+(7/2)x-(3/2)x^2`.
> **Check.** Substitution at the three nodes verifies it.

> [!example] Newton form {#ex:numerical-analysis-divided-difference}
> **Problem.** Newton form.
> **Setup.** Use the same three data values.
> **Steps.**
> 1. First divided differences are `2` and `-1`.
> 2. The second divided difference is `-3/2`.
> 3. The Newton form is `1+2x-(3/2)x(x-1)`.
> **Answer.** The Newton and Lagrange forms agree.
> **Check.** Expansion gives the same polynomial.

> [!thm] Interpolation Test {#thm:numerical-analysis-interpolation-test}
> A solution using interpolation is complete when it states the target, names the method, checks the hypotheses, reports the error scale, and verifies the computed result against the original numerical question.
> [!proof]
> The target fixes what the computation is supposed to approximate. The method and hypotheses say when the approximation is legitimate. The error scale prevents unqualified digit claims. The final check connects the computed object back to the original problem rather than to a copied pattern.

## Teaching Expansion

The interpolating polynomial is unique, but the computational form is a choice. Monomial coefficients are often ill-conditioned. Newton form supports incremental divided-difference tables. Barycentric Lagrange form is the preferred evaluation form for a fixed node set because it evaluates the same polynomial while avoiding unnecessary coefficient conversion.

Divided-difference algorithm:

```text
for j = 0..n: c[j] = y[j]
for level = 1..n:
  for j = n down to level:
    c[j] = (c[j] - c[j-1]) / (x[j] - x[j-level])
evaluate by nested multiplication from c[n] down to c[0]
```

The error formula separates smoothness from node geometry: `f(x)-p_n(x)=f^(n+1)(xi)/(n+1)! * product(x-x_i)`. If `|f'''| <= 6` and nodes are `0,1,2`, then at `x=1.5` the quadratic interpolation error is bounded by `6/6 * |1.5 * 0.5 * (-0.5)| = 0.375`. This is a real calculation, not just a theorem label.

Node choice matters. Equally spaced high-degree interpolation can oscillate near endpoints. Chebyshev-like nodes cluster near endpoints and reduce worst-case amplification. The Lebesgue constant gives a data-error amplification warning. If the data are noisy, exact interpolation is usually the wrong contract; use least squares, a smoothing spline, or local low-degree fitting.

Hermite interpolation adds derivative data. Cubic splines replace one global high-degree polynomial with piecewise cubics joined by continuity conditions. Splines are often the better numerical tool for many smooth tabulated data points because a local data change has mostly local effect.

Node-product comparison for estimating `f(0.5)` with four nodes:

| nodes | node product at `x=0.5` | teaching consequence |
|---|---:|---|
| equally spaced `{-1,-1/3,1/3,1}` | `0.1736` | larger possible smooth-function error |
| clustered `{-0.924,-0.383,0.383,0.924}` | `0.0784` | smaller worst-case node-product scale |

The derivative bound still matters, but node placement is visible in the arithmetic. This is the practical reason Chebyshev-style clustering is discussed before high-degree interpolation is trusted.

Noisy-data diagnostic:

| task | data noise | exact interpolation effect | better response |
|---|---:|---|---|
| sensor table with `1e-3` noise | nonzero | interpolant hits every noisy point | fit lower-degree model or smoothing spline |
| exact function samples | negligible | interpolation can be meaningful | use barycentric or Newton form |

Exact node matching is not automatically accuracy. For noisy data, residual-free interpolation can be a warning sign.

2026-05-29 node and error comparison:

| node policy | error factor inspected | numeric value at `x=0.5` | audit reading |
|---|---|---:|---|
| four equally spaced nodes on `[-1,1]` | `prod \|x-x_j\|` | `0.1736` | larger smooth-function error multiplier |
| four clustered nodes on `[-1,1]` | `prod \|x-x_j\|` | `0.0784` | smaller node-product multiplier |
| exact noisy samples | residual at nodes | `0` by construction | not an accuracy certificate |
| barycentric evaluation | avoids monomial conversion | same polynomial | safer evaluation contract |

The table is the audit certificate: interpolation evidence must include node geometry, smoothness/error bound, evaluation form, and data-noise status.

## Common Failure Mode

The common failure is to build a high-degree polynomial because it passes through all points. The repair is to inspect node geometry, data noise, and evaluation form before deciding between interpolation, splines, or least squares.

## Practice Directions

- Work one routine computation with all hypotheses named.
- Work one near-miss where a method assumption fails.
- Include one residual, refinement, perturbation, conditioning, or stability check.
- Explain what the computed answer does and does not prove.

## Replies

To the first objection: a recipe becomes numerical analysis only when the object and hypotheses are visible.

To the second objection: residuals and plots are useful evidence only after scale and conditioning have been stated.

To the third objection: standard algorithms still require an error model and a verification check for the problem at hand.

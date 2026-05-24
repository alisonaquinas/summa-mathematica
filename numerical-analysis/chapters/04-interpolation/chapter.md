---
title: Interpolation
status: tested
sources:
  - numerical-analysis-repo-derived section 4
kg_deps:
  def:numerical-analysis-divided-differences:
    - def:numerical-analysis-interpolation
  def:numerical-analysis-interpolation-error:
    - def:numerical-analysis-interpolation
  thm:numerical-analysis-interpolation-test:
    - def:numerical-analysis-interpolation
    - def:numerical-analysis-divided-differences
    - def:numerical-analysis-interpolation-error
exports:
  - def:numerical-analysis-interpolation
  - def:numerical-analysis-divided-differences
  - def:numerical-analysis-interpolation-error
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

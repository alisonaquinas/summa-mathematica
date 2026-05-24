---
title: Root Finding
status: tested
sources:
  - numerical-analysis-repo-derived section 3
kg_deps:
  def:numerical-analysis-newton-method:
    - def:numerical-analysis-root-finding
  def:numerical-analysis-convergence-order:
    - def:numerical-analysis-root-finding
  thm:numerical-analysis-root-finding-test:
    - def:numerical-analysis-root-finding
    - def:numerical-analysis-newton-method
    - def:numerical-analysis-convergence-order
exports:
  - def:numerical-analysis-root-finding
  - def:numerical-analysis-newton-method
  - def:numerical-analysis-convergence-order
  - thm:numerical-analysis-root-finding-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should one choose and verify an iteration for solving `f(x)=0`?

## Objections

One objection says that the method is only a computational recipe, so definitions and hypotheses can wait until after the answer is computed.

Another objection says that a small printed residual or a plausible graph is enough evidence of correctness.

A third objection says that error analysis is optional once a standard algorithm has been selected.

## On The Contrary

Root-finding methods trade bracketing guarantees, local speed, derivative information, and failure risk.

## Main Answer

> [!def] Bracketing method {#def:numerical-analysis-root-finding}
> A bracketing method maintains an interval on which a continuous function changes sign, preserving at least one root inside.

> [!def] Newton method {#def:numerical-analysis-newton-method}
> Newton's method applies `x_{n+1}=x_n-f(x_n)/f'(x_n)` when the derivative is available and not too small.

> [!def] Order of convergence {#def:numerical-analysis-convergence-order}
> An iteration has order `p` near a root when the next error is approximately a constant times the current error raised to `p`.

Bisection is linearly convergent but reliable under the sign-change hypothesis; after `n` steps the interval length is `(b-a)/2^n`.
Fixed-point iteration `x_{n+1}=g(x_n)` is locally reliable when `g` maps a neighborhood into itself and has derivative magnitude less than one there.
Newton is locally quadratic for a simple root from a good seed. The secant method avoids derivatives and is usually superlinear but less predictable.
Stopping rules should combine residual, step size, iteration limit, and method-specific guarantees.

### Working Method

1. State the exact mathematical target and the available numerical data.
2. Choose a method whose hypotheses match the target.
3. State the relevant scale: norm, tolerance, step size, mesh, or residual.
4. Carry out the computation while tracking conditioning and stability limits.
5. Verify the result with a residual, perturbation, refinement, or invariant check.

> [!example] Bisection and Newton on `x^2-2` {#ex:numerical-analysis-bisection-newton}
> **Problem.** Bisection and Newton on `x^2-2`.
> **Setup.** Use the bracket `[1,2]` and Newton seed `1.5`.
> **Steps.**
> 1. Bisection midpoint `1.5` gives positive residual, so the new bracket is `[1,1.5]`.
> 2. Newton gives `1.5-0.25/3=1.4166667`.
> 3. A second Newton step gives about `1.4142157`.
> **Answer.** Bisection certifies containment; Newton gives rapid local improvement.
> **Check.** The two methods have different verification evidence.

> [!example] A secant step {#ex:numerical-analysis-secant-update}
> **Problem.** A secant step.
> **Setup.** Use two approximations without evaluating a derivative.
> **Steps.**
> 1. Form the slope through the two recent points.
> 2. Use `x_{n+1}=x_n-f(x_n)(x_n-x_{n-1})/(f(x_n)-f(x_{n-1}))`.
> 3. Reject or safeguard the step if the denominator is too small.
> **Answer.** The secant method is an open method and must be monitored.
> **Check.** Failure conditions are named.

> [!thm] Root Finding Test {#thm:numerical-analysis-root-finding-test}
> A solution using root finding is complete when it states the target, names the method, checks the hypotheses, reports the error scale, and verifies the computed result against the original numerical question.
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

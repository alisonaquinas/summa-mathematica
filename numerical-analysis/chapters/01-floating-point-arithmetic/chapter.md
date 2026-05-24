---
title: Floating Point Arithmetic
status: tested
sources:
  - numerical-analysis-repo-derived section 1
kg_deps:
  def:numerical-analysis-unit-roundoff:
    - def:numerical-analysis-floating-point-arithmetic
  def:numerical-analysis-cancellation:
    - def:numerical-analysis-floating-point-arithmetic
  thm:numerical-analysis-floating-point-arithmetic-test:
    - def:numerical-analysis-floating-point-arithmetic
    - def:numerical-analysis-unit-roundoff
    - def:numerical-analysis-cancellation
exports:
  - def:numerical-analysis-floating-point-arithmetic
  - def:numerical-analysis-unit-roundoff
  - def:numerical-analysis-cancellation
  - thm:numerical-analysis-floating-point-arithmetic-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should finite-precision arithmetic be used without pretending that computed numbers are exact real numbers?

## Objections

One objection says that the method is only a computational recipe, so definitions and hypotheses can wait until after the answer is computed.

Another objection says that a small printed residual or a plausible graph is enough evidence of correctness.

A third objection says that error analysis is optional once a standard algorithm has been selected.

## On The Contrary

A computed number is a claim about an exact target made through a finite representation, so representation error must be named and checked.

## Main Answer

> [!def] Floating-point model {#def:numerical-analysis-floating-point-arithmetic}
> A floating-point number has a sign, significand, base, exponent, precision, exponent range, and rounding rule; only numbers fitting that format are represented exactly.

> [!def] Unit roundoff {#def:numerical-analysis-unit-roundoff}
> Unit roundoff `u` bounds the relative error in one correctly rounded operation, away from overflow and underflow: `fl(a op b)=(a op b)(1+delta)` with `|delta| <= u`.

> [!def] Cancellation {#def:numerical-analysis-cancellation}
> Cancellation occurs when nearly equal quantities are subtracted and leading significant digits disappear, making prior errors large relative to the small result.

Machine epsilon is the spacing from `1` to the next larger floating-point number in a given format; unit roundoff is the maximum relative error for rounding to nearest, usually half that spacing.
Absolute error `|x-xhat|` is measured in the original units. Relative error `|x-xhat|/|x|` compares the error with the size of the exact value and becomes dangerous when the exact value is near zero.
Overflow and underflow are representation failures. They are not algebraic facts about the original problem.
Truncation error comes from replacing an infinite or exact mathematical process by a finite approximation. Roundoff error comes from storing and operating on finite representations.

### Working Method

1. State the exact mathematical target and the available numerical data.
2. Choose a method whose hypotheses match the target.
3. State the relevant scale: norm, tolerance, step size, mesh, or residual.
4. Carry out the computation while tracking conditioning and stability limits.
5. Verify the result with a residual, perturbation, refinement, or invariant check.

> [!example] Cancellation in subtraction {#ex:numerical-analysis-cancellation-subtraction}
> **Problem.** Cancellation in subtraction.
> **Setup.** Let `x=1.234567` and `y=1.234556` be seven-digit stored decimals.
> **Steps.**
> 1. The stored difference is `0.000011`.
> 2. Only two nonzero significant digits remain.
> 3. A one-unit uncertainty in the last stored input digit is no longer small relative to the difference.
> 4. The safer habit is to rewrite formulas that subtract nearly equal numbers when an equivalent form exists.
> **Answer.** The subtraction is algebraically correct but numerically fragile.
> **Check.** The warning comes from the size of the result compared with the operands.

> [!example] Absolute and relative error {#ex:numerical-analysis-rounded-pi}
> **Problem.** Absolute and relative error.
> **Setup.** Round `3.141592` to four significant decimal digits.
> **Steps.**
> 1. The stored value is `3.142`.
> 2. The absolute error is `0.000408`.
> 3. The relative error is about `1.30e-4`.
> **Answer.** The rounded value must be interpreted on the stated precision scale.
> **Check.** Both absolute and relative error have been reported.

> [!thm] Floating Point Arithmetic Test {#thm:numerical-analysis-floating-point-arithmetic-test}
> A solution using floating point arithmetic is complete when it states the target, names the method, checks the hypotheses, reports the error scale, and verifies the computed result against the original numerical question.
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

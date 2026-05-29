---
title: Floating Point Arithmetic
status: tested
sources:
  - numerical-analysis-repo-derived ch.1
kg_deps:
  def:numerical-analysis-unit-roundoff:
    - def:numerical-analysis-floating-point-arithmetic
  def:numerical-analysis-cancellation:
    - def:numerical-analysis-floating-point-arithmetic
  def:numerical-analysis-roundoff-propagation:
    - def:numerical-analysis-unit-roundoff
  def:numerical-analysis-overflow-underflow-scaling:
    - def:numerical-analysis-floating-point-arithmetic
  thm:numerical-analysis-floating-point-arithmetic-test:
    - def:numerical-analysis-floating-point-arithmetic
    - def:numerical-analysis-unit-roundoff
    - def:numerical-analysis-cancellation
    - def:numerical-analysis-roundoff-propagation
    - def:numerical-analysis-overflow-underflow-scaling
exports:
  - def:numerical-analysis-floating-point-arithmetic
  - def:numerical-analysis-unit-roundoff
  - def:numerical-analysis-cancellation
  - def:numerical-analysis-roundoff-propagation
  - def:numerical-analysis-overflow-underflow-scaling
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

> [!def] Roundoff propagation {#def:numerical-analysis-roundoff-propagation}
> Roundoff propagation tracks how one-operation relative errors accumulate, cancel, or get amplified through a sequence of floating-point operations.

> [!def] Overflow and underflow scaling {#def:numerical-analysis-overflow-underflow-scaling}
> Overflow and underflow scaling rewrites a computation so intermediate magnitudes stay inside the floating-point exponent range while preserving the exact target.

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

## Teaching Expansion

Use a toy floating-point system before treating real hardware as black box. In base 10 with precision `p=4`, rounding to nearest sends `12.346` to `1.235 * 10^1` and `0.0012346` to `1.235 * 10^-3`. The same four stored digits have different absolute spacing at different exponents. Machine epsilon describes spacing near `1`; unit roundoff is the one-operation relative-error bound for rounding to nearest.

Rounding modes matter. Chopping biases toward zero; directed rounding can bracket results for interval checks; rounding to nearest gives the usual model `fl(a op b)=(a op b)(1+delta)`. This model assumes no overflow or underflow. If a norm forms `x_i^2` before scaling and `x_i` is near `1e200`, the algorithm can overflow even when the final norm is representable. Safer norm computation first sets `m=max |x_i|`, computes `sqrt(sum (x_i/m)^2)`, then multiplies by `m`.

Roundoff accumulates and sometimes gets amplified. In a benign chain of `n` operations, a first warning is order `n u`; after cancellation, previous absolute errors are divided by a small result. For `1-cos h`, direct subtraction loses digits when `h` is small. The identity `1-cos h=2 sin(h/2)^2` computes the same exact quantity with a safer scale.

Pseudocode for a floating-point check:

```text
state exact target and input scale
identify format, precision, and rounding model
avoid overflow/underflow by scaling if magnitudes are extreme
avoid cancellation by algebraic reformulation when available
compare output with residual, invariant, or recomputation at changed precision
```

Worked tradeoff: if a derivative formula has error model `h^2 + 1e-16/h`, minimizing gives `2h - 1e-16/h^2 = 0`, so `h^3 = 5e-17` and `h approx 3.7e-6`. Smaller `h` is worse after that point. This is why floating-point arithmetic is the foundation for later stability claims, not a detail postponed to programming.

Worked propagation trace with four-digit decimal rounding:

| operation | exact value | stored value | local effect |
|---|---:|---:|---|
| input `a` | `1.006` | `1.006` | exact in toy format |
| input `b` | `0.994` | `0.994` | exact in toy format |
| `a+b` | `2.000` | `2.000` | no visible loss |
| `(a+b)-2` | `0.000` | `0.000` | target cancels exactly |
| perturb `a` by `0.0005` | `0.0005` output shift | `0.0005` | small input error becomes whole output |

The trace shows why absolute and relative scales must both be reported. The addition is benign, but the final subtraction makes the output scale tiny.

Overflow scaling trace for a norm:

| vector | unsafe intermediate | scaled computation |
|---|---:|---:|
| `(1e200, 1e200)` | squares require `1e400` | set `m=1e200` |
| normalized entries | overflow before sum | `(1,1)` |
| norm | not representable as formed | `m*sqrt(2)=1.4142e200` |

The exact norm is representable, but the naive algorithm overflows. Scaling is part of the numerical method, not cosmetic programming.

2026-05-29 audit trace for roundoff and scaling:

| computation | fragile result | remediation evidence | acceptance certificate |
|---|---:|---|---|
| `1.006+0.994-2` in four-digit arithmetic | zero result hides prior scale | propagation table records each rounded stage | report absolute scale, not relative digits of zero |
| `1-cos h` at small `h` | leading digits cancel | use `2 sin(h/2)^2` before division by `h^2` | stable formula agrees on a coarser `h` scan |
| norm of `(1e200,1e200)` | squaring overflows | scale by `m=max \|x_i\|` before squaring | final norm `1.4142e200` is representable |
| error model `h^2+1e-16/h` | too-small `h` amplifies roundoff | stationary point gives `h approx 3.7e-6` | do not accept smaller steps without a scan |

The certificate is deliberately numerical: it names the operation, the loss mechanism, and the check that would stop a false digit claim.

## Common Failure Mode

The common failure is to quote many digits after cancellation or after an overflow-prone intermediate. The repair is to state the floating-point scale, inspect dangerous operations, and recompute with scaling or an algebraically safer formula before interpreting digits.

## Practice Directions

- Work one routine computation with all hypotheses named.
- Work one near-miss where a method assumption fails.
- Include one residual, refinement, perturbation, conditioning, or stability check.
- Explain what the computed answer does and does not prove.

## Replies

To the first objection: a recipe becomes numerical analysis only when the object and hypotheses are visible.

To the second objection: residuals and plots are useful evidence only after scale and conditioning have been stated.

To the third objection: standard algorithms still require an error model and a verification check for the problem at hand.

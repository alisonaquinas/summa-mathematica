---
title: Meromorphic Functions
status: tested
sources:
  - complex-analysis-repo-derived §11
kg_deps:
  thm:complex-analysis-meromorphic-functions-test:
    - def:complex-analysis-meromorphic-functions
    - def:complex-analysis-principal-part
    - def:complex-analysis-order-zero-pole
    - def:complex-analysis-argument-principle
    - def:complex-analysis-rouche-principle
exports:
  - def:complex-analysis-meromorphic-functions
  - def:complex-analysis-principal-part
  - def:complex-analysis-order-zero-pole
  - def:complex-analysis-argument-principle
  - def:complex-analysis-rouche-principle
  - thm:complex-analysis-meromorphic-functions-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do holomorphic functions with isolated poles support global counting principles?

## Objections

One objection says that meromorphic functions can be handled by pattern matching once formulas are visible. Another says that the domain hypotheses can be repaired after the computation is done.

## On The Contrary

The reliable route is to name the complex object, state the domain, and preserve the invariant that makes the method valid.

## Main Answer

This chapter's load-bearing content is meromorphic functions, principal parts, orders of zeros and poles, logarithmic derivatives, argument principle, and Rouche's theorem. The working rule is to encode zeros and poles locally, use `f'/f` to turn multiplicity into residues, and verify no zero or pole lies on the contour.

> [!def] Meromorphic function {#def:complex-analysis-meromorphic-functions}
> A function is meromorphic on a domain when it is holomorphic except at isolated poles.

> [!def] Principal part {#def:complex-analysis-principal-part}
> The principal part of a Laurent expansion is the finite sum of negative-power terms at a pole.

> [!def] Order of zero or pole {#def:complex-analysis-order-zero-pole}
> The order records the exponent of the first nonzero factor in a local product representation, positive for zeros and negative for poles.

> [!def] Argument principle {#def:complex-analysis-argument-principle}
> For a meromorphic function with no zeros or poles on a contour, `1/(2 pi i) int f'/f dz` equals zeros minus poles inside, counted with multiplicity.

> [!def] Rouche principle {#def:complex-analysis-rouche-principle}
> If one holomorphic term dominates another on a contour, their sum has the same number of zeros inside as the dominant term.

A meromorphic function is not an uncontrolled failure of holomorphicity. Around each pole, the negative-power part of the Laurent expansion is finite.

The logarithmic derivative converts local products into counts. If `f=(z-a)^m g` with `g(a) not=0`, then `f'/f=m/(z-a)+g'/g`, so the residue is `m`.

The argument principle is the residue theorem applied to `f'/f`. It counts zeros minus poles inside a contour, but only if none lies on the contour.

Local factorization is the organizing tool. Near a zero of order `m`, write `f(z)=(z-a)^m g(z)` with `g(a) not=0`. Near a pole of order `m`, write `f(z)=(z-a)^(-m) g(z)`. The logarithmic derivative has residue `m` at a zero and `-m` at a pole. This sign convention is the reason the argument principle counts zeros minus poles.

A compact Riemann-surface viewpoint explains why meromorphic functions behave like maps to the Riemann sphere: a pole is not a wild point but a point sent to infinity. This global view is different from Chapter 7. Chapter 7 asks for local residue coefficients and integrals. This chapter asks how zeros, poles, orders, and maps are counted across a domain or surface.

Rouche's theorem is the practical zero-counting tool. If `|g|<|f|` on a contour, then `f` and `f+g` have the same number of zeros inside. The contour condition is strict and must hold on the boundary, not merely inside.

### Worked Example

> [!example] Meromorphic Functions worked check {#ex:meromorphic-functions-worked-check}
> **Problem.** Use the argument principle idea for `f(z)=z^3-2` on a large circle.
> **Setup.** The polynomial has degree three and no poles.
> **Steps.**
> 1. Choose a circle containing all zeros.
> 2. Use `f'/f`.
> 3. Count zeros minus poles.
> **Answer.** The normalized integral is `3`.
> **Check.** This agrees with the cubic degree.

> [!example] Rouche zero count {#ex:meromorphic-functions-rouche}
> **Problem.** Count the zeros of `p(z)=z^5+3z+1` in `|z|<2`.
> **Setup.** On `|z|=2`, compare `z^5` with `3z+1`.
> **Steps.**
> 1. On the boundary, `|z^5|=32`.
> 2. Also `|3z+1|<=7`.
> 3. Since `7<32`, `z^5` dominates `3z+1`.
> 4. Rouche gives the same number of zeros as `z^5` inside.
> **Answer.** The polynomial has `5` zeros in `|z|<2`, counted with multiplicity.
> **Check.** The inequality was verified on the contour, which is the required place.

### Chapter Test

> [!thm] Meromorphic Functions Test {#thm:complex-analysis-meromorphic-functions-test}
> A solution using meromorphic functions is complete when it identifies the object, states the domain and hypotheses, uses the chapter method, and checks the result against the original condition.
> > [!proof]
> > The object and domain determine which definitions apply. The hypotheses license the method: encode zeros and poles locally, use `f'/f` to turn multiplicity into residues, and verify no zero or pole lies on the contour. The final check prevents a calculation that solves a nearby problem but not the stated one.

## Common Failure Mode

Applying the argument principle when a zero or pole lies on the contour leaves the integral undefined.

## Practice Directions

- classification: Why is `1/(z^2+1)` meromorphic on `C`?
- principal-part: Give the principal part of `3/(z-1)^2+5+z`.
- order: What is the zero order of `(z-2)^4 e^z` at `2`?
- argument: What residue does `f'/f` have at a simple zero?
- argument: Compute zeros minus poles for `(z-1)^3/(z+2)^2` inside `|z|=3`.
- rouche: Count zeros of `z^4+z+1` in `|z|<2`.

## Replies

To the first objection: formulas become useful only after the object and invariant are explicit. To the second: domain hypotheses are part of the mathematical claim, not a proofreading step.

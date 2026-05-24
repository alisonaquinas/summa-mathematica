---
title: Cauchy Theorem
status: tested
sources:
  - complex-analysis-repo-derived §6
kg_deps:
  thm:complex-analysis-cauchy-theorem-test:
    - def:complex-analysis-cauchy-theorem
    - def:complex-analysis-simply-connected-domain
    - def:complex-analysis-cauchy-integral-formula
    - def:complex-analysis-contour-deformation
    - def:complex-analysis-primitive-domain
exports:
  - def:complex-analysis-cauchy-theorem
  - def:complex-analysis-simply-connected-domain
  - def:complex-analysis-cauchy-integral-formula
  - def:complex-analysis-contour-deformation
  - def:complex-analysis-primitive-domain
  - thm:complex-analysis-cauchy-theorem-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

When does holomorphicity force closed contour integrals to vanish and values to be controlled by boundary data?

## Objections

One objection says that cauchy theorem can be handled by pattern matching once formulas are visible. Another says that the domain hypotheses can be repaired after the computation is done.

## On The Contrary

The reliable route is to name the complex object, state the domain, and preserve the invariant that makes the method valid.

## Main Answer

This chapter's load-bearing content is Cauchy's theorem, simply connected domains, primitives, contour deformation, and the Cauchy integral formula. The working rule is to verify holomorphicity on the relevant domain and inside the contour before declaring a closed integral zero or applying Cauchy's formula.

> [!def] Cauchy theorem {#def:complex-analysis-cauchy-theorem}
> In a standard simply connected setting, the integral of a holomorphic function over a closed contour is zero.

> [!def] Simply connected domain {#def:complex-analysis-simply-connected-domain}
> A simply connected domain has no holes that obstruct shrinking closed curves to a point within the domain.

> [!def] Cauchy integral formula {#def:complex-analysis-cauchy-integral-formula}
> If `f` is holomorphic on and inside a positively oriented simple closed contour `C`, then `f(a)=1/(2 pi i) int_C f(z)/(z-a) dz` for `a` inside `C`.

> [!def] Contour deformation {#def:complex-analysis-contour-deformation}
> A contour may be deformed through a region of holomorphicity without changing the integral.

> [!def] Primitive on a domain {#def:complex-analysis-primitive-domain}
> A holomorphic function with a primitive on a domain has path-independent integrals there and zero integrals on closed contours.

The hypothesis is the theorem. `1/z` around the unit circle is not a counterexample to Cauchy's theorem because the origin is a singularity inside the contour.

The Cauchy integral formula says that boundary values control interior values. It is the first major reason holomorphic functions are rigid.

Contour deformation works only through regions where the integrand remains holomorphic. A hole or singularity blocks the motion.

The theorem ladder is:

1. Primitive theorem: if `F'=f` on a domain, then contour integrals of `f` depend only on endpoints.
2. Cauchy-Goursat: if `f` is holomorphic on and inside a triangle, its integral around the triangle is zero; no continuous derivative hypothesis is needed.
3. Simply connected consequence: on a simply connected domain, holomorphic functions have primitives and closed integrals vanish.
4. Cauchy integral formula: boundary values of `f` determine `f(a)` inside the contour.
5. Derivative formula: `f^(n)(a)=n!/(2 pi i) int_C f(z)/(z-a)^(n+1) dz`.
6. Estimates and Liouville: the formula bounds derivatives; a bounded entire function is constant.
7. Morera: if a continuous function has zero integral around every triangle, then it is holomorphic.

These are not interchangeable. Cauchy's theorem proves an integral is zero. Cauchy's formula evaluates an integral with a kernel singularity at `a`. Morera runs in the reverse direction, turning integral information into holomorphicity.

### Worked Example

> [!example] Cauchy Theorem worked check {#ex:cauchy-theorem-worked-check}
> **Problem.** Evaluate `int_{|z|=2} e^z/(z-1) dz` counterclockwise.
> **Setup.** `e^z` is holomorphic and `1` lies inside the circle.
> **Steps.**
> 1. Recognize Cauchy's formula with `a=1`.
> 2. Compute `f(1)=e`.
> 3. Multiply by `2 pi i`.
> **Answer.** The integral is `2 pi i e`.
> **Check.** The only denominator zero inside the contour is the Cauchy point.

> [!example] Derivative formula example {#ex:cauchy-theorem-derivative-formula}
> **Problem.** Evaluate `int_{|z|=2} sin z/z^3 dz`.
> **Setup.** Match `f(z)/(z-a)^(n+1)` with `f(z)=sin z`, `a=0`, and `n=2`.
> **Steps.**
> 1. Check that `sin z` is entire and `0` lies inside the contour.
> 2. Use `int_C f(z)/(z-a)^3 dz=2 pi i f''(a)/2!`.
> 3. Compute `f''(z)=-sin z`.
> 4. Evaluate `f''(0)=0`.
> **Answer.** The integral is `0`.
> **Check.** This is zero by the derivative formula, not because the integrand is holomorphic at `0`.

### Chapter Test

> [!thm] Cauchy Theorem Test {#thm:complex-analysis-cauchy-theorem-test}
> A solution using cauchy theorem is complete when it identifies the object, states the domain and hypotheses, uses the chapter method, and checks the result against the original condition.
> > [!proof]
> > The object and domain determine which definitions apply. The hypotheses license the method: verify holomorphicity on the relevant domain and inside the contour before declaring a closed integral zero or applying Cauchy's formula. The final check prevents a calculation that solves a nearby problem but not the stated one.

## Common Failure Mode

Calling a closed integral zero while ignoring a singularity inside the contour misuses Cauchy's theorem.

## Practice Directions

- theorem: Why is `int_C z^2 dz=0` for closed `C`?
- formula: Compute `int_{|z|=3} cos z/(z-i) dz`.
- domain: Why does `int_{|z|=1} 1/z dz` not contradict Cauchy's theorem?
- deformation: When may a circle of radius `2` be replaced by one of radius `1`?
- derivative: Evaluate `int_{|z|=3} e^z/(z-i)^2 dz`.
- Morera: What continuity and triangle-integral hypotheses imply holomorphicity?

## Replies

To the first objection: formulas become useful only after the object and invariant are explicit. To the second: domain hypotheses are part of the mathematical claim, not a proofreading step.

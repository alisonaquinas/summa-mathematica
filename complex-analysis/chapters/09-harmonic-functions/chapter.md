---
title: Harmonic Functions
status: tested
sources:
  - complex-analysis-repo-derived §9
kg_deps:
  thm:complex-analysis-harmonic-functions-test:
    - def:complex-analysis-harmonic-functions
    - def:complex-analysis-harmonic-conjugate
    - def:complex-analysis-laplace-equation
    - def:complex-analysis-mean-value-property
    - def:complex-analysis-poisson-view
exports:
  - def:complex-analysis-harmonic-functions
  - def:complex-analysis-harmonic-conjugate
  - def:complex-analysis-laplace-equation
  - def:complex-analysis-mean-value-property
  - def:complex-analysis-poisson-view
  - thm:complex-analysis-harmonic-functions-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How are harmonic functions linked to holomorphic functions and boundary values?

## Objections

One objection says that harmonic functions can be handled by pattern matching once formulas are visible. Another says that the domain hypotheses can be repaired after the computation is done.

## On The Contrary

The reliable route is to name the complex object, state the domain, and preserve the invariant that makes the method valid.

## Main Answer

This chapter's load-bearing content is Laplace equation, harmonic conjugates, real and imaginary parts of holomorphic functions, mean value behavior, and boundary control. The working rule is to use CR equations to build local conjugates, check topology for global conjugates, and use boundary principles for interior control.

> [!def] Harmonic function {#def:complex-analysis-harmonic-functions}
> A twice continuously differentiable real-valued function `u(x,y)` is harmonic when `u_xx+u_yy=0`.

> [!def] Harmonic conjugate {#def:complex-analysis-harmonic-conjugate}
> A harmonic conjugate of `u` is a function `v` such that `u+iv` is holomorphic.

> [!def] Laplace equation {#def:complex-analysis-laplace-equation}
> The equation `Delta u=0` is the condition `u_xx+u_yy=0` in the plane.

> [!def] Mean value property {#def:complex-analysis-mean-value-property}
> A harmonic function equals the average of its values on sufficiently small circles centered at the point.

> [!def] Poisson boundary view {#def:complex-analysis-poisson-view}
> In a disk, boundary data can determine a harmonic function inside through a Poisson-type averaging kernel.

If `f=u+iv` is holomorphic and derivatives are continuous, CR equations imply `u_xx+u_yy=0` and `v_xx+v_yy=0`.

To find a conjugate locally, use `v_y=u_x` and `v_x=-u_y`. Integrate one equation, then use the other to determine the leftover one-variable term.

Boundary values matter because harmonic functions satisfy averaging and maximum-principle behavior. A nonconstant harmonic function cannot have a strict interior maximum.

In the unit disk, the Poisson kernel gives the canonical boundary-to-interior formula:
`u(r e^{i theta})=(1/(2 pi)) int_0^{2 pi} P_r(theta-t) phi(t) dt`, where `P_r(alpha)=(1-r^2)/(1-2r cos alpha+r^2)`. For a single Fourier mode this is simple: boundary data `cos(n theta)` extends to `r^n cos(n theta)`.

The maximum principle follows from the mean value property. If a harmonic function had a strict interior maximum, its average on small surrounding circles would be smaller than the center value, contradicting the mean value property. The same principle gives uniqueness for the disk Dirichlet problem: two harmonic functions with the same boundary values differ by a harmonic function with zero boundary values, hence their difference is zero.

Schwarz reflection is a boundary symmetry principle. If a holomorphic function maps a boundary line segment into the real axis and is holomorphic on one side with adequate boundary regularity, reflection across that line can extend it. Harnack's inequality is the positive-harmonic companion: positive harmonic functions on a disk cannot oscillate arbitrarily between nearby interior points.

### Worked Example

> [!example] Harmonic Functions worked check {#ex:harmonic-functions-worked-check}
> **Problem.** Find a harmonic conjugate for `u=x^2-y^2`.
> **Setup.** Use `v_y=u_x=2x` and `v_x=-u_y=2y`.
> **Steps.**
> 1. Integrate `v_y=2x` in `y`.
> 2. Get `v=2xy+phi(x)`.
> 3. Use `v_x=2y` to show `phi` is constant.
> **Answer.** A conjugate is `v=2xy`.
> **Check.** `u+iv=z^2`, so the check is holomorphic.

> [!example] Poisson mode extension {#ex:harmonic-functions-poisson-mode}
> **Problem.** Find the harmonic function in the unit disk with boundary values `cos(3 theta)`.
> **Setup.** `Re(z^3)=r^3 cos(3 theta)` is harmonic because `z^3` is holomorphic.
> **Steps.**
> 1. Match the boundary mode `cos(3 theta)` with `Re(e^{3i theta})`.
> 2. Replace `e^{3i theta}` by `r^3 e^{3i theta}` inside the disk.
> 3. Take the real part.
> 4. Check the boundary at `r=1`.
> **Answer.** The solution is `u(r e^{i theta})=r^3 cos(3 theta)`.
> **Check.** This agrees with the Poisson integral for one Fourier mode.

### Chapter Test

> [!thm] Harmonic Functions Test {#thm:complex-analysis-harmonic-functions-test}
> A solution using harmonic functions is complete when it identifies the object, states the domain and hypotheses, uses the chapter method, and checks the result against the original condition.
> > [!proof]
> > The object and domain determine which definitions apply. The hypotheses license the method: use CR equations to build local conjugates, check topology for global conjugates, and use boundary principles for interior control. The final check prevents a calculation that solves a nearby problem but not the stated one.

## Common Failure Mode

Assuming a local conjugate is globally single-valued without checking the domain is unsafe.

## Practice Directions

- laplacian: Check whether `x^2-y^2` is harmonic.
- conjugate: Find a conjugate for `u=x`.
- concept: Why is the real part of a holomorphic function harmonic?
- boundary: What does the maximum principle suggest about interior peaks?
- poisson: Extend boundary data `sin(2 theta)` harmonically into the unit disk.
- uniqueness: Why do two disk harmonic functions with the same continuous boundary values agree?

## Replies

To the first objection: formulas become useful only after the object and invariant are explicit. To the second: domain hypotheses are part of the mathematical claim, not a proofreading step.

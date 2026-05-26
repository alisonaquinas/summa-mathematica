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

### Boundary-Value Workflow

For a disk Dirichlet problem, use this sequence.

1. Expand the boundary data into Fourier modes.
2. Extend `cos(n theta)` to `r^n cos(n theta)` and `sin(n theta)` to `r^n sin(n theta)`.
3. Extend the constant mode unchanged.
4. Add the extended modes and verify the boundary values as `r` approaches `1`.

The Poisson kernel packages this Fourier-mode rule into one averaging formula. It is not just a formula to memorize: positivity of the kernel explains why boundary maxima control interior values, and the kernel integrates to `1`, so constants stay constant.

Harmonic conjugates require topology. On a simply connected domain, a harmonic function has a harmonic conjugate when the CR one-form is closed. On a punctured domain, local conjugates can fail to glue. The function `u=log|z|` is harmonic on `C` minus `{0}` and locally has conjugate `arg z`, but no single-valued global argument exists on the punctured plane.

Physical applications use the same mathematics. In potential flow, a harmonic potential and its harmonic conjugate form a complex potential; level curves of one family meet level curves of the other orthogonally. In electrostatics, prescribed boundary voltage is a Dirichlet problem. Conformal maps are useful because they move hard domains to standard ones while preserving harmonicity up to composition.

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

> [!example] Mixed Fourier boundary data {#ex:harmonic-functions-mixed-poisson}
> **Problem.** Solve the disk Dirichlet problem with boundary data `2+3 cos(theta)-sin(2 theta)`.
> **Setup.** Extend each Fourier mode separately.
> **Steps.**
> 1. The constant `2` stays `2`.
> 2. The mode `3 cos(theta)` extends to `3r cos(theta)`.
> 3. The mode `-sin(2 theta)` extends to `-r^2 sin(2 theta)`.
> 4. Add the modes and check the limit as `r -> 1`.
> **Answer.** `u(r e^{i theta})=2+3r cos(theta)-r^2 sin(2 theta)`.
> **Check.** This function is a real linear combination of real and imaginary parts of holomorphic powers, hence harmonic.

> [!example] Global conjugate obstruction {#ex:harmonic-functions-log-obstruction}
> **Problem.** Explain why `u=log|z|` has local but not global conjugates on `C` minus `{0}`.
> **Setup.** In polar form, a local conjugate is the argument `theta`.
> **Steps.**
> 1. On any slit domain avoiding one ray, choose a continuous argument.
> 2. Then `log|z|+i arg z` is a local logarithm and is holomorphic.
> 3. Going once around the origin changes `arg z` by `2 pi`.
> 4. A single-valued conjugate cannot change value after returning to the same point.
> **Answer.** The conjugate exists locally but not globally on the punctured plane.
> **Check.** Removing a ray makes the domain simply connected and restores a branch.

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
- mixed: Extend boundary data `1-2cos(theta)+4sin(3theta)` into the disk.
- obstruction: Why does `log|z|` warn against assuming global harmonic conjugates?

## Replies

To the first objection: formulas become useful only after the object and invariant are explicit. To the second: domain hypotheses are part of the mathematical claim, not a proofreading step.

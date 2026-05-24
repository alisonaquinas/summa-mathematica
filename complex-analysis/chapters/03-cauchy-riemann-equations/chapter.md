---
title: Cauchy Riemann Equations
status: tested
sources:
  - complex-analysis-repo-derived §3
kg_deps:
  thm:complex-analysis-cauchy-riemann-equations-test:
    - def:complex-analysis-cauchy-riemann-equations
    - def:complex-analysis-real-coordinate-form
    - def:complex-analysis-cr-sufficiency
    - def:complex-analysis-complex-linear-jacobian
    - def:complex-analysis-cr-derivative
exports:
  - def:complex-analysis-cauchy-riemann-equations
  - def:complex-analysis-real-coordinate-form
  - def:complex-analysis-cr-sufficiency
  - def:complex-analysis-complex-linear-jacobian
  - def:complex-analysis-cr-derivative
  - thm:complex-analysis-cauchy-riemann-equations-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do the Cauchy-Riemann equations recognize complex differentiability in real coordinates?

## Objections

One objection says that cauchy riemann equations can be handled by pattern matching once formulas are visible. Another says that the domain hypotheses can be repaired after the computation is done.

## On The Contrary

The reliable route is to name the complex object, state the domain, and preserve the invariant that makes the method valid.

## Main Answer

This chapter's load-bearing content is real and imaginary parts, CR equations, smoothness hypotheses, complex-linear Jacobians, and derivative recovery. The working rule is to write `f=u+iv`, compute all first partials, verify both equations, and state the regularity and open-set hypotheses.

> [!def] Cauchy-Riemann equations {#def:complex-analysis-cauchy-riemann-equations}
> For `f=u+iv`, the equations are `u_x=v_y` and `u_y=-v_x`.

> [!def] Real coordinate form {#def:complex-analysis-real-coordinate-form}
> Writing `z=x+iy` turns a complex function into `(x,y)->(u(x,y),v(x,y))`.

> [!def] CR sufficiency with continuity {#def:complex-analysis-cr-sufficiency}
> If the first partial derivatives are continuous on an open set and satisfy CR there, then the function is holomorphic on that set.

> [!def] Complex-linear Jacobian {#def:complex-analysis-complex-linear-jacobian}
> A real `2 by 2` Jacobian is complex-linear precisely when it has the form `[[a,-b],[b,a]]`.

> [!def] CR derivative formula {#def:complex-analysis-cr-derivative}
> When the hypotheses hold, `f'(z)=u_x+i v_x=v_y-i u_y`.

For `f(z)=z^2=(x^2-y^2)+i(2xy)`, the partials satisfy `u_x=v_y=2x` and `u_y=-v_x=-2y`. The derivative recovered from the equations is `2x+i2y=2z`.

The equations describe the matrix shape of multiplication by a complex number. Multiplication by `a+bi` has real matrix `[[a,-b],[b,a]]`, so CR is the coordinate test for complex-linearity.

Pointwise equations alone do not prove holomorphicity on a neighborhood. In this book, use the continuous-partials-on-an-open-set version unless a sharper theorem has been stated.

### Worked Example

> [!example] Cauchy Riemann Equations worked check {#ex:cauchy-riemann-equations-worked-check}
> **Problem.** Test `f(z)=x^2-y^2+i2xy` for holomorphicity.
> > **Setup.** The first partial derivatives are continuous everywhere.
> > **Steps.**
> > 1. Compute `u_x`, `u_y`, `v_x`, and `v_y`.
> > 2. Check both CR equations.
> > 3. Recover the derivative from `u_x+i v_x`.
> > **Answer.** The function is entire and `f'(z)=2z`.
> > **Check.** This agrees with direct differentiation of `z^2`.

### Chapter Test

> [!thm] Cauchy Riemann Equations Test {#thm:complex-analysis-cauchy-riemann-equations-test}
> A solution using cauchy riemann equations is complete when it identifies the object, states the domain and hypotheses, uses the chapter method, and checks the result against the original condition.
> > [!proof]
> > The object and domain determine which definitions apply. The hypotheses license the method: write `f=u+iv`, compute all first partials, verify both equations, and state the regularity and open-set hypotheses. The final check prevents a calculation that solves a nearby problem but not the stated one.

## Common Failure Mode

Verifying one CR equation or omitting the open-set regularity hypothesis leaves the conclusion unsupported.

## Practice Directions

- calculation: Apply CR to `bar z`.
- calculation: Use CR for `z^3` in real coordinates.
- hypothesis: State the missing hypothesis in a CR sufficiency claim.
- geometry: Which real matrices can be complex derivatives?

## Replies

To the first objection: formulas become useful only after the object and invariant are explicit. To the second: domain hypotheses are part of the mathematical claim, not a proofreading step.

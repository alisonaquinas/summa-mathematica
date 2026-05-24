---
title: Differential Equations Synthesis
status: tested
sources:
  - trench-elementary-differential-equations sections 1.1-10.7
  - raisinghania-advanced-differential-equations Part III
  - differential-equations-repo-derived section 1
kg_deps:
  def:differential-equations-differential-equations-synthesis: []
  thm:differential-equations-differential-equations-synthesis-test:
    - def:differential-equations-differential-equations-synthesis
exports:
  - def:differential-equations-differential-equations-synthesis
  - thm:differential-equations-differential-equations-synthesis-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use differential equations synthesis without reducing it to a memorized formula?

## Objections

One objection says worked examples are enough. Another says the chapter title already tells the method. A third says checking is optional after algebra is finished.

## On The Contrary

A differential-equations answer is correct only when the equation form, data, hypotheses, and verification all agree.

## Main Answer

> [!def] Differential Equations Synthesis {#def:differential-equations-differential-equations-synthesis}
> Synthesis means classifying the equation, matching the data type, choosing a justified method, solving or approximating, and checking the result.

> [!thm] Differential Equations Synthesis Working Test {#thm:differential-equations-differential-equations-synthesis-test}
> A valid method choice accounts for equation form, coefficient structure, data type, domain restrictions, and requested output.
> [!proof]
> Separation can lose equilibria, linear methods require linearity, Laplace methods encode initial data, and BVP methods impose endpoint compatibility. Ignoring any condition solves a different problem.

The load-bearing ideas are: method routing, symbolic solving, qualitative reasoning, numerical stepping, Laplace, systems, series, BVP checks.

### Decision map

`y'=f(t)g(y)`: separable; record equilibria first. `y'+p(t)y=g(t)`: linear; standard form first. `Mdx+Ndy=0` with `M_y=N_x`: exact. No closed form needed: direction field, phase line, or numerical method. Constant-coefficient second order: characteristic equation. Switching or impulse IVP: Laplace transform. Vector state: system eigenvalues and fundamental matrices. Endpoint data: BVP eigenfunction expansion. Local analytic solution: series or Frobenius.

### Mixed checks

`y'=ty(1-y)` is separable, but `y=0` and `y=1` must be recorded before division; the sign chart shows `y=1` stable. For `y'=t^2-y`, `y(0)=1`, one Euler step with `h=0.2` gives 0.8, and the exact route is linear integrating factor. For `y''+4y=cos2t`, resonance requires a multiplied trial. For `y''+y=u_3(t)`, zero initial data, Laplace gives `Y=e^(-3s)/(s(s^2+1))`, so `y=u_3(t)[1-cos(t-3)]`. For `X''+lambda X=0`, `X(0)=X(pi)=0`, the data are boundary data and eigenvalues are `n^2`.

## Working Method

1. Classify the equation and the data.
2. State why the method applies.
3. Solve while preserving constants, domains, and exceptional cases.
4. Verify by substitution and by the initial, boundary, qualitative, numerical, or modeling check.
5. Interpret the answer in the original variables.

## Common Failure Mode

The common failure is choosing a method from a surface pattern before checking hypotheses. The repair is to write one sentence before solving: `This method applies because ...`, and one sentence after solving: `This answer checks because ...`.

## Replies

To the first objection: examples teach only when the definition names what is being used. To the second: method names do not replace hypotheses. To the third: ODE work often creates lost equilibria, extraneous branches, wrong intervals, or data mismatches, so verification is part of the method.

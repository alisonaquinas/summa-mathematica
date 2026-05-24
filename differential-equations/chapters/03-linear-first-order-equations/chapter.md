---
title: Linear First Order Equations
status: tested
sources:
  - trench-elementary-differential-equations section 2.1
  - trench-elementary-differential-equations section 2.5
  - trench-elementary-differential-equations section 2.6
  - differential-equations-repo-derived section 1
kg_deps:
  def:differential-equations-linear-first-order-equations: []
  thm:differential-equations-linear-first-order-equations-test:
    - def:differential-equations-linear-first-order-equations
exports:
  - def:differential-equations-linear-first-order-equations
  - thm:differential-equations-linear-first-order-equations-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use linear first order equations without reducing it to a memorized formula?

## Objections

One objection says worked examples are enough. Another says the chapter title already tells the method. A third says checking is optional after algebra is finished.

## On The Contrary

A differential-equations answer is correct only when the equation form, data, hypotheses, and verification all agree.

## Main Answer

> [!def] Linear First Order Equations {#def:differential-equations-linear-first-order-equations}
> A first-order linear equation has standard form `y'+p(t)y=g(t)` after the coefficient of `y'` is made 1.

> [!thm] Linear First Order Equations Working Test {#thm:differential-equations-linear-first-order-equations-test}
> Multiplication by `mu(t)=exp(int p(t)dt)` turns `y'+p(t)y=g(t)` into `(mu y)'=mu g`.
> [!proof]
> Choose `mu` with `mu'=p mu`. Then `(mu y)'=mu y'+mu'y=mu(y'+py)=mu g`.

The load-bearing ideas are: standard form, integrating factors, IVPs, exact equations, Bernoulli reduction, method selection.

### Derivation and IVP

The integrating factor is not guessed from the right side. It is chosen so product rule matches the left side. For `y'+2y=e^t`, `y(0)=1`, `mu=e^(2t)`, so `(e^(2t)y)'=e^(3t)`. Integrating gives `y=e^t/3+Ce^(-2t)`, and `C=2/3`.

### Method routing

Separable: `y'=f(t)g(y)`. Linear: `y'+p(t)y=g(t)`. Exact: `Mdx+Ndy=0` with `M_y=N_x`. Bernoulli: `y'+p(t)y=q(t)y^n`, reduced by `v=y^(1-n)` when `y!=0`.

### Bernoulli example

For `y'+y=ty^2`, divide by `y^2` and set `v=1/y`. Since `v'=-y'/y^2`, the equation becomes `v'-v=-t`, a linear first-order equation.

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

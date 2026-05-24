---
title: Second Order Equations
status: tested
sources:
  - trench-elementary-differential-equations sections 5.1-5.7
  - differential-equations-repo-derived section 1
kg_deps:
  def:differential-equations-second-order-equations: []
  thm:differential-equations-second-order-equations-test:
    - def:differential-equations-second-order-equations
exports:
  - def:differential-equations-second-order-equations
  - thm:differential-equations-second-order-equations-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use second order equations without reducing it to a memorized formula?

## Objections

One objection says worked examples are enough. Another says the chapter title already tells the method. A third says checking is optional after algebra is finished.

## On The Contrary

A differential-equations answer is correct only when the equation form, data, hypotheses, and verification all agree.

## Main Answer

> [!def] Second Order Equations {#def:differential-equations-second-order-equations}
> A second-order linear equation has the form `a(t)y''+b(t)y'+c(t)y=g(t)` with y and its derivatives appearing linearly.

> [!thm] Second Order Equations Working Test {#thm:differential-equations-second-order-equations-test}
> For `ay''+by'+cy=0`, substituting `e^(rt)` gives the characteristic equation `ar^2+br+c=0`, whose roots determine the homogeneous solution pattern.
> [!proof]
> Substitution factors out nonzero `e^(rt)`, leaving the algebraic characteristic equation. The second-order solution space has dimension two, producing the repeated and complex root forms.

The load-bearing ideas are: linear second-order equations, characteristic roots, Wronskian, IVPs, undetermined coefficients, reduction of order, variation of parameters.

### Root cases

`y''-y'-6y=0` has roots 3 and -2, so `y=C1e^(3t)+C2e^(-2t)`. `y''-4y'+4y=0` has repeated root 2, so `y=(C1+C2t)e^(2t)`. `y''+2y'+5y=0` has roots `-1 +/- 2i`, so `y=e^(-t)(C1cos2t+C2sin2t)`.

### Forcing and IVP

For `y''-3y'+2y=e^(4t)`, homogeneous roots are 1 and 2. Try `y_p=Ae^(4t)`; substitution gives `6Ae^(4t)=e^(4t)`, so `A=1/6`. For `y''+y=0`, `y(0)=2`, `y'(0)=3`, solution is `2cos t+3sin t`.

### Reduction and variation of parameters

Given solution `y1=t` of `t^2y''-2ty'+2y=0`, set `y=vt`; substitution reduces to `t^3v''=0`, so a second solution is `t^2`. Variation of parameters uses a fundamental pair and Wronskian to build a particular solution when no undetermined-coefficients trial fits.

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

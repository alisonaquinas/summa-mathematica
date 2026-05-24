---
title: Laplace Transform
status: tested
sources:
  - trench-elementary-differential-equations sections 8.1-8.8
  - raisinghania-advanced-differential-equations Part IV-A
  - differential-equations-repo-derived section 1
kg_deps:
  def:differential-equations-laplace-transform: []
  thm:differential-equations-laplace-transform-test:
    - def:differential-equations-laplace-transform
exports:
  - def:differential-equations-laplace-transform
  - thm:differential-equations-laplace-transform-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use laplace transform without reducing it to a memorized formula?

## Objections

One objection says worked examples are enough. Another says the chapter title already tells the method. A third says checking is optional after algebra is finished.

## On The Contrary

A differential-equations answer is correct only when the equation form, data, hypotheses, and verification all agree.

## Main Answer

> [!def] Laplace Transform {#def:differential-equations-laplace-transform}
> The Laplace transform is `F(s)=int_0^infinity e^(-st)f(t)dt` when the integral converges.

> [!thm] Laplace Transform Working Test {#thm:differential-equations-laplace-transform-test}
> For suitable y, `L{y'}=sY-y(0)` and `L{y''}=s^2Y-sy(0)-y'(0)`, so constant-coefficient IVPs become algebraic equations for Y.
> [!proof]
> Integration by parts moves derivatives from y onto the exponential kernel and produces boundary terms at t=0; convergence removes the infinite endpoint term.

The load-bearing ideas are: Laplace definition, table, inverse transforms, derivative transforms, partial fractions, unit step, impulse, convolution, IVPs.

### Table and IVP

Basic entries: `L{1}=1/s`, `L{e^(at)}=1/(s-a)`, `L{cos bt}=s/(s^2+b^2)`, `L{sin bt}=b/(s^2+b^2)`. For `y''+3y'+2y=0`, `y(0)=1`, `y'(0)=0`, transform gives `(s^2Y-s)+3(sY-1)+2Y=0`, so `Y=(s+3)/[(s+1)(s+2)] = 2/(s+1)-1/(s+2)`. Thus `y=2e^(-t)-e^(-2t)`.

### Step, convolution, impulse

For `y'+y=u_2(t)`, `y(0)=0`, transform gives `Y=e^(-2s)/(s(s+1))`, hence `y=u_2(t)[1-e^(-(t-2))]`. If `Y=1/[s(s^2+1)]`, convolution gives `y=int_0^t sin tau d tau=1-cos t`. For `y'+y=delta(t-3)`, `Y=e^(-3s)/(s+1)`, so `y=u_3(t)e^(-(t-3))`.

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

---
title: Separable Equations
status: tested
sources:
  - trench-elementary-differential-equations section 2.2
  - trench-elementary-differential-equations section 2.4
  - differential-equations-repo-derived section 1
kg_deps:
  def:differential-equations-separable-equations: []
  thm:differential-equations-separable-equations-test:
    - def:differential-equations-separable-equations
exports:
  - def:differential-equations-separable-equations
  - thm:differential-equations-separable-equations-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use separable equations without reducing it to a memorized formula?

## Objections

One objection says worked examples are enough. Another says the chapter title already tells the method. A third says checking is optional after algebra is finished.

## On The Contrary

A differential-equations answer is correct only when the equation form, data, hypotheses, and verification all agree.

## Main Answer

> [!def] Separable Equations {#def:differential-equations-separable-equations}
> A first-order equation is separable when it can be rearranged as `dy/g(y)=f(t)dt` on intervals where the division is legal.

> [!thm] Separable Equations Working Test {#thm:differential-equations-separable-equations-test}
> For `y'=f(t)g(y)`, nonconstant solutions satisfy `int dy/g(y)=int f(t)dt+C`; roots of `g(y)=0` must be recorded separately as equilibrium solutions.
> [!proof]
> Division by `g(y)` and integration are valid only where `g(y)` is nonzero. Values that make `g(y)=0` solve the original equation but are removed by that division.

The load-bearing ideas are: separable form, implicit solutions, constant solutions, IVP constants, domain intervals.

### Explicit solution

Solve `y'=3t^2y`, `y(0)=5`. For `y!=0`, separate: `dy/y=3t^2dt`. Then `ln |y|=t^3+C`, so `y=Ce^(t^3)`. Initial data give `y=5e^(t^3)`.

### Implicit solution

Solve `dy/dx=x/(1+y^2)`. Separation gives `(1+y^2)dy=xdx`, hence `y+y^3/3=x^2/2+C`. Leaving this implicit is acceptable. Differentiating the implicit relation recovers the ODE.

### Lost equilibrium and domain

For `y'=y(4-y)`, first record `y=0` and `y=4`. For other solutions, `dy/[y(4-y)]=dt`, so `(1/4)ln|y/(4-y)|=t+C`. For `dy/dx=2x/(1-y)`, `y(0)=0`, integration gives `y-y^2/2=x^2`; the branch through the data is `y=1-sqrt(1-2x^2)`, valid only while `1-2x^2>0`.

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

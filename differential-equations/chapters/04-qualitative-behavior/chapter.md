---
title: Qualitative Behavior
status: tested
sources:
  - trench-elementary-differential-equations section 1.3
  - trench-elementary-differential-equations sections 3.1-3.3
  - trench-elementary-differential-equations section 4.4
  - differential-equations-repo-derived section 1
kg_deps:
  def:differential-equations-qualitative-behavior: []
  thm:differential-equations-qualitative-behavior-test:
    - def:differential-equations-qualitative-behavior
exports:
  - def:differential-equations-qualitative-behavior
  - thm:differential-equations-qualitative-behavior-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use qualitative behavior without reducing it to a memorized formula?

## Objections

One objection says worked examples are enough. Another says the chapter title already tells the method. A third says checking is optional after algebra is finished.

## On The Contrary

A differential-equations answer is correct only when the equation form, data, hypotheses, and verification all agree.

## Main Answer

> [!def] Qualitative Behavior {#def:differential-equations-qualitative-behavior}
> Qualitative analysis studies slopes, signs, equilibria, approximate steps, and long-term behavior without requiring a closed-form solution.

> [!thm] Qualitative Behavior Working Test {#thm:differential-equations-qualitative-behavior-test}
> For autonomous `y'=f(y)`, roots of `f` are equilibria and the sign of `f` between roots determines local motion and stability.
> [!proof]
> Where `f(y)>0`, solution values increase; where `f(y)<0`, they decrease. Arrows toward an equilibrium indicate stability; arrows away indicate instability.

The load-bearing ideas are: direction fields, equilibria, phase lines, stability, existence/uniqueness, Euler, improved Euler, Runge-Kutta.

### Phase line

For `y'=y(2-y)`, equilibria are 0 and 2. Signs are negative on `y<0`, positive on `0<y<2`, and negative on `y>2`. Thus 0 is unstable and 2 is stable. Initial values between 0 and 2 rise toward 2; values above 2 fall toward 2.

### Direction field

For `y'=t-y`, slopes are zero on `y=t`; below the line slopes are positive and above it slopes are negative. Curves through the field must be tangent to those local slope marks.

### Existence, uniqueness, and numerical checks

For `y'=sqrt(|y|)`, `y(0)=0`, continuity gives existence, but uniqueness can fail because the right side is not Lipschitz at 0. Euler stepping uses `y_{n+1}=y_n+hF(t_n,y_n)`. For `y'=t-y`, `y(0)=1`, `h=0.1`, Euler gives `y_1=0.9`, then `y_2=0.82`. Improved Euler and Runge-Kutta use more slope information, but still need qualitative sanity checks.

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

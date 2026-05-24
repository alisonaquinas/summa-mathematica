---
title: Boundary Value Problems
status: tested
sources:
  - raisinghania-advanced-differential-equations Part III
  - differential-equations-repo-derived section 1
kg_deps:
  def:differential-equations-boundary-value-problems: []
  thm:differential-equations-boundary-value-problems-test:
    - def:differential-equations-boundary-value-problems
exports:
  - def:differential-equations-boundary-value-problems
  - thm:differential-equations-boundary-value-problems-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use boundary value problems without reducing it to a memorized formula?

## Objections

One objection says worked examples are enough. Another says the chapter title already tells the method. A third says checking is optional after algebra is finished.

## On The Contrary

A differential-equations answer is correct only when the equation form, data, hypotheses, and verification all agree.

## Main Answer

> [!def] Boundary Value Problems {#def:differential-equations-boundary-value-problems}
> A boundary value problem specifies conditions at boundary points; an eigenvalue BVP has nonzero solutions only for special parameter values.

> [!thm] Boundary Value Problems Working Test {#thm:differential-equations-boundary-value-problems-test}
> For `X''+lambda X=0`, `X(0)=X(L)=0`, nonzero solutions occur only for `lambda=(n pi/L)^2` with eigenfunctions `sin(n pi x/L)`.
> [!proof]
> For zero or negative lambda, boundary conditions force the zero solution. For positive lambda `mu^2`, `X=Acos(mu x)+Bsin(mu x)`; `X(0)=0` gives A=0 and `X(L)=0` requires `mu L=n pi`.

The load-bearing ideas are: boundary data, eigenvalue BVPs, separated ODEs, eigenfunctions, orthogonality, Fourier coefficients, heat equation.

### Eigenvalues and orthogonality

Solving `X''+lambda X=0`, `X(0)=X(L)=0` gives `lambda_n=(n pi/L)^2`, `X_n=sin(n pi x/L)`. For `m!=n`, `int_0^L sin(m pi x/L)sin(n pi x/L)dx=0`. Therefore an initial profile may be expanded as `f(x)=sum b_n sin(n pi x/L)`, with `b_n=(2/L)int_0^L f(x)sin(n pi x/L)dx`.

### Heat equation

For `u_t=k u_xx`, `u(0,t)=u(L,t)=0`, `u(x,0)=f(x)`, set `u=XT`. Separation gives `T'/(kT)=X''/X=-lambda`. Hence `u=sum b_n e^(-k(n pi/L)^2t)sin(n pi x/L)`.

### Coefficient example

For `L=1` and `f(x)=1`, `b_n=2int_0^1 sin(n pi x)dx=2(1-(-1)^n)/(n pi)`. Even modes vanish; odd modes have coefficient `4/(n pi)`.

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

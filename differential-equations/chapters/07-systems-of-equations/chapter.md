---
title: Systems Of Equations
status: tested
sources:
  - trench-elementary-differential-equations sections 10.1-10.7
  - differential-equations-repo-derived section 1
kg_deps:
  def:differential-equations-systems-of-equations: []
  thm:differential-equations-systems-of-equations-test:
    - def:differential-equations-systems-of-equations
exports:
  - def:differential-equations-systems-of-equations
  - thm:differential-equations-systems-of-equations-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use systems of equations without reducing it to a memorized formula?

## Objections

One objection says worked examples are enough. Another says the chapter title already tells the method. A third says checking is optional after algebra is finished.

## On The Contrary

A differential-equations answer is correct only when the equation form, data, hypotheses, and verification all agree.

## Main Answer

> [!def] Systems Of Equations {#def:differential-equations-systems-of-equations}
> A linear first-order system has form `x'=A(t)x+f(t)`; for constant A, eigenpairs organize homogeneous solutions.

> [!thm] Systems Of Equations Working Test {#thm:differential-equations-systems-of-equations-test}
> If constant A has independent eigenvectors `v_i` with eigenvalues `lambda_i`, then `e^(lambda_i t)v_i` form independent solution columns of a fundamental matrix.
> [!proof]
> Differentiating `e^(lambda t)v` gives `lambda e^(lambda t)v`, equal to `Ae^(lambda t)v` when `Av=lambda v`. Independent eigenvectors give independent columns.

The load-bearing ideas are: matrix systems, eigenpairs, fundamental matrices, complex/repeated eigenvalues, nonhomogeneous variation of parameters.

### Real and complex eigenvalues

For `A=[[2,1],[1,2]]`, eigenpairs are `3,(1,1)` and `1,(1,-1)`, so `x=C1e^(3t)(1,1)+C2e^t(1,-1)`. A fundamental matrix uses those two columns. For `A=[[0,-2],[2,0]]`, eigenvalues are `+/-2i`; real solutions rotate: `C1(cos2t,sin2t)+C2(-sin2t,cos2t)`.

### Repeated eigenvalue

For `A=[[2,1],[0,2]]`, eigenvalue 2 has one eigenvector `v=(1,0)`. Choose generalized vector `w=(0,1)` with `(A-2I)w=v`. Solutions are `e^(2t)v` and `e^(2t)(tv+w)`.

### Variation of parameters

For `x'=Ax+g(t)`, a particular solution is `x_p=Phi(t) int Phi(t)^(-1)g(t)dt`. Example: `x1'=x1+e^t`, `x2'=2x2`; with `Phi=diag(e^t,e^(2t))`, one particular solution is `(te^t,0)`.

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

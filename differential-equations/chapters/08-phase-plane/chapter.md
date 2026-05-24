---
title: Phase Plane
status: tested
sources:
  - trench-elementary-differential-equations section 4.4
  - trench-elementary-differential-equations sections 10.1-10.6
  - differential-equations-repo-derived section 1
kg_deps:
  def:differential-equations-phase-plane: []
  thm:differential-equations-phase-plane-test:
    - def:differential-equations-phase-plane
exports:
  - def:differential-equations-phase-plane
  - thm:differential-equations-phase-plane-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use phase plane without reducing it to a memorized formula?

## Objections

One objection says worked examples are enough. Another says the chapter title already tells the method. A third says checking is optional after algebra is finished.

## On The Contrary

A differential-equations answer is correct only when the equation form, data, hypotheses, and verification all agree.

## Main Answer

> [!def] Phase Plane {#def:differential-equations-phase-plane}
> A phase plane is the state space for `x'=f(x,y)`, `y'=g(x,y)`, where trajectories show state change without plotting time separately.

> [!thm] Phase Plane Working Test {#thm:differential-equations-phase-plane-test}
> At a hyperbolic equilibrium, eigenvalues of the Jacobian classify the local phase portrait as saddle, node, spiral, source, or sink.
> [!proof]
> Differentiability gives a linear approximation plus higher-order error. If no eigenvalue has zero real part, the linear part controls nearby qualitative behavior.

The load-bearing ideas are: planar autonomous systems, nullclines, equilibria, Jacobian, node, saddle, spiral, center, limits of linearization.

### Nonlinear phase-plane example

For `x'=x(1-x-y)`, `y'=y(2-x-y)`, nullclines are `x=0`, `x+y=1`, `y=0`, and `x+y=2`. Equilibria are `(0,0)`, `(1,0)`, and `(0,2)`. The Jacobian is `[[1-2x-y,-x],[-y,2-x-2y]]`.

At `(0,0)`, eigenvalues are 1 and 2: unstable node. At `(1,0)`, eigenvalues are -1 and 1: saddle. At `(0,2)`, eigenvalues are -1 and -2: stable node.

### Classification and limits

Opposite-sign real eigenvalues give a saddle. Both negative real eigenvalues give a sink; both positive give a source. Complex eigenvalues with negative real part give a spiral sink; with positive real part, a spiral source. Pure imaginary or zero real part is nonhyperbolic, so nonlinear terms must be checked.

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

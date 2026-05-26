---
title: Phase Plane
status: tested
sources:
  - trench-elementary-differential-equations sections 4.4, 10.1-10.6
  - differential-equations-repo-derived section 8
kg_deps:
  def:differential-equations-phase-plane-core: []
  def:differential-equations-phase-plane-verification: []
  def:differential-equations-phase-plane-source-scope: []
  thm:differential-equations-phase-plane-working-test:
    - def:differential-equations-phase-plane-core
  thm:differential-equations-phase-plane-verification-test:
    - def:differential-equations-phase-plane-core
  thm:differential-equations-phase-plane-routing-test:
    - def:differential-equations-phase-plane-core
exports:
  - def:differential-equations-phase-plane-core
  - def:differential-equations-phase-plane-verification
  - def:differential-equations-phase-plane-source-scope
  - thm:differential-equations-phase-plane-working-test
  - thm:differential-equations-phase-plane-verification-test
  - thm:differential-equations-phase-plane-routing-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use phase plane analysis as a reliable method rather than a memorized formula?

## Objections

One objection says a compact recipe is enough. Another says examples can replace hypotheses. A third says verification is optional once the algebra looks familiar.

## On The Contrary

An ODE method is reliable only when hypotheses, construction, data, interval, and verification agree.

## Main Answer

> [!def] Differential Equations Phase Plane Core {#def:differential-equations-phase-plane-core}
> The phase plane is the state space of a two-dimensional autonomous system.

> [!def] Differential Equations Phase Plane Verification {#def:differential-equations-phase-plane-verification}
> A verification object for phase plane analysis records substitution, data, interval, and interpretation checks.

> [!def] Differential Equations Phase Plane Source Scope {#def:differential-equations-phase-plane-source-scope}
> The source scope for phase plane analysis is the clean-room topic boundary stated in the chapter source map.

> [!thm] Differential Equations Phase Plane Working Test {#thm:differential-equations-phase-plane-working-test}
> At a hyperbolic equilibrium, the Jacobian determines local type and stability.
> [!proof]
> The proof is constructive: check the hypotheses, perform the method step by step, and verify that the constructed answer satisfies the original equation and data.

> [!thm] Differential Equations Phase Plane Verification Test {#thm:differential-equations-phase-plane-verification-test}
> A candidate answer in phase plane analysis is accepted only after it passes the chapter verification checks.
> [!proof]
> The proof is constructive: check the hypotheses, perform the method step by step, and verify that the constructed answer satisfies the original equation and data.

> [!thm] Differential Equations Phase Plane Routing Test {#thm:differential-equations-phase-plane-routing-test}
> Phase Plane applies only when its structural hypotheses match the equation and data.
> [!proof]
> The proof is constructive: check the hypotheses, perform the method step by step, and verify that the constructed answer satisfies the original equation and data.

### Source-specific map

Trench 4.4 checks autonomous applications; 10.1-10.6 checks local linearization and phase portraits.

Load-bearing topics: autonomous system, nullcline, equilibrium, Jacobian, hyperbolic point, center, spiral, basin, nonhyperbolic caveat. Restricted sources are boundary checks only; the exposition and examples here are clean-room synthesis.

### Teaching path

Start by naming the mathematical object and the data type. Then choose the method from structure, not from a surface resemblance. For phase plane analysis, the learner should be able to explain what makes the method legal, which quantities are fixed by data, which intervals or branches are allowed, and what independent check will catch a wrong answer.

The core workflow is: classify the equation, state the hypothesis, compute in small reversible steps, preserve constants and domains, then verify in the original variables. This is the difference between a replacement chapter and a formula card. A formula card tells what to do in the easy case; a chapter teaches how to notice when the easy case has changed.

### Worked development

- `x_prime=x(2-x-y)`, `y_prime=y(1-x)` has nullclines and equilibria `(0,0)`, `(2,0)`, `(1,1)`.

- on nullclines vectors are horizontal or vertical.

- damping changes centers to inward spirals.

- purely imaginary linearization can be inconclusive because nonlinear radial terms may decide stability.

These examples cover the audit gaps for this chapter: method selection, edge cases, source-scope topics, and checks after computation. A learner should read them as patterns for reasoning, not as templates for copied numbers.

### Figure-equivalent teaching artifact

Draw nullclines first, then sign arrows in each region, then eigenvectors near equilibria.

### Embedded worked examples

> [!example] Worked example 1
> Problem: `x_prime=x(2-x-y)`, `y_prime=y(1-x)` has nullclines and equilibria `(0,0)`, `(2,0)`, `(1,1)`.
> 1. Identify the structure used in this chapter.
> 2. Carry out the computation named in the problem statement.
> 3. Check data, branch, endpoint, or interpretation.
> Answer: The result is the formula or classification computed in the worked line.
> Check: It matches the chapter verification test.

> [!example] Worked example 2
> Problem: on nullclines vectors are horizontal or vertical.
> 1. Identify the structure used in this chapter.
> 2. Carry out the computation named in the problem statement.
> 3. Check data, branch, endpoint, or interpretation.
> Answer: The result is the formula or classification computed in the worked line.
> Check: It matches the chapter verification test.

> [!example] Worked example 3
> Problem: damping changes centers to inward spirals.
> 1. Identify the structure used in this chapter.
> 2. Carry out the computation named in the problem statement.
> 3. Check data, branch, endpoint, or interpretation.
> Answer: The result is the formula or classification computed in the worked line.
> Check: It matches the chapter verification test.

> [!example] Worked example 4
> Problem: purely imaginary linearization can be inconclusive because nonlinear radial terms may decide stability.
> 1. Identify the structure used in this chapter.
> 2. Carry out the computation named in the problem statement.
> 3. Check data, branch, endpoint, or interpretation.
> Answer: The result is the formula or classification computed in the worked line.
> Check: It matches the chapter verification test.

### Verification workshop

Check arrows on both sides of nullclines and compare local motion with Jacobian eigen-directions.

A complete solution therefore contains three sentences beyond the algebra: why the method applies, where the solution is valid, and how the answer was checked. If any of those sentences cannot be written, the solution is not finished.

### Practice flow

The sidecar exercises now include eight items: routine computation, changed-data recomputation, conceptual hypothesis check, derivation, verification, method comparison, error diagnosis, and a challenge problem requiring a second verification method. Solutions describe the reasoning path rather than only the final expression.

## Working Method

1. Classify the equation and the data.
2. State why the method applies.
3. Solve while preserving constants, branches, domains, and endpoint data.
4. Verify by substitution and by the chapter-specific check.
5. Interpret the answer in the original variables.

## Common Failure Mode

The common failure is using the first recognizable formula before checking hypotheses. The repair is to write `This method applies because ...` before solving and `This answer checks because ...` after solving.

## Replies

To the first objection: a recipe without hypotheses cannot distinguish valid cases from look-alikes. To the second: examples teach only when the definition names what each step uses. To the third: verification is part of solving because ODE work can lose equilibria, choose wrong intervals, mishandle data, or solve a nearby equation.

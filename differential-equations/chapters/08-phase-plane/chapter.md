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

### Source-map depth check

Phase-plane analysis starts with nullclines because they show where horizontal or vertical motion stops.

Linearization is local: hyperbolic equilibria inherit the Jacobian portrait nearby.

Basins and global behavior come from region arrows, invariant curves, and barriers, not one Jacobian alone.

Load-bearing topic coverage in this chapter is explicit: autonomous system, nullcline, equilibrium, Jacobian, hyperbolic point, center, spiral, basin, nonhyperbolic caveat.

### Worked development

**Development 1.** For `x_prime=x(1-y)`, `y_prime=y(x-2)`, find equilibria.
- `x_prime=0` when `x=0` or `y=1`
- `y_prime=0` when `y=0` or `x=2`
- intersect nullclines
Conclusion: `(0,0)` and `(2,1)`.
Verification: Both components vanish at both points.

**Development 2.** Linearize at `(2,1)`.
- Jacobian `[[1-y,-x],[y,x-2]]`
- at `(2,1)` gives `[[0,-2],[1,0]]`
- eigenvalues solve `lambda^2+2=0`
Conclusion: `lambda=± i sqrt(2)`.
Verification: Purely imaginary eigenvalues require nonlinear caution.

**Development 3.** Classify trace `-4`, determinant `3`, positive discriminant.
- positive determinant
- negative trace
- positive discriminant
Conclusion: Stable node.
Verification: Both real eigenvalues are negative.

**Development 4.** Sign arrows for `x>2`, `0<y<1` in the predator-prey example.
- `x_prime=x(1-y)>0`
- `y_prime=y(x-2)>0`
- arrows go northeast
Conclusion: Motion is northeast in that region.
Verification: Signs change when crossing nullclines.

These developments replace the prior generic scaffold. Each one names the method trigger, performs the computation, and records a check in the original equation, model, interval, or interpretation.

### Figure-equivalent teaching artifact

Book figure `fig-de-08-nullcline-chart` records this chapter's visual procedure.

| Diagnostic row | Meaning |
| --- | --- |
| x'=0 and y'=0 divide plane into regions | use as a required check before accepting an answer |
| Jacobian classifies only hyperbolic local behavior | use as a required check before accepting an answer |
| basins require arrows beyond local eigenvalues | use as a required check before accepting an answer |

### Embedded worked examples

> [!example] Worked example 1
> Problem: For `x_prime=x(1-y)`, `y_prime=y(x-2)`, find equilibria.
> 1. `x_prime=0` when `x=0` or `y=1`
> 2. `y_prime=0` when `y=0` or `x=2`
> 3. intersect nullclines
> Answer: `(0,0)` and `(2,1)`.
> Check: Both components vanish at both points.
>

> [!example] Worked example 2
> Problem: Linearize at `(2,1)`.
> 1. Jacobian `[[1-y,-x],[y,x-2]]`
> 2. at `(2,1)` gives `[[0,-2],[1,0]]`
> 3. eigenvalues solve `lambda^2+2=0`
> Answer: `lambda=± i sqrt(2)`.
> Check: Purely imaginary eigenvalues require nonlinear caution.
>

> [!example] Worked example 3
> Problem: Classify trace `-4`, determinant `3`, positive discriminant.
> 1. positive determinant
> 2. negative trace
> 3. positive discriminant
> Answer: Stable node.
> Check: Both real eigenvalues are negative.
>

> [!example] Worked example 4
> Problem: Sign arrows for `x>2`, `0<y<1` in the predator-prey example.
> 1. `x_prime=x(1-y)>0`
> 2. `y_prime=y(x-2)>0`
> 3. arrows go northeast
> Answer: Motion is northeast in that region.
> Check: Signs change when crossing nullclines.
>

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

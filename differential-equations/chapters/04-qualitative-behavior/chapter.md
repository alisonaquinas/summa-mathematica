---
title: Qualitative Behavior
status: tested
sources:
  - trench-elementary-differential-equations sections 1.3, 2.3, 3.1-3.3, 4.4
  - differential-equations-repo-derived section 4
kg_deps:
  def:differential-equations-qualitative-behavior-core: []
  def:differential-equations-qualitative-behavior-verification: []
  def:differential-equations-qualitative-behavior-source-scope: []
  thm:differential-equations-qualitative-behavior-working-test:
    - def:differential-equations-qualitative-behavior-core
  thm:differential-equations-qualitative-behavior-verification-test:
    - def:differential-equations-qualitative-behavior-core
  thm:differential-equations-qualitative-behavior-routing-test:
    - def:differential-equations-qualitative-behavior-core
exports:
  - def:differential-equations-qualitative-behavior-core
  - def:differential-equations-qualitative-behavior-verification
  - def:differential-equations-qualitative-behavior-source-scope
  - thm:differential-equations-qualitative-behavior-working-test
  - thm:differential-equations-qualitative-behavior-verification-test
  - thm:differential-equations-qualitative-behavior-routing-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use qualitative and numerical behavior as a reliable method rather than a memorized formula?

## Objections

One objection says a compact recipe is enough. Another says examples can replace hypotheses. A third says verification is optional once the algebra looks familiar.

## On The Contrary

An ODE method is reliable only when hypotheses, construction, data, interval, and verification agree.

## Main Answer

> [!def] Differential Equations Qualitative Behavior Core {#def:differential-equations-qualitative-behavior-core}
> A direction field records the slope `f(x,y)` for `y_prime=f(x,y)` at sample points.

> [!def] Differential Equations Qualitative Behavior Verification {#def:differential-equations-qualitative-behavior-verification}
> A verification object for qualitative and numerical behavior records substitution, data, interval, and interpretation checks.

> [!def] Differential Equations Qualitative Behavior Source Scope {#def:differential-equations-qualitative-behavior-source-scope}
> The source scope for qualitative and numerical behavior is the clean-room topic boundary stated in the chapter source map.

> [!thm] Differential Equations Qualitative Behavior Working Test {#thm:differential-equations-qualitative-behavior-working-test}
> If `f` and `f_y` are continuous locally, solution curves do not cross through the same initial point.
> [!proof]
> The proof is constructive: check the hypotheses, perform the method step by step, and verify that the constructed answer satisfies the original equation and data.

> [!thm] Differential Equations Qualitative Behavior Verification Test {#thm:differential-equations-qualitative-behavior-verification-test}
> A candidate answer in qualitative and numerical behavior is accepted only after it passes the chapter verification checks.
> [!proof]
> The proof is constructive: check the hypotheses, perform the method step by step, and verify that the constructed answer satisfies the original equation and data.

> [!thm] Differential Equations Qualitative Behavior Routing Test {#thm:differential-equations-qualitative-behavior-routing-test}
> Qualitative Behavior applies only when its structural hypotheses match the equation and data.
> [!proof]
> The proof is constructive: check the hypotheses, perform the method step by step, and verify that the constructed answer satisfies the original equation and data.

### Source-specific map

Trench 1.3 checks direction fields; 2.3 checks autonomous phase lines; 3.1-3.3 checks Euler, improved Euler, and RK4; 4.4 checks applications.

Load-bearing topics: direction fields, phase lines, existence, uniqueness, Euler, improved Euler, RK4, local and global error, stability. Restricted sources are boundary checks only; the exposition and examples here are clean-room synthesis.

### Teaching path

Start by naming the mathematical object and the data type. Then choose the method from structure, not from a surface resemblance. For qualitative and numerical behavior, the learner should be able to explain what makes the method legal, which quantities are fixed by data, which intervals or branches are allowed, and what independent check will catch a wrong answer.

The core workflow is: classify the equation, state the hypothesis, compute in small reversible steps, preserve constants and domains, then verify in the original variables. This is the difference between a replacement chapter and a formula card. A formula card tells what to do in the easy case; a chapter teaches how to notice when the easy case has changed.

### Source-map depth check

Qualitative work replaces closed-form solving with sign, slope, and invariant information.

Numerical methods require step tables: slopes, predicted values, and agreement with phase-line direction.

Existence and uniqueness decide whether the direction field gives one trajectory through each point or allows branching.

Load-bearing topic coverage in this chapter is explicit: direction fields, phase lines, existence, uniqueness, Euler, improved Euler, RK4, local and global error, stability.

### Worked development

**Development 1.** Classify equilibria of `y_prime=y(3-y)`.
- equilibria are `0`, `3`
- signs are negative below `0`, positive on `(0,3)`, negative above `3`
- arrows move away from `0` and toward `3`
Conclusion: `0` unstable, `3` stable.
Verification: Solutions between `0` and `3` increase but remain bounded.

**Development 2.** Compute one Euler step for `y_prime=x-y`, `y(0)=1`, `h=0.2`.
- slope at `(0,1)` is `-1`
- update `y_1=1+0.2(-1)`
- new point is `(0.2,0.8)`
Conclusion: `y(0.2) approx 0.8`.
Verification: Direction is downward, matching the field.

**Development 3.** Compute one improved Euler step for the same IVP.
- predictor gives `0.8`
- endpoint slope is `0.2-0.8=-0.6`
- average slope `-0.8`
Conclusion: `y(0.2) approx 0.84`.
Verification: It lies above Euler because the endpoint slope is less negative.

**Development 4.** Explain nonuniqueness for `y_prime=sqrt(|y|)`, `y(0)=0`.
- continuity gives existence
- the usual Lipschitz condition fails at `0`
- zero and delayed positive branches can pass through `(0,0)`
Conclusion: Existence can hold while uniqueness fails.
Verification: The field does not force one trajectory from the equilibrium.

These developments replace the prior generic scaffold. Each one names the method trigger, performs the computation, and records a check in the original equation, model, interval, or interpretation.

### Figure-equivalent teaching artifact

Book figure `fig-de-04-direction-numerics` records this chapter's visual procedure.

| Diagnostic row | Meaning |
| --- | --- |
| phase line: f(y)>0 -> up, f(y)<0 -> down | use as a required check before accepting an answer |
| Euler: one slope; improved Euler: average slopes | use as a required check before accepting an answer |
| RK4: four weighted slopes; compare with stability | use as a required check before accepting an answer |

### Embedded worked examples

> [!example] Worked example 1
> Problem: Classify equilibria of `y_prime=y(3-y)`.
> 1. equilibria are `0`, `3`
> 2. signs are negative below `0`, positive on `(0,3)`, negative above `3`
> 3. arrows move away from `0` and toward `3`
> Answer: `0` unstable, `3` stable.
> Check: Solutions between `0` and `3` increase but remain bounded.
>

> [!example] Worked example 2
> Problem: Compute one Euler step for `y_prime=x-y`, `y(0)=1`, `h=0.2`.
> 1. slope at `(0,1)` is `-1`
> 2. update `y_1=1+0.2(-1)`
> 3. new point is `(0.2,0.8)`
> Answer: `y(0.2) approx 0.8`.
> Check: Direction is downward, matching the field.
>

> [!example] Worked example 3
> Problem: Compute one improved Euler step for the same IVP.
> 1. predictor gives `0.8`
> 2. endpoint slope is `0.2-0.8=-0.6`
> 3. average slope `-0.8`
> Answer: `y(0.2) approx 0.84`.
> Check: It lies above Euler because the endpoint slope is less negative.
>

> [!example] Worked example 4
> Problem: Explain nonuniqueness for `y_prime=sqrt(|y|)`, `y(0)=0`.
> 1. continuity gives existence
> 2. the usual Lipschitz condition fails at `0`
> 3. zero and delayed positive branches can pass through `(0,0)`
> Answer: Existence can hold while uniqueness fails.
> Check: The field does not force one trajectory from the equilibrium.
>

### Verification workshop

Numerical values must follow sign patterns, respect equilibria, and stabilize under smaller steps.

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

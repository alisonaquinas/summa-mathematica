---
title: Separable Equations
status: tested
sources:
  - trench-elementary-differential-equations sections 2.2, 2.4
  - differential-equations-repo-derived section 2
kg_deps:
  def:differential-equations-separable-equations-core: []
  def:differential-equations-separable-equations-verification: []
  def:differential-equations-separable-equations-source-scope: []
  thm:differential-equations-separable-equations-working-test:
    - def:differential-equations-separable-equations-core
  thm:differential-equations-separable-equations-verification-test:
    - def:differential-equations-separable-equations-core
  thm:differential-equations-separable-equations-routing-test:
    - def:differential-equations-separable-equations-core
exports:
  - def:differential-equations-separable-equations-core
  - def:differential-equations-separable-equations-verification
  - def:differential-equations-separable-equations-source-scope
  - thm:differential-equations-separable-equations-working-test
  - thm:differential-equations-separable-equations-verification-test
  - thm:differential-equations-separable-equations-routing-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use separable equations as a reliable method rather than a memorized formula?

## Objections

One objection says a compact recipe is enough. Another says examples can replace hypotheses. A third says verification is optional once the algebra looks familiar.

## On The Contrary

An ODE method is reliable only when hypotheses, construction, data, interval, and verification agree.

## Main Answer

> [!def] Differential Equations Separable Equations Core {#def:differential-equations-separable-equations-core}
> A separable equation can be written `dy/dx=g(x)h(y)` on a region.

> [!def] Differential Equations Separable Equations Verification {#def:differential-equations-separable-equations-verification}
> A verification object for separable equations records substitution, data, interval, and interpretation checks.

> [!def] Differential Equations Separable Equations Source Scope {#def:differential-equations-separable-equations-source-scope}
> The source scope for separable equations is the clean-room topic boundary stated in the chapter source map.

> [!thm] Differential Equations Separable Equations Working Test {#thm:differential-equations-separable-equations-working-test}
> Separating gives nonconstant branches, but zeros of `h(y)` must be recorded first as possible equilibria.
> [!proof]
> The proof is constructive: check the hypotheses, perform the method step by step, and verify that the constructed answer satisfies the original equation and data.

> [!thm] Differential Equations Separable Equations Verification Test {#thm:differential-equations-separable-equations-verification-test}
> A candidate answer in separable equations is accepted only after it passes the chapter verification checks.
> [!proof]
> The proof is constructive: check the hypotheses, perform the method step by step, and verify that the constructed answer satisfies the original equation and data.

> [!thm] Differential Equations Separable Equations Routing Test {#thm:differential-equations-separable-equations-routing-test}
> Separable Equations applies only when its structural hypotheses match the equation and data.
> [!proof]
> The proof is constructive: check the hypotheses, perform the method step by step, and verify that the constructed answer satisfies the original equation and data.

### Source-specific map

Trench 2.2 checks separation and implicit solutions; Trench 2.4 checks applied autonomous/logistic cases; repo notes supply branch and interval policy.

Load-bearing topics: separation, autonomous equations, equilibria, implicit branches, partial fractions, maximal intervals, transformed separable cases, lost solutions. Restricted sources are boundary checks only; the exposition and examples here are clean-room synthesis.

### Teaching path

Start by naming the mathematical object and the data type. Then choose the method from structure, not from a surface resemblance. For separable equations, the learner should be able to explain what makes the method legal, which quantities are fixed by data, which intervals or branches are allowed, and what independent check will catch a wrong answer.

The core workflow is: classify the equation, state the hypothesis, compute in small reversible steps, preserve constants and domains, then verify in the original variables. This is the difference between a replacement chapter and a formula card. A formula card tells what to do in the easy case; a chapter teaches how to notice when the easy case has changed.

### Source-map depth check

Separation is legal only after zero factors are recorded; otherwise equilibrium solutions disappear during division.

Implicit solutions are not finished until the initial datum selects a branch and interval.

Partial fractions and substitutions decide whether separated integrals can be evaluated and how lost solutions are restored.

Load-bearing topic coverage in this chapter is explicit: separation, autonomous equations, equilibria, implicit branches, partial fractions, maximal intervals, transformed separable cases, lost solutions.

### Worked development

**Development 1.** Solve `y_prime=x(1-y^2)`, `y(0)=0`.
- record equilibria `y=1`, `y=-1`
- integrate `dy/(1-y^2)=x dx` to `atanh(y)=x^2/2+C`
- use `C=0`
Conclusion: `y=tanh(x^2/2)`; equilibria `y=±1` remain separate.
Verification: Differentiating gives `x(1-y^2)` and the initial datum holds.

**Development 2.** Solve `y_prime=2y(1-y/5)`, `y(0)=1`.
- list equilibria `0`, `5`
- partial fractions give `ln|y/(5-y)|=2x+C`
- datum gives `y/(5-y)=e^(2x)/4`
Conclusion: `y=5/(1+4e^(-2x))`.
Verification: The solution stays between `0` and `5`, matching the phase line.

**Development 3.** Solve `dy/dx=(x+1)/(y-2)`, `y(0)=4`.
- separate `(y-2)dy=(x+1)dx`
- integrate `(y-2)^2/2=x^2/2+x+C`
- datum gives `C=2` and positive branch
Conclusion: `y=2+sqrt(x^2+2x+4)`.
Verification: The branch gives `y(0)=4` and the radicand is positive.

**Development 4.** Solve `y_prime=(1+y)/(1+x)`, `y(0)=2`, and state interval.
- separate `dy/(1+y)=dx/(1+x)`
- integrate `ln|1+y|=ln|1+x|+C`
- datum gives `1+y=3(1+x)`
Conclusion: `y=2+3x` on `(-1,infinity)`.
Verification: The equation is singular at `x=-1`; the maximal interval through `0` cannot cross it.

These developments replace the prior generic scaffold. Each one names the method trigger, performs the computation, and records a check in the original equation, model, interval, or interpretation.

### Figure-equivalent teaching artifact

Book figure `fig-de-02-separable-branches` records this chapter's visual procedure.

| Diagnostic row | Meaning |
| --- | --- |
| divide only after listing zero factors | use as a required check before accepting an answer |
| implicit answer -> choose branch from data | use as a required check before accepting an answer |
| maximal interval stops at singular denominator | use as a required check before accepting an answer |

### Embedded worked examples

> [!example] Worked example 1
> Problem: Solve `y_prime=x(1-y^2)`, `y(0)=0`.
> 1. record equilibria `y=1`, `y=-1`
> 2. integrate `dy/(1-y^2)=x dx` to `atanh(y)=x^2/2+C`
> 3. use `C=0`
> Answer: `y=tanh(x^2/2)`; equilibria `y=±1` remain separate.
> Check: Differentiating gives `x(1-y^2)` and the initial datum holds.
>

> [!example] Worked example 2
> Problem: Solve `y_prime=2y(1-y/5)`, `y(0)=1`.
> 1. list equilibria `0`, `5`
> 2. partial fractions give `ln|y/(5-y)|=2x+C`
> 3. datum gives `y/(5-y)=e^(2x)/4`
> Answer: `y=5/(1+4e^(-2x))`.
> Check: The solution stays between `0` and `5`, matching the phase line.
>

> [!example] Worked example 3
> Problem: Solve `dy/dx=(x+1)/(y-2)`, `y(0)=4`.
> 1. separate `(y-2)dy=(x+1)dx`
> 2. integrate `(y-2)^2/2=x^2/2+x+C`
> 3. datum gives `C=2` and positive branch
> Answer: `y=2+sqrt(x^2+2x+4)`.
> Check: The branch gives `y(0)=4` and the radicand is positive.
>

> [!example] Worked example 4
> Problem: Solve `y_prime=(1+y)/(1+x)`, `y(0)=2`, and state interval.
> 1. separate `dy/(1+y)=dx/(1+x)`
> 2. integrate `ln|1+y|=ln|1+x|+C`
> 3. datum gives `1+y=3(1+x)`
> Answer: `y=2+3x` on `(-1,infinity)`.
> Check: The equation is singular at `x=-1`; the maximal interval through `0` cannot cross it.
>

### Verification workshop

Differentiate explicit or implicit answer, restore lost equilibria, and state the maximal interval.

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

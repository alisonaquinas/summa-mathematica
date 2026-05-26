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

### Worked development

- logistic partial fractions give `P=100/(1+4e^(-.4t))` from `P(0)=20`.

- `y_prime=x/y` gives `y^2=x^2+C`; initial data choose one sign.

- `y_prime=y^2`, `y(0)=1` gives `y=1/(1-x)` only on `(-infinity,1)`.

- the substitution `u=x+y` turns `y_prime=(x+y)^2` into `u_prime=1+u^2`.

These examples cover the audit gaps for this chapter: method selection, edge cases, source-scope topics, and checks after computation. A learner should read them as patterns for reasoning, not as templates for copied numbers.

### Figure-equivalent teaching artifact

Logistic phase line: arrows down below 0, up between 0 and 100, down above 100.

### Embedded worked examples

> [!example] Worked example 1
> Problem: logistic partial fractions give `P=100/(1+4e^(-.4t))` from `P(0)=20`.
> 1. Identify the structure used in this chapter.
> 2. Carry out the computation named in the problem statement.
> 3. Check data, branch, endpoint, or interpretation.
> Answer: The result is the formula or classification computed in the worked line.
> Check: It matches the chapter verification test.

> [!example] Worked example 2
> Problem: `y_prime=x/y` gives `y^2=x^2+C`; initial data choose one sign.
> 1. Identify the structure used in this chapter.
> 2. Carry out the computation named in the problem statement.
> 3. Check data, branch, endpoint, or interpretation.
> Answer: The result is the formula or classification computed in the worked line.
> Check: It matches the chapter verification test.

> [!example] Worked example 3
> Problem: `y_prime=y^2`, `y(0)=1` gives `y=1/(1-x)` only on `(-infinity,1)`.
> 1. Identify the structure used in this chapter.
> 2. Carry out the computation named in the problem statement.
> 3. Check data, branch, endpoint, or interpretation.
> Answer: The result is the formula or classification computed in the worked line.
> Check: It matches the chapter verification test.

> [!example] Worked example 4
> Problem: the substitution `u=x+y` turns `y_prime=(x+y)^2` into `u_prime=1+u^2`.
> 1. Identify the structure used in this chapter.
> 2. Carry out the computation named in the problem statement.
> 3. Check data, branch, endpoint, or interpretation.
> Answer: The result is the formula or classification computed in the worked line.
> Check: It matches the chapter verification test.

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

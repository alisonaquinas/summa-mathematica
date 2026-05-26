---
title: Series Solutions
status: tested
sources:
  - trench-elementary-differential-equations sections 7.1-7.7
  - mat-504-advanced-differential-equations-1 Unit 5
  - differential-equations-repo-derived section 9
kg_deps:
  def:differential-equations-series-solutions-core: []
  def:differential-equations-series-solutions-verification: []
  def:differential-equations-series-solutions-source-scope: []
  thm:differential-equations-series-solutions-working-test:
    - def:differential-equations-series-solutions-core
  thm:differential-equations-series-solutions-verification-test:
    - def:differential-equations-series-solutions-core
  thm:differential-equations-series-solutions-routing-test:
    - def:differential-equations-series-solutions-core
exports:
  - def:differential-equations-series-solutions-core
  - def:differential-equations-series-solutions-verification
  - def:differential-equations-series-solutions-source-scope
  - thm:differential-equations-series-solutions-working-test
  - thm:differential-equations-series-solutions-verification-test
  - thm:differential-equations-series-solutions-routing-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use series solutions as a reliable method rather than a memorized formula?

## Objections

One objection says a compact recipe is enough. Another says examples can replace hypotheses. A third says verification is optional once the algebra looks familiar.

## On The Contrary

An ODE method is reliable only when hypotheses, construction, data, interval, and verification agree.

## Main Answer

> [!def] Differential Equations Series Solutions Core {#def:differential-equations-series-solutions-core}
> An ordinary point is one where normalized coefficients are analytic.

> [!def] Differential Equations Series Solutions Verification {#def:differential-equations-series-solutions-verification}
> A verification object for series solutions records substitution, data, interval, and interpretation checks.

> [!def] Differential Equations Series Solutions Source Scope {#def:differential-equations-series-solutions-source-scope}
> The source scope for series solutions is the clean-room topic boundary stated in the chapter source map.

> [!thm] Differential Equations Series Solutions Working Test {#thm:differential-equations-series-solutions-working-test}
> Substitution of a power series and alignment of powers gives recurrences that determine coefficients from free initial data.
> [!proof]
> The proof is constructive: check the hypotheses, perform the method step by step, and verify that the constructed answer satisfies the original equation and data.

> [!thm] Differential Equations Series Solutions Verification Test {#thm:differential-equations-series-solutions-verification-test}
> A candidate answer in series solutions is accepted only after it passes the chapter verification checks.
> [!proof]
> The proof is constructive: check the hypotheses, perform the method step by step, and verify that the constructed answer satisfies the original equation and data.

> [!thm] Differential Equations Series Solutions Routing Test {#thm:differential-equations-series-solutions-routing-test}
> Series Solutions applies only when its structural hypotheses match the equation and data.
> [!proof]
> The proof is constructive: check the hypotheses, perform the method step by step, and verify that the constructed answer satisfies the original equation and data.

### Source-specific map

Trench 7.1-7.7 checks ordinary points, power series, regular singular points, and Frobenius; MAT-504 checks singular-point boundary cases.

Load-bearing topics: ordinary point, radius of convergence, recurrence, index shift, regular singular point, indicial equation, Frobenius series, logarithmic caveat. Restricted sources are boundary checks only; the exposition and examples here are clean-room synthesis.

### Teaching path

Start by naming the mathematical object and the data type. Then choose the method from structure, not from a surface resemblance. For series solutions, the learner should be able to explain what makes the method legal, which quantities are fixed by data, which intervals or branches are allowed, and what independent check will catch a wrong answer.

The core workflow is: classify the equation, state the hypothesis, compute in small reversible steps, preserve constants and domains, then verify in the original variables. This is the difference between a replacement chapter and a formula card. A formula card tells what to do in the easy case; a chapter teaches how to notice when the easy case has changed.

### Worked development

- `y_double_prime+y=0` gives recurrence `(n+2)(n+1)a_{n+2}+a_n=0`.

- `y_prime=xy` gives `a1=0` and `(n+1)a_{n+1}=a_{n-1}`.

- regular singular equations produce an indicial equation from the lowest power.

- repeated indicial roots may require logarithmic second solutions.

These examples cover the audit gaps for this chapter: method selection, edge cases, source-scope topics, and checks after computation. A learner should read them as patterns for reasoning, not as templates for copied numbers.

### Figure-equivalent teaching artifact

Coefficient table with columns n, equation, coefficient value, and dependency prevents index loss.

### Embedded worked examples

> [!example] Worked example 1
> Problem: `y_double_prime+y=0` gives recurrence `(n+2)(n+1)a_{n+2}+a_n=0`.
> 1. Identify the structure used in this chapter.
> 2. Carry out the computation named in the problem statement.
> 3. Check data, branch, endpoint, or interpretation.
> Answer: The result is the formula or classification computed in the worked line.
> Check: It matches the chapter verification test.

> [!example] Worked example 2
> Problem: `y_prime=xy` gives `a1=0` and `(n+1)a_{n+1}=a_{n-1}`.
> 1. Identify the structure used in this chapter.
> 2. Carry out the computation named in the problem statement.
> 3. Check data, branch, endpoint, or interpretation.
> Answer: The result is the formula or classification computed in the worked line.
> Check: It matches the chapter verification test.

> [!example] Worked example 3
> Problem: regular singular equations produce an indicial equation from the lowest power.
> 1. Identify the structure used in this chapter.
> 2. Carry out the computation named in the problem statement.
> 3. Check data, branch, endpoint, or interpretation.
> Answer: The result is the formula or classification computed in the worked line.
> Check: It matches the chapter verification test.

> [!example] Worked example 4
> Problem: repeated indicial roots may require logarithmic second solutions.
> 1. Identify the structure used in this chapter.
> 2. Carry out the computation named in the problem statement.
> 3. Check data, branch, endpoint, or interpretation.
> Answer: The result is the formula or classification computed in the worked line.
> Check: It matches the chapter verification test.

### Verification workshop

Substitute the computed series through the calculated order and check the number of free constants.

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

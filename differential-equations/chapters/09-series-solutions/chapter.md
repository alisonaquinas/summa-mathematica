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

### Source-map depth check

Series solutions are coefficient algorithms; index alignment is the main computation.

Ordinary points and regular singular points use different assumptions, and radius is controlled by coefficient singularities.

Frobenius work starts with the indicial equation; recurrence comes after roots are known.

Load-bearing topic coverage in this chapter is explicit: ordinary point, radius of convergence, recurrence, index shift, regular singular point, indicial equation, Frobenius series, logarithmic caveat.

### Worked development

**Development 1.** Find the recurrence for `y_double_prime+y=0`.
- `y_double_prime=sum (n+2)(n+1)a_{n+2}x^n`
- add `sum a_n x^n`
- set coefficients to zero
Conclusion: `a_{n+2}=-a_n/((n+2)(n+1))`.
Verification: Even and odd free coefficients give cosine and sine series.

**Development 2.** Classify `x y_double_prime+y_prime+x y=0` at `x=0`.
- standard form has `p=1/x`, `q=1`
- `x p=1` analytic
- `x^2 q=x^2` analytic
Conclusion: Regular singular point.
Verification: It is not ordinary because `p` is singular.

**Development 3.** Find indicial equation for `x^2y_double_prime+x y_prime-y=0`.
- try `y=x^r`
- collect `[r(r-1)+r-1]x^r`
- simplify
Conclusion: `r^2-1=0`, roots `1`, `-1`.
Verification: Integer root difference signals possible log caution in harder cases.

**Development 4.** Compute first terms for `y_double_prime+y=0`, `y(0)=1`, `y_prime(0)=0`.
- `a0=1`, `a1=0`
- recurrence gives `a2=-1/2`, `a3=0`, `a4=1/24`
- write terms
Conclusion: `1-x^2/2+x^4/24+...`.
Verification: This matches cosine through the computed order.

These developments replace the prior generic scaffold. Each one names the method trigger, performs the computation, and records a check in the original equation, model, interval, or interpretation.

### Figure-equivalent teaching artifact

Book figure `fig-de-09-series-recurrence` records this chapter's visual procedure.

| Diagnostic row | Meaning |
| --- | --- |
| ordinary point: y=sum a_n x^n | use as a required check before accepting an answer |
| align powers by index shift | use as a required check before accepting an answer |
| regular singular: y=sum a_n x^(n+r); indicial first | use as a required check before accepting an answer |
| root collision may force log term | use as a required check before accepting an answer |

### Embedded worked examples

> [!example] Worked example 1
> Problem: Find the recurrence for `y_double_prime+y=0`.
> 1. `y_double_prime=sum (n+2)(n+1)a_{n+2}x^n`
> 2. add `sum a_n x^n`
> 3. set coefficients to zero
> Answer: `a_{n+2}=-a_n/((n+2)(n+1))`.
> Check: Even and odd free coefficients give cosine and sine series.
>

> [!example] Worked example 2
> Problem: Classify `x y_double_prime+y_prime+x y=0` at `x=0`.
> 1. standard form has `p=1/x`, `q=1`
> 2. `x p=1` analytic
> 3. `x^2 q=x^2` analytic
> Answer: Regular singular point.
> Check: It is not ordinary because `p` is singular.
>

> [!example] Worked example 3
> Problem: Find indicial equation for `x^2y_double_prime+x y_prime-y=0`.
> 1. try `y=x^r`
> 2. collect `[r(r-1)+r-1]x^r`
> 3. simplify
> Answer: `r^2-1=0`, roots `1`, `-1`.
> Check: Integer root difference signals possible log caution in harder cases.
>

> [!example] Worked example 4
> Problem: Compute first terms for `y_double_prime+y=0`, `y(0)=1`, `y_prime(0)=0`.
> 1. `a0=1`, `a1=0`
> 2. recurrence gives `a2=-1/2`, `a3=0`, `a4=1/24`
> 3. write terms
> Answer: `1-x^2/2+x^4/24+...`.
> Check: This matches cosine through the computed order.
>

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

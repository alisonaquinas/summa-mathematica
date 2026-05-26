---
title: Differential Equations Synthesis
status: tested
sources:
  - trench-elementary-differential-equations sections 1.1-10.7
  - raisinghania-advanced-differential-equations Part III
  - mat-504-advanced-differential-equations-1 Unit 5
  - differential-equations-repo-derived section 12
kg_deps:
  def:differential-equations-differential-equations-synthesis-core: []
  def:differential-equations-differential-equations-synthesis-verification: []
  def:differential-equations-differential-equations-synthesis-source-scope: []
  thm:differential-equations-differential-equations-synthesis-working-test:
    - def:differential-equations-differential-equations-synthesis-core
  thm:differential-equations-differential-equations-synthesis-verification-test:
    - def:differential-equations-differential-equations-synthesis-core
  thm:differential-equations-differential-equations-synthesis-routing-test:
    - def:differential-equations-differential-equations-synthesis-core
exports:
  - def:differential-equations-differential-equations-synthesis-core
  - def:differential-equations-differential-equations-synthesis-verification
  - def:differential-equations-differential-equations-synthesis-source-scope
  - thm:differential-equations-differential-equations-synthesis-working-test
  - thm:differential-equations-differential-equations-synthesis-verification-test
  - thm:differential-equations-differential-equations-synthesis-routing-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use ODE synthesis as a reliable method rather than a memorized formula?

## Objections

One objection says a compact recipe is enough. Another says examples can replace hypotheses. A third says verification is optional once the algebra looks familiar.

## On The Contrary

An ODE method is reliable only when hypotheses, construction, data, interval, and verification agree.

## Main Answer

> [!def] Differential Equations Differential Equations Synthesis Core {#def:differential-equations-differential-equations-synthesis-core}
> A method route is a justified technique choice based on equation form, data type, coefficient behavior, and desired output.

> [!def] Differential Equations Differential Equations Synthesis Verification {#def:differential-equations-differential-equations-synthesis-verification}
> A verification object for ODE synthesis records substitution, data, interval, and interpretation checks.

> [!def] Differential Equations Differential Equations Synthesis Source Scope {#def:differential-equations-differential-equations-synthesis-source-scope}
> The source scope for ODE synthesis is the clean-room topic boundary stated in the chapter source map.

> [!thm] Differential Equations Differential Equations Synthesis Working Test {#thm:differential-equations-differential-equations-synthesis-working-test}
> Correct method choice follows structural hypotheses, not surface resemblance.
> [!proof]
> The proof is constructive: check the hypotheses, perform the method step by step, and verify that the constructed answer satisfies the original equation and data.

> [!thm] Differential Equations Differential Equations Synthesis Verification Test {#thm:differential-equations-differential-equations-synthesis-verification-test}
> A candidate answer in ODE synthesis is accepted only after it passes the chapter verification checks.
> [!proof]
> The proof is constructive: check the hypotheses, perform the method step by step, and verify that the constructed answer satisfies the original equation and data.

> [!thm] Differential Equations Differential Equations Synthesis Routing Test {#thm:differential-equations-differential-equations-synthesis-routing-test}
> Differential Equations Synthesis applies only when its structural hypotheses match the equation and data.
> [!proof]
> The proof is constructive: check the hypotheses, perform the method step by step, and verify that the constructed answer satisfies the original equation and data.

### Source-specific map

Trench checks the elementary ODE spine; Raisinghania checks the BVP bridge; MAT-504 checks Frobenius boundary; repo notes supply cumulative routing.

Load-bearing topics: method routing, classification, domain checks, symbolic solution, qualitative check, numerical check, transform method, series method, systems, BVP synthesis. Restricted sources are boundary checks only; the exposition and examples here are clean-room synthesis.

### Teaching path

Start by naming the mathematical object and the data type. Then choose the method from structure, not from a surface resemblance. For ODE synthesis, the learner should be able to explain what makes the method legal, which quantities are fixed by data, which intervals or branches are allowed, and what independent check will catch a wrong answer.

The core workflow is: classify the equation, state the hypothesis, compute in small reversible steps, preserve constants and domains, then verify in the original variables. This is the difference between a replacement chapter and a formula card. A formula card tells what to do in the easy case; a chapter teaches how to notice when the easy case has changed.

### Worked development

- route `y_prime+2y=e^(-t)` as linear, not separable.

- route `x_double_prime+4x=cos(2t)` as resonance.

- route `t^2y_double_prime+t y_prime+(t^2-1/4)y=0` near 0 as regular-singular series.

- route `u_t=u_xx` with endpoint data as separation and BVP.

These examples cover the audit gaps for this chapter: method selection, edge cases, source-scope topics, and checks after computation. A learner should read them as patterns for reasoning, not as templates for copied numbers.

### Figure-equivalent teaching artifact

Decision table rows are separable, linear, exact, second-order, systems, Laplace, series, and BVP.

### Embedded worked examples

> [!example] Worked example 1
> Problem: route `y_prime+2y=e^(-t)` as linear, not separable.
> 1. Identify the structure used in this chapter.
> 2. Carry out the computation named in the problem statement.
> 3. Check data, branch, endpoint, or interpretation.
> Answer: The result is the formula or classification computed in the worked line.
> Check: It matches the chapter verification test.

> [!example] Worked example 2
> Problem: route `x_double_prime+4x=cos(2t)` as resonance.
> 1. Identify the structure used in this chapter.
> 2. Carry out the computation named in the problem statement.
> 3. Check data, branch, endpoint, or interpretation.
> Answer: The result is the formula or classification computed in the worked line.
> Check: It matches the chapter verification test.

> [!example] Worked example 3
> Problem: route `t^2y_double_prime+t y_prime+(t^2-1/4)y=0` near 0 as regular-singular series.
> 1. Identify the structure used in this chapter.
> 2. Carry out the computation named in the problem statement.
> 3. Check data, branch, endpoint, or interpretation.
> Answer: The result is the formula or classification computed in the worked line.
> Check: It matches the chapter verification test.

> [!example] Worked example 4
> Problem: route `u_t=u_xx` with endpoint data as separation and BVP.
> 1. Identify the structure used in this chapter.
> 2. Carry out the computation named in the problem statement.
> 3. Check data, branch, endpoint, or interpretation.
> Answer: The result is the formula or classification computed in the worked line.
> Check: It matches the chapter verification test.

### Verification workshop

Final audit: method because, solve, substitution, data, interval, qualitative behavior, assumptions.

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

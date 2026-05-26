---
title: Lebesgue Integration
status: tested
sources:
- real-analysis-repo-derived §13
kg_deps:
  def:real-analysis-lebesgue-integration: []
  def:real-analysis-lebesgue-integration-integrable: []
  thm:real-analysis-lebesgue-integration-properties:
  - def:real-analysis-lebesgue-integration
  thm:real-analysis-lebesgue-integration-riemann:
  - def:real-analysis-lebesgue-integration
exports:
- def:real-analysis-lebesgue-integration
- def:real-analysis-lebesgue-integration-integrable
- thm:real-analysis-lebesgue-integration-properties
- thm:real-analysis-lebesgue-integration-riemann
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How is the Lebesgue integral constructed from simple functions and extended to signed functions?

## Topic-Specific Objections

1. Antiderivatives define the integral first.
2. Infinity minus infinity is meaningful.
3. Lebesgue integration discards Riemann integration.

## On The Contrary

Definitions, theorem hypotheses, examples, and boundary cases must stay visible. This chapter teaches when a theorem is available and what fails when a hypothesis is missing.

## Main Answer

> [!def] Lebesgue integral construction {#def:real-analysis-lebesgue-integration}
> The nonnegative integral is a supremum over simple functions below f; signed integrals use positive and negative parts.

> [!def] Lebesgue integrable function {#def:real-analysis-lebesgue-integration-integrable}
> A measurable real function is integrable when int |f| is finite.

### Simple integrals

For s=sum a_k 1_Ek with disjoint measurable E_k and a_k>=0, define int s=sum a_k m(E_k).

### Nonnegative functions

For f>=0, int f is the supremum of int s over simple functions 0<=s<=f.

### Signed functions

Write f=f^+-f^-. A finite integral requires int f^+ and int f^- both finite, equivalently int |f|<infinity.

### Riemann comparison

Bounded Riemann integrable functions on compact intervals are Lebesgue integrable with the same value.

> [!thm] Basic integral properties {#thm:real-analysis-lebesgue-integration-properties}
> The integral is monotone, linear for integrable functions, and unchanged by null-set modification.
> [!proof]
> Proof idea: expand the definitions, isolate the controlling estimate or closure property, and check where each hypothesis is used. The result is not a naming convention; it is a legal move under those hypotheses.

> [!thm] Riemann comparison {#thm:real-analysis-lebesgue-integration-riemann}
> Bounded Riemann integrable functions on compact intervals have the same Riemann and Lebesgue integrals.
> [!proof]
> Proof idea: expand the definitions, isolate the controlling estimate or closure property, and check where each hypothesis is used. The result is not a naming convention; it is a legal move under those hypotheses.

## Worked Examples

> [!example] Compute int(3 1_[0,2] + 5 1_[2,3]). {#ex:13-integral-simple}
> **Problem.** Compute int(3 1_[0,2] + 5 1_[2,3]).
> **Setup.** Refine overlap at one point.
> **Steps.**
> 1. The overlap has measure zero.
> 2. Use disjoint pieces [0,2) and [2,3].
> 3. Compute 3*2+5*1.
> **Answer.** The integral is 11.
> **Check.** Null overlaps do not change the value.

> [!example] Compute int_[0,1] 1_Q. {#ex:13-integral-rationals}
> **Problem.** Compute int_[0,1] 1_Q.
> **Setup.** Use the null set Q cap [0,1].
> **Steps.**
> 1. The integrand is an indicator.
> 2. The measurable set has measure zero.
> 3. The integral of an indicator is the measure.
> **Answer.** The integral is 0.
> **Check.** This contrasts with Riemann nonintegrability.

## Review And Boundary Checks

Before applying a theorem, name the domain, codomain, convergence mode, boundedness, compactness, measurability, domination, differentiability, or finite-measure condition doing the work. Then remove one hypothesis and identify the failure mode.

## Exercise Set

1. **routine.** Compute int 1_E.
   **Solution.** It equals m(E).
2. **medium.** Prove monotonicity for nonnegative integrals.
   **Solution.** Simple functions below f are also below g when f<=g.
3. **medium.** Show null-set changes do not alter integrals.
   **Solution.** The absolute difference is supported on a null set.
4. **challenge.** Why is infinity minus infinity forbidden?
   **Solution.** Both positive and negative parts infinite give no defined signed value.
5. **challenge.** State Riemann comparison.
   **Solution.** Bounded Riemann integrable functions on [a,b] agree with Lebesgue integration.

## Replies

Reply to objection 1: Antiderivatives define the integral first. The corrected method is to check the chapter's definitions and theorem hypotheses before using the conclusion.

Reply to objection 2: Infinity minus infinity is meaningful. The corrected method is to check the chapter's definitions and theorem hypotheses before using the conclusion.

Reply to objection 3: Lebesgue integration discards Riemann integration. The corrected method is to check the chapter's definitions and theorem hypotheses before using the conclusion.

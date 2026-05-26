---
title: Riemann Integration
status: tested
sources:
- real-analysis-repo-derived §6
kg_deps:
  def:real-analysis-riemann-integration: []
  def:real-analysis-riemann-integration-improper: []
  thm:real-analysis-riemann-integration-criterion:
  - def:real-analysis-riemann-integration
  thm:real-analysis-riemann-integration-ftc:
  - def:real-analysis-riemann-integration
exports:
- def:real-analysis-riemann-integration
- def:real-analysis-riemann-integration-improper
- thm:real-analysis-riemann-integration-criterion
- thm:real-analysis-riemann-integration-ftc
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do Darboux sums, partition estimates, and the FTC make Riemann integration rigorous?

## Topic-Specific Objections

1. Every bounded function is integrable.
2. Refinement can move lower and upper sums either way.
3. The FTC applies without continuity hypotheses.

## On The Contrary

Definitions, theorem hypotheses, examples, and boundary cases must stay visible. This chapter teaches when a theorem is available and what fails when a hypothesis is missing.

## Main Answer

> [!def] Darboux integrability {#def:real-analysis-riemann-integration}
> A bounded f on [a,b] is integrable when the infimum of upper sums equals the supremum of lower sums.

> [!def] Improper integral {#def:real-analysis-riemann-integration-improper}
> An improper integral is a limit of proper Riemann integrals near an infinite or singular endpoint.

### Darboux sums

A partition cuts [a,b] into subintervals. Lower sums use infima and upper sums use suprema on each subinterval.

### Criterion

A bounded function is Riemann integrable exactly when some partition makes U(f,P)-L(f,P) smaller than any prescribed epsilon.

### Integrable classes

Continuous and monotone functions are integrable. The indicator of Q is not, because every interval contains rational and irrational points.

### FTC and improper integrals

FTC connects continuous integrands with antiderivatives. Infinite or singular endpoints require separate limiting definitions.

> [!thm] Darboux criterion {#thm:real-analysis-riemann-integration-criterion}
> A bounded f is integrable iff for every epsilon>0 some partition P has U(f,P)-L(f,P)<epsilon.
> [!proof]
> Proof idea: expand the definitions, isolate the controlling estimate or closure property, and check where each hypothesis is used. The result is not a naming convention; it is a legal move under those hypotheses.

> [!thm] Fundamental theorem of calculus {#thm:real-analysis-riemann-integration-ftc}
> If f is continuous and F(x)=int_a^x f(t)dt, then F'=f; antiderivatives compute definite integrals.
> [!proof]
> Proof idea: expand the definitions, isolate the controlling estimate or closure property, and check where each hypothesis is used. The result is not a naming convention; it is a legal move under those hypotheses.

## Worked Examples

> [!example] Compute int_0^1 x dx by Darboux sums. {#ex:06-riemann-x}
> **Problem.** Compute int_0^1 x dx by Darboux sums.
> **Setup.** Use equal partitions.
> **Steps.**
> 1. Lower sum is (n-1)/(2n).
> 2. Upper sum is (n+1)/(2n).
> 3. Both tend to 1/2.
> **Answer.** The integral is 1/2.
> **Check.** The upper-lower gap is 1/n.

> [!example] Show 1_Q on [0,1] is not Riemann integrable. {#ex:06-riemann-dirichlet}
> **Problem.** Show 1_Q on [0,1] is not Riemann integrable.
> **Setup.** Use density of Q and its complement.
> **Steps.**
> 1. Every subinterval has infimum 0.
> 2. Every subinterval has supremum 1.
> 3. All lower sums are 0 and all upper sums are 1.
> **Answer.** The function is not Riemann integrable.
> **Check.** Boundedness alone is insufficient.

## Review And Boundary Checks

Before applying a theorem, name the domain, codomain, convergence mode, boundedness, compactness, measurability, domination, differentiability, or finite-measure condition doing the work. Then remove one hypothesis and identify the failure mode.

## Exercise Set

1. **routine.** Integrate a constant c on [a,b].
   **Solution.** All lower and upper sums equal c(b-a).
2. **medium.** Prove refinement raises lower sums and lowers upper sums.
   **Solution.** On smaller intervals infima can only increase and suprema can only decrease.
3. **medium.** Use Darboux criterion for f(x)=x on [0,1].
   **Solution.** Equal partitions make upper-lower gap 1/n.
4. **challenge.** Explain why int_1^infty 1/x dx diverges.
   **Solution.** It equals lim_{b->infty} log b.
5. **challenge.** State FTC hypotheses for F(x)=int_a^x f.
   **Solution.** Continuity of f at x gives F'(x)=f(x).

## Replies

Reply to objection 1: Every bounded function is integrable. The corrected method is to check the chapter's definitions and theorem hypotheses before using the conclusion.

Reply to objection 2: Refinement can move lower and upper sums either way. The corrected method is to check the chapter's definitions and theorem hypotheses before using the conclusion.

Reply to objection 3: The FTC applies without continuity hypotheses. The corrected method is to check the chapter's definitions and theorem hypotheses before using the conclusion.

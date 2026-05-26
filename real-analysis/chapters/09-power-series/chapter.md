---
title: Power Series
status: tested
sources:
- real-analysis-repo-derived §9
kg_deps:
  def:real-analysis-power-series: []
  def:real-analysis-power-series-endpoints: []
  thm:real-analysis-power-series-radius:
  - def:real-analysis-power-series
  thm:real-analysis-power-series-termwise:
  - def:real-analysis-power-series
exports:
- def:real-analysis-power-series
- def:real-analysis-power-series-endpoints
- thm:real-analysis-power-series-radius
- thm:real-analysis-power-series-termwise
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do radius, endpoint behavior, and termwise operations govern power series?

## Topic-Specific Objections

1. One endpoint controls the other.
2. Uniform convergence inside the radius means uniform convergence on the whole open interval.
3. Termwise differentiation automatically includes endpoints.

## On The Contrary

Definitions, theorem hypotheses, examples, and boundary cases must stay visible. This chapter teaches when a theorem is available and what fails when a hypothesis is missing.

## Main Answer

> [!def] Power series and radius {#def:real-analysis-power-series}
> sum c_n(x-a)^n has a radius R separating absolute convergence inside from divergence outside.

> [!def] Endpoint analysis {#def:real-analysis-power-series-endpoints}
> Finite endpoints a+R and a-R must be tested as ordinary numerical series.

### Radius

A power series converges absolutely inside its radius and diverges outside; endpoints are separate numerical series.

### Compact-inside uniformity

On every closed subinterval strictly inside the radius, geometric domination gives uniform convergence.

### Termwise operations

Inside the radius, differentiation and integration term by term are valid and keep the same radius.

### Endpoint nuance

Abel-type endpoint statements require hypotheses and do not license blanket uniform endpoint claims.

> [!thm] Root-test radius {#thm:real-analysis-power-series-radius}
> 1/R=limsup |c_n|^(1/n), with standard zero and infinity conventions.
> [!proof]
> Proof idea: expand the definitions, isolate the controlling estimate or closure property, and check where each hypothesis is used. The result is not a naming convention; it is a legal move under those hypotheses.

> [!thm] Termwise operations {#thm:real-analysis-power-series-termwise}
> Inside the radius, power series may be differentiated and integrated term by term.
> [!proof]
> Proof idea: expand the definitions, isolate the controlling estimate or closure property, and check where each hypothesis is used. The result is not a naming convention; it is a legal move under those hypotheses.

## Worked Examples

> [!example] Find interval of convergence for sum x^n/n. {#ex:09-power-xovern}
> **Problem.** Find interval of convergence for sum x^n/n.
> **Setup.** Use root test and endpoints.
> **Steps.**
> 1. The radius is 1.
> 2. At x=1 the harmonic series diverges.
> 3. At x=-1 the alternating harmonic series converges.
> **Answer.** The interval is [-1,1).
> **Check.** Endpoints differ.

> [!example] Differentiate sum x^n inside (-1,1). {#ex:09-power-geometric-derivative}
> **Problem.** Differentiate sum x^n inside (-1,1).
> **Setup.** Use termwise differentiation.
> **Steps.**
> 1. sum x^n=1/(1-x).
> 2. Differentiate termwise.
> 3. The derivative is sum n x^(n-1)=1/(1-x)^2.
> **Answer.** The identity holds for |x|<1.
> **Check.** No endpoint claim is made.

## Review And Boundary Checks

Before applying a theorem, name the domain, codomain, convergence mode, boundedness, compactness, measurability, domination, differentiability, or finite-measure condition doing the work. Then remove one hypothesis and identify the failure mode.

## Exercise Set

1. **routine.** Find radius of sum n x^n.
   **Solution.** lim n^(1/n)=1, so R=1.
2. **medium.** Test endpoints for sum x^n/n^2.
   **Solution.** Both endpoints converge absolutely.
3. **medium.** Prove uniform convergence on [-r,r] for r<1.
   **Solution.** Use |x^n|<=r^n.
4. **challenge.** Show sum x^n is not uniform on (-1,1).
   **Solution.** Tails near x=1 are not uniformly small.
5. **challenge.** State safe Abel endpoint nuance.
   **Solution.** Endpoint limiting requires convergence of the endpoint series and Abel's hypotheses.

## Replies

Reply to objection 1: One endpoint controls the other. The corrected method is to check the chapter's definitions and theorem hypotheses before using the conclusion.

Reply to objection 2: Uniform convergence inside the radius means uniform convergence on the whole open interval. The corrected method is to check the chapter's definitions and theorem hypotheses before using the conclusion.

Reply to objection 3: Termwise differentiation automatically includes endpoints. The corrected method is to check the chapter's definitions and theorem hypotheses before using the conclusion.

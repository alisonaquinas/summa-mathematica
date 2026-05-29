---
title: Power Series
status: tested
sources:
- real-analysis-repo-derived §9
kg_deps:
  def:real-analysis-power-series: []
  def:real-analysis-power-series-radius-def: []
  def:real-analysis-power-series-compact: []
  def:real-analysis-power-series-abel: []
  thm:real-analysis-power-series-radius:
  - def:real-analysis-power-series
  - def:real-analysis-power-series-radius-def
  thm:real-analysis-power-series-uniform:
  - def:real-analysis-power-series
  - def:real-analysis-power-series-radius-def
  thm:real-analysis-power-series-termwise:
  - def:real-analysis-power-series
  - def:real-analysis-power-series-radius-def
  thm:real-analysis-power-series-identity:
  - def:real-analysis-power-series
  - def:real-analysis-power-series-radius-def
exports:
- def:real-analysis-power-series
- def:real-analysis-power-series-radius-def
- def:real-analysis-power-series-compact
- def:real-analysis-power-series-abel
- thm:real-analysis-power-series-radius
- thm:real-analysis-power-series-uniform
- thm:real-analysis-power-series-termwise
- thm:real-analysis-power-series-identity
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do radius, endpoint tests, and compact-subinterval uniformity control power series?

## Topic-Specific Objections

1. A power series behaves the same at endpoints as inside its radius.
2. Termwise differentiation is global up to the boundary.
3. The radius comes from checking a few values of x.

## On The Contrary

A replacement-quality chapter must show the proof route, the hypothesis ledger, the worked method, and the boundary failure. A theorem name alone is not instruction.

## Main Answer

> [!def] Power series {#def:real-analysis-power-series}
> A power series centered at a is a series sum c_n (x-a)^n.

> [!def] Radius of convergence {#def:real-analysis-power-series-radius-def}
> The radius R is the number such that the series converges for |x-a|<R and diverges for |x-a|>R, with endpoints tested separately.

> [!def] Compact-inside uniformity {#def:real-analysis-power-series-compact}
> Inside |x-a|<R, convergence is uniform on every closed subinterval |x-a|<=r<R.

> [!def] Endpoint caution {#def:real-analysis-power-series-abel}
> Endpoint convergence requires separate tests and may not preserve all interior operations.

### Radius Logic

The radius is a global threshold from asymptotic coefficient size. Root and ratio tests are tools for finding it, but neither decides endpoint behavior automatically.

### Endpoint Tests

At |x-a|=R, the power term no longer supplies geometric decay. Alternating, p-series, comparison, or divergence tests must be applied to each endpoint separately.

### Uniformity Inside

Uniform convergence is strongest on compact subintervals strictly inside the radius. This is the setting where continuity, integration, and differentiation arguments are justified cleanly.

### Analytic Meaning

Inside the radius, power series are not just convergent sums; they define functions whose coefficients are recovered from derivatives at the center.

### Proof Ladders

> [!thm] Cauchy-Hadamard radius {#thm:real-analysis-power-series-radius}
> The radius is determined by 1/R = limsup |c_n|^{1/n}, with the usual conventions.
> [!proof]
> 1. Apply the root test to |c_n(x-a)^n|.
> 2. The root limsup factors as |x-a| limsup |c_n|^{1/n}.
> 3. Convergence follows when this product is below 1 and divergence when above 1.
> 4. The equality case is exactly the endpoint boundary needing separate analysis.

> [!thm] Uniform convergence inside radius {#thm:real-analysis-power-series-uniform}
> A power series converges uniformly and absolutely on |x-a|<=r<R.
> [!proof]
> 1. Choose rho with r<rho<R.
> 2. Terms are bounded by |c_n| rho^n times (r/rho)^n after absorbing coefficients.
> 3. Equivalently use convergence at rho to majorize tails.
> 4. The M-test gives uniform convergence on the compact subinterval.

> [!thm] Termwise operations {#thm:real-analysis-power-series-termwise}
> Inside the radius, a power series may be differentiated and integrated term by term and has the same radius after differentiation.
> [!proof]
> 1. Work on an arbitrary compact subinterval inside the radius.
> 2. Show the differentiated series has the same radius by root/limsup behavior of n^{1/n}.
> 3. Use derivative interchange on that compact interval.
> 4. Since the compact interval was arbitrary, the result holds throughout the open interval.

> [!thm] Identity principle for real power series {#thm:real-analysis-power-series-identity}
> If a power series is zero on a neighborhood of its center, all coefficients are zero.
> [!proof]
> 1. Evaluate at the center to get c_0.
> 2. Differentiate term by term inside the radius.
> 3. Evaluate derivatives at the center.
> 4. Obtain c_k = f^{(k)}(a)/k! = 0 for every k.

## Worked Examples

> [!example] Find the radius of sum n x^n. {#ex:09-power-series-1}
> **Problem.** Find the radius of sum n x^n.
> **Setup.** Use the root test.
> **Steps.**
> 1. |c_n|^{1/n}=n^{1/n}.
> 2. n^{1/n}->1.
> 3. Thus R=1.
> 4. At x=1, terms n diverge; at x=-1, terms n(-1)^n do not tend to 0.
> **Answer.** Radius is 1 and both endpoints diverge.
> **Check.** Endpoint tests are separate.

> [!example] Analyze sum x^n/n. {#ex:09-power-series-2}
> **Problem.** Analyze sum x^n/n.
> **Setup.** Check interior and endpoints.
> **Steps.**
> 1. Root test gives R=1.
> 2. At x=1, sum 1/n diverges.
> 3. At x=-1, sum (-1)^n/n converges conditionally.
> 4. Uniform convergence holds on [-r,r] for r<1.
> **Answer.** Interval of convergence is [-1,1).
> **Check.** The two endpoints differ.

> [!example] Justify differentiating sum x^n/n^2 inside (-1,1). {#ex:09-power-series-3}
> **Problem.** Justify differentiating sum x^n/n^2 inside (-1,1).
> **Setup.** Use compact subintervals.
> **Steps.**
> 1. The radius is 1.
> 2. On [-r,r] with r<1, the original and differentiated series are uniformly convergent.
> 3. The differentiated series is sum x^{n-1}/n.
> 4. Derivative interchange applies on each compact subinterval.
> **Answer.** The derivative is sum_{n>=1} x^{n-1}/n for |x|<1.
> **Check.** No endpoint claim is made.

> [!example] Recover coefficients from a power series. {#ex:09-power-series-4}
> **Problem.** Recover coefficients from a power series.
> **Setup.** Differentiate at the center.
> **Steps.**
> 1. If f(x)=sum c_n x^n near 0, then f(0)=c_0.
> 2. Termwise differentiation gives f'(0)=c_1.
> 3. Repeating gives f^{(k)}(0)=k! c_k.
> 4. Thus c_k=f^{(k)}(0)/k!.
> **Answer.** Coefficients are uniquely determined.
> **Check.** This uses interior termwise differentiation.

## Theorem Selection And Boundary Checks

Before applying a theorem, record the object, domain, convergence mode, size bound, and target conclusion. Then remove one hypothesis and name the standard failure mode. If the failure mode matches the problem, the theorem has not been earned.

## Exercise Set

1. **routine.** Find the radius of sum x^n/n^3.
   **Solution.** Root test gives R=1.
2. **routine.** Test endpoints of sum x^n/n^3.
   **Solution.** At x=1 absolutely converges; at x=-1 absolutely converges.
3. **medium.** Find the radius of sum n! x^n.
   **Solution.** Root or ratio test gives R=0.
4. **medium.** Prove uniform convergence of a power series on [-r,r] with r<R.
   **Solution.** Choose rho with r<rho<R and use comparison with a convergent numerical series.
5. **medium.** Explain why endpoint convergence does not imply endpoint differentiability.
   **Solution.** Termwise derivative may diverge at the endpoint even if the original series converges.
6. **challenge.** Show differentiated power series has same radius.
   **Solution.** Use limsup |n c_n|^{1/n}=limsup |c_n|^{1/n} since n^{1/n}->1.
7. **challenge.** Use Abel-style caution on sum x^n/n at x=-1.
   **Solution.** The endpoint sum converges, but uniform behavior up to x=1 fails.
8. **challenge.** Prove uniqueness of power-series coefficients.
   **Solution.** Differentiate k times and evaluate at the center.

## Replies

Reply to objection 1: A power series behaves the same at endpoints as inside its radius. The correction is to use the exact definition, verify the load-bearing hypotheses, and test the standard boundary counterexample before drawing the conclusion.

Reply to objection 2: Termwise differentiation is global up to the boundary. The correction is to use the exact definition, verify the load-bearing hypotheses, and test the standard boundary counterexample before drawing the conclusion.

Reply to objection 3: The radius comes from checking a few values of x. The correction is to use the exact definition, verify the load-bearing hypotheses, and test the standard boundary counterexample before drawing the conclusion.

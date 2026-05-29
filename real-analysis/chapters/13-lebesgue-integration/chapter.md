---
title: Lebesgue Integration
status: tested
sources:
- real-analysis-repo-derived §13
kg_deps:
  def:real-analysis-lebesgue-integration: []
  def:real-analysis-lebesgue-integration-nonnegative: []
  def:real-analysis-lebesgue-integration-signed: []
  def:real-analysis-lebesgue-integration-ae: []
  thm:real-analysis-lebesgue-integration-properties:
  - def:real-analysis-lebesgue-integration
  - def:real-analysis-lebesgue-integration-nonnegative
  thm:real-analysis-lebesgue-integration-mct-preview:
  - def:real-analysis-lebesgue-integration
  - def:real-analysis-lebesgue-integration-nonnegative
  thm:real-analysis-lebesgue-integration-riemann:
  - def:real-analysis-lebesgue-integration
  - def:real-analysis-lebesgue-integration-nonnegative
  thm:real-analysis-lebesgue-integration-comparison:
  - def:real-analysis-lebesgue-integration
  - def:real-analysis-lebesgue-integration-nonnegative
exports:
- def:real-analysis-lebesgue-integration
- def:real-analysis-lebesgue-integration-nonnegative
- def:real-analysis-lebesgue-integration-signed
- def:real-analysis-lebesgue-integration-ae
- thm:real-analysis-lebesgue-integration-properties
- thm:real-analysis-lebesgue-integration-mct-preview
- thm:real-analysis-lebesgue-integration-riemann
- thm:real-analysis-lebesgue-integration-comparison
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How is the Lebesgue integral constructed from simple functions and extended to signed functions?

## Topic-Specific Objections

1. The Lebesgue integral is just a Riemann integral with different notation.
2. Nonnegative integrals must always be finite.
3. For signed functions, positive and negative infinite parts can cancel safely.

## On The Contrary

A replacement-quality chapter must show the proof route, the hypothesis ledger, the worked method, and the boundary failure. A theorem name alone is not instruction.

## Main Answer

> [!def] Simple integral {#def:real-analysis-lebesgue-integration}
> For a nonnegative simple function s=sum a_k 1_{E_k}, int s dmu = sum a_k mu(E_k), using a measurable disjoint representation.

> [!def] Nonnegative integral {#def:real-analysis-lebesgue-integration-nonnegative}
> For f>=0 measurable, int f dmu is the supremum of int s dmu over nonnegative simple s <= f.

> [!def] Integrable signed function {#def:real-analysis-lebesgue-integration-signed}
> A real-valued measurable f is integrable when int f^+ and int f^- are both finite, equivalently int |f| < infinity.

> [!def] Null-set invariance {#def:real-analysis-lebesgue-integration-ae}
> Lebesgue integrals do not change when an integrable function is modified on a null set.

### Simple Integrals

The construction starts with simple functions because their integrals are weighted sums of measures. A disjoint representation avoids double counting and makes additivity transparent.

### Nonnegative Integrals

For f>=0, integrate by taking the supremum of all simple functions below f. The value may be infinity. This is a feature, not a defect, because it lets convergence theorems handle extended limits.

### Signed Functions

A signed integral is defined only when the positive and negative parts are both finite. Infinite cancellation is forbidden; infinity minus infinity is not a number.

### Comparison With Riemann

Lebesgue integration extends Riemann integration on bounded Riemann integrable functions. It also integrates functions such as 1_Q on [0,1], whose nonzero set is null.

### Proof Ladders

> [!thm] Basic integral properties {#thm:real-analysis-lebesgue-integration-properties}
> Lebesgue integration is monotone, additive where defined, homogeneous, and insensitive to null-set changes.
> [!proof]
> 1. For simple functions the statements reduce to finite sums over measurable sets.
> 2. For nonnegative functions use simple approximants and suprema.
> 3. For signed integrable functions apply the nonnegative theory to positive and negative parts.
> 4. Null-set changes have zero contribution because indicators of null sets integrate to zero.

> [!thm] Monotone convergence construction {#thm:real-analysis-lebesgue-integration-mct-preview}
> If 0 <= f_n increases to f, then int f_n increases to int f.
> [!proof]
> 1. Every simple s <= f is eventually approximated from below on large finite-measure pieces by some f_n.
> 2. Monotonicity gives lim int f_n <= int f.
> 3. The approximation argument gives the reverse inequality.
> 4. This theorem validates the supremum-based construction.

> [!thm] Riemann comparison {#thm:real-analysis-lebesgue-integration-riemann}
> A bounded Riemann integrable function on [a,b] is Lebesgue integrable and the two integrals agree.
> [!proof]
> 1. Approximate the Riemann function above and below by step functions from partitions.
> 2. View those step functions as simple functions.
> 3. Darboux gaps can be made arbitrarily small.
> 4. The Lebesgue integral is squeezed to the same value.

> [!thm] Comparison test {#thm:real-analysis-lebesgue-integration-comparison}
> If |f| <= g almost everywhere and g is integrable, then f is integrable and |int f| <= int g.
> [!proof]
> 1. Use |f| <= g and monotonicity for nonnegative integrals.
> 2. Finite int g gives finite int |f|.
> 3. Signed integrability follows.
> 4. Triangle inequality for the integral gives the bound.

## Worked Examples

> [!example] Integrate s=3 1_A + 2 1_B for disjoint measurable A,B. {#ex:13-lebesgue-integration-1}
> **Problem.** Integrate s=3 1_A + 2 1_B for disjoint measurable A,B.
> **Setup.** Use the simple integral definition.
> **Steps.**
> 1. Assume mu(A)=4 and mu(B)=5.
> 2. The integral is 3 mu(A)+2 mu(B).
> 3. Compute 12+10.
> 4. No limiting process is needed.
> **Answer.** int s dmu = 22.
> **Check.** Disjoint measurable pieces are the unit of computation.

> [!example] Compute the Lebesgue integral of 1_Q on [0,1]. {#ex:13-lebesgue-integration-2}
> **Problem.** Compute the Lebesgue integral of 1_Q on [0,1].
> **Setup.** Use null-set invariance.
> **Steps.**
> 1. Q cap [0,1] is countable, hence null.
> 2. 1_Q is zero outside this null set.
> 3. It equals 0 almost everywhere.
> 4. The integral of a null-supported bounded function is 0.
> **Answer.** The integral is 0.
> **Check.** This contrasts with Riemann nonintegrability.

> [!example] Show int_0^1 x dx = 1/2 using simple approximants. {#ex:13-lebesgue-integration-3}
> **Problem.** Show int_0^1 x dx = 1/2 using simple approximants.
> **Setup.** Use dyadic lower sums.
> **Steps.**
> 1. Let s_n=2^{-n} floor(2^n x).
> 2. Then s_n increases to x.
> 3. Each int s_n is a finite dyadic sum.
> 4. The sums converge to 1/2.
> **Answer.** The Lebesgue integral agrees with the Riemann value.
> **Check.** Simple approximation replaces partition sums.

> [!example] Diagnose f(x)=1/x on (0,1). {#ex:13-lebesgue-integration-4}
> **Problem.** Diagnose f(x)=1/x on (0,1).
> **Setup.** Use nonnegative integral and improper comparison.
> **Steps.**
> 1. f is nonnegative measurable.
> 2. int_epsilon^1 1/x dx = -log epsilon.
> 3. The values diverge as epsilon -> 0.
> 4. Thus the nonnegative Lebesgue integral is infinity.
> **Answer.** 1/x is not integrable on (0,1).
> **Check.** Nonnegative integrals may be infinite.

## Theorem Selection And Boundary Checks

Before applying a theorem, record the object, domain, convergence mode, size bound, and target conclusion. Then remove one hypothesis and name the standard failure mode. If the failure mode matches the problem, the theorem has not been earned.

## Exercise Set

1. **routine.** Integrate a 1_E for measurable E.
   **Solution.** The integral is a mu(E) when a>=0, and for signed constants use positive/negative parts.
2. **routine.** Show int 0 dmu = 0.
   **Solution.** The zero simple function has weighted sum 0.
3. **medium.** Prove monotonicity of the nonnegative integral.
   **Solution.** Every simple function below f is also below g when f<=g.
4. **medium.** Explain why signed integrability forbids infinity minus infinity.
   **Solution.** Both positive and negative parts must have finite integrals.
5. **medium.** Show changing f on a null set does not change int f.
   **Solution.** The difference is supported on a null set and integrates to 0.
6. **challenge.** Prove the comparison test for integrability.
   **Solution.** Use |f|<=g, monotonicity, and finiteness of int g.
7. **challenge.** Show bounded Riemann integrable functions have matching Lebesgue integrals.
   **Solution.** Squeeze by partition step functions with arbitrarily small Darboux gap.
8. **challenge.** Build the nonnegative integral from simple approximants.
   **Solution.** Define it as a supremum and verify monotonicity and homogeneity.

## Replies

Reply to objection 1: The Lebesgue integral is just a Riemann integral with different notation. The correction is to use the exact definition, verify the load-bearing hypotheses, and test the standard boundary counterexample before drawing the conclusion.

Reply to objection 2: Nonnegative integrals must always be finite. The correction is to use the exact definition, verify the load-bearing hypotheses, and test the standard boundary counterexample before drawing the conclusion.

Reply to objection 3: For signed functions, positive and negative infinite parts can cancel safely. The correction is to use the exact definition, verify the load-bearing hypotheses, and test the standard boundary counterexample before drawing the conclusion.

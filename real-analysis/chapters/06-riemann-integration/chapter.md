---
title: Riemann Integration
status: tested
sources:
- real-analysis-repo-derived §6
kg_deps:
  def:real-analysis-riemann-integration: []
  def:real-analysis-riemann-integration-integrable: []
  def:real-analysis-riemann-integration-refinement: []
  def:real-analysis-riemann-integration-improper: []
  thm:real-analysis-riemann-integration-criterion:
  - def:real-analysis-riemann-integration
  - def:real-analysis-riemann-integration-integrable
  thm:real-analysis-riemann-integration-continuous:
  - def:real-analysis-riemann-integration
  - def:real-analysis-riemann-integration-integrable
  thm:real-analysis-riemann-integration-ftc:
  - def:real-analysis-riemann-integration
  - def:real-analysis-riemann-integration-integrable
  thm:real-analysis-riemann-integration-discontinuity:
  - def:real-analysis-riemann-integration
  - def:real-analysis-riemann-integration-integrable
exports:
- def:real-analysis-riemann-integration
- def:real-analysis-riemann-integration-integrable
- def:real-analysis-riemann-integration-refinement
- def:real-analysis-riemann-integration-improper
- thm:real-analysis-riemann-integration-criterion
- thm:real-analysis-riemann-integration-continuous
- thm:real-analysis-riemann-integration-ftc
- thm:real-analysis-riemann-integration-discontinuity
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do Darboux sums, partitions, and discontinuities decide Riemann integrability?

## Topic-Specific Objections

1. Any bounded function has a Riemann integral.
2. Refining a partition changes the integral value arbitrarily.
3. The fundamental theorem needs no continuity hypothesis.

## On The Contrary

A replacement-quality chapter must show the proof route, the hypothesis ledger, the worked method, and the boundary failure. A theorem name alone is not instruction.

## Main Answer

> [!def] Darboux sums {#def:real-analysis-riemann-integration}
> For a bounded f on [a,b], lower and upper sums use infima and suprema of f on partition subintervals.

> [!def] Riemann integrability {#def:real-analysis-riemann-integration-integrable}
> f is Riemann integrable when the supremum of lower sums equals the infimum of upper sums.

> [!def] Partition refinement {#def:real-analysis-riemann-integration-refinement}
> A refinement adds partition points and can only raise lower sums and lower upper sums.

> [!def] Improper integral {#def:real-analysis-riemann-integration-improper}
> An improper integral is a limit of proper integrals over truncated intervals or domains avoiding singular endpoints.

### Darboux Setup

Riemann integration measures whether upper and lower step-function approximations can be forced together. The partition is the proof object; the integral is the common value left after all refinements.

### Refinement Technique

Adding partition points improves information monotonically: lower sums rise, upper sums fall. Common refinements let separate lower and upper estimates be compared on one partition.

### Integrable Classes

Continuous functions are integrable because compact-domain continuity is uniform. Monotone functions are integrable because only finitely many jumps can carry large total oscillation at a fixed tolerance.

### FTC And Improper Boundaries

The fundamental theorem links accumulation and differentiation under continuity hypotheses. Improper integrals are different objects: they are limits and must be tested for convergence.

### Proof Ladders

> [!thm] Darboux criterion {#thm:real-analysis-riemann-integration-criterion}
> A bounded function is Riemann integrable iff for every epsilon > 0 some partition has U(f,P)-L(f,P)<epsilon.
> [!proof]
> 1. If upper and lower integrals agree, choose lower and upper sums within epsilon/2 of the common value.
> 2. Use a common refinement so both estimates hold on one partition.
> 3. Conversely, small gaps force the upper integral minus lower integral to be at most epsilon.
> 4. Let epsilon tend to 0.

> [!thm] Continuous functions are integrable {#thm:real-analysis-riemann-integration-continuous}
> Every continuous function on a compact interval is Riemann integrable.
> [!proof]
> 1. Heine-Cantor gives uniform continuity.
> 2. Choose a partition with mesh small enough for oscillation below epsilon/(b-a).
> 3. Then each subinterval contributes small oscillation times length.
> 4. The total upper-lower gap is below epsilon.

> [!thm] Fundamental theorem of calculus {#thm:real-analysis-riemann-integration-ftc}
> If f is continuous and F(x)=int_a^x f, then F'=f; if F'=f with continuous f, then int_a^b f=F(b)-F(a).
> [!proof]
> 1. For F'=f, squeeze the average value of f over [x,x+h] using continuity at x.
> 2. For evaluation, apply MVT to F on each partition interval.
> 3. Riemann sums of f times subinterval lengths telescope to F(b)-F(a).
> 4. Continuity controls the limit.

> [!thm] Discontinuity criterion preview {#thm:real-analysis-riemann-integration-discontinuity}
> A bounded function with too many persistent oscillations, such as 1_Q on [0,1], is not Riemann integrable.
> [!proof]
> 1. Every interval contains rational and irrational points.
> 2. Thus each subinterval has infimum 0 and supremum 1.
> 3. Lower sums are always 0 and upper sums are always 1.
> 4. The Darboux gap never shrinks.

## Worked Examples

> [!example] Compute the Riemann integral of f(x)=x on [0,1]. {#ex:06-riemann-integration-1}
> **Problem.** Compute the Riemann integral of f(x)=x on [0,1].
> **Setup.** Use uniform partitions.
> **Steps.**
> 1. For P_n with subintervals of length 1/n, lower sum is sum_{k=0}^{n-1} k/n * 1/n.
> 2. Upper sum is sum_{k=1}^{n} k/n * 1/n.
> 3. The gap is 1/n.
> 4. Both sums converge to 1/2.
> **Answer.** The integral is 1/2.
> **Check.** Upper and lower sums squeeze the value.

> [!example] Show 1_Q on [0,1] is not Riemann integrable. {#ex:06-riemann-integration-2}
> **Problem.** Show 1_Q on [0,1] is not Riemann integrable.
> **Setup.** Use density of Q and its complement.
> **Steps.**
> 1. Every subinterval contains rationals and irrationals.
> 2. The infimum on every subinterval is 0.
> 3. The supremum on every subinterval is 1.
> 4. Thus L=0 and U=1 for every partition.
> **Answer.** The Darboux criterion fails.
> **Check.** Boundedness alone is not enough.

> [!example] Prove a step function is integrable. {#ex:06-riemann-integration-3}
> **Problem.** Prove a step function is integrable.
> **Setup.** Choose partition points at jumps.
> **Steps.**
> 1. Put every jump point into the partition.
> 2. On each open subinterval the function is constant.
> 3. Only zero-length partition boundaries remain.
> 4. Upper and lower sums agree.
> **Answer.** Step functions are Riemann integrable.
> **Check.** The partition must respect the jump set.

> [!example] Test the improper integral int_1^infty 1/x^p dx. {#ex:06-riemann-integration-4}
> **Problem.** Test the improper integral int_1^infty 1/x^p dx.
> **Setup.** Compute truncated integrals.
> **Steps.**
> 1. For p != 1, int_1^R x^{-p} dx = (R^{1-p}-1)/(1-p).
> 2. As R -> infinity, this converges exactly when p>1.
> 3. For p=1, the truncated integral is log R.
> 4. log R diverges.
> **Answer.** The improper integral converges iff p>1.
> **Check.** Improper convergence is a limit question.

## Theorem Selection And Boundary Checks

Before applying a theorem, record the object, domain, convergence mode, size bound, and target conclusion. Then remove one hypothesis and name the standard failure mode. If the failure mode matches the problem, the theorem has not been earned.

## Exercise Set

1. **routine.** Compute lower and upper sums for f(x)=c on [a,b].
   **Solution.** Both sums equal c(b-a) for every partition.
2. **routine.** Prove refining a partition raises lower sums.
   **Solution.** Infimum on a smaller interval is at least the infimum on the larger interval.
3. **medium.** Use Darboux criterion to prove x^2 is integrable on [0,1].
   **Solution.** Uniform continuity gives small oscillation on sufficiently fine partitions.
4. **medium.** Show changing a Riemann integrable function at one point does not change the integral.
   **Solution.** Isolate the point in a tiny interval; outside it the sums match.
5. **medium.** State the two parts of the FTC with hypotheses.
   **Solution.** Use continuity of f for the accumulation derivative and existence of an antiderivative for evaluation.
6. **challenge.** Prove every monotone function on [a,b] is Riemann integrable.
   **Solution.** Use partitions with small mesh and telescope oscillation bounds by total variation.
7. **challenge.** Give an improper integral whose integrand tends to 0 but integral diverges.
   **Solution.** int_1^infty 1/x dx diverges.
8. **challenge.** Explain how the Lebesgue criterion reframes Riemann integrability.
   **Solution.** A bounded function on [a,b] is Riemann integrable iff its discontinuity set has measure zero.

## Replies

Reply to objection 1: Any bounded function has a Riemann integral. The correction is to use the exact definition, verify the load-bearing hypotheses, and test the standard boundary counterexample before drawing the conclusion.

Reply to objection 2: Refining a partition changes the integral value arbitrarily. The correction is to use the exact definition, verify the load-bearing hypotheses, and test the standard boundary counterexample before drawing the conclusion.

Reply to objection 3: The fundamental theorem needs no continuity hypothesis. The correction is to use the exact definition, verify the load-bearing hypotheses, and test the standard boundary counterexample before drawing the conclusion.

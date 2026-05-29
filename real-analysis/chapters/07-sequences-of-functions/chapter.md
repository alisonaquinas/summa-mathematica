---
title: Sequences Of Functions
status: tested
sources:
- real-analysis-repo-derived §7
kg_deps:
  def:real-analysis-sequences-of-functions: []
  def:real-analysis-sequences-of-functions-uniform: []
  def:real-analysis-sequences-of-functions-cauchy: []
  def:real-analysis-sequences-of-functions-preservation: []
  thm:real-analysis-sequences-of-functions-uniform-limit:
  - def:real-analysis-sequences-of-functions
  - def:real-analysis-sequences-of-functions-uniform
  thm:real-analysis-sequences-of-functions-cauchy:
  - def:real-analysis-sequences-of-functions
  - def:real-analysis-sequences-of-functions-uniform
  thm:real-analysis-sequences-of-functions-bounded:
  - def:real-analysis-sequences-of-functions
  - def:real-analysis-sequences-of-functions-uniform
  thm:real-analysis-sequences-of-functions-integral:
  - def:real-analysis-sequences-of-functions
  - def:real-analysis-sequences-of-functions-uniform
exports:
- def:real-analysis-sequences-of-functions
- def:real-analysis-sequences-of-functions-uniform
- def:real-analysis-sequences-of-functions-cauchy
- def:real-analysis-sequences-of-functions-preservation
- thm:real-analysis-sequences-of-functions-uniform-limit
- thm:real-analysis-sequences-of-functions-cauchy
- thm:real-analysis-sequences-of-functions-bounded
- thm:real-analysis-sequences-of-functions-integral
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

Which properties survive limits of functions, and which convergence mode is needed?

## Topic-Specific Objections

1. Pointwise convergence is enough to preserve continuity.
2. Uniform convergence can be checked at one point.
3. If every f_n is bounded then the limit is uniformly bounded.

## On The Contrary

A replacement-quality chapter must show the proof route, the hypothesis ledger, the worked method, and the boundary failure. A theorem name alone is not instruction.

## Main Answer

> [!def] Pointwise convergence {#def:real-analysis-sequences-of-functions}
> f_n -> f pointwise on E when f_n(x) -> f(x) for each fixed x in E.

> [!def] Uniform convergence {#def:real-analysis-sequences-of-functions-uniform}
> f_n -> f uniformly on E when sup_{x in E}|f_n(x)-f(x)| -> 0.

> [!def] Uniform Cauchy criterion {#def:real-analysis-sequences-of-functions-cauchy}
> A sequence is uniformly Cauchy when sup_x |f_n(x)-f_m(x)| becomes small for all large m,n.

> [!def] Preservation question {#def:real-analysis-sequences-of-functions-preservation}
> A preservation theorem asks which hypotheses let continuity, boundedness, integrability, or differentiability pass to a limit.

### Pointwise Versus Uniform

Pointwise convergence fixes x first and then sends n to infinity. Uniform convergence chooses one N that works for all x. Most preservation theorems require the second order of quantifiers.

### Supremum Norm

Uniform estimates are sup-norm estimates. Instead of chasing each x separately, compute or bound sup_x |f_n-f|. Domain choice can change this supremum.

### Preservation Theorems

Continuity, boundedness, and Riemann integrability pass under uniform convergence with suitable hypotheses. Differentiability usually does not; derivatives need separate control.

### Failure Patterns

Classic failures concentrate error in moving regions or near boundary points. These examples teach the difference between pointwise small and uniformly small.

### Proof Ladders

> [!thm] Uniform limit theorem {#thm:real-analysis-sequences-of-functions-uniform-limit}
> The uniform limit of continuous functions is continuous.
> [!proof]
> 1. Fix a point a and epsilon.
> 2. Use uniform convergence to put f_n within epsilon/3 of f everywhere.
> 3. Use continuity of one chosen f_n near a for the middle epsilon/3.
> 4. Apply the triangle inequality to f(x)-f(a).

> [!thm] Uniform Cauchy criterion {#thm:real-analysis-sequences-of-functions-cauchy}
> For real-valued functions, uniform convergence is equivalent to being uniformly Cauchy.
> [!proof]
> 1. Uniform convergence gives uniform Cauchy by the triangle inequality through f.
> 2. Uniform Cauchy gives pointwise Cauchy at every x.
> 3. Completeness of R gives a pointwise limit f.
> 4. Let m tend to infinity in the uniform Cauchy estimate to get uniform convergence to f.

> [!thm] Uniform boundedness of tails {#thm:real-analysis-sequences-of-functions-bounded}
> If f_n -> f uniformly and some tail is uniformly bounded, then f is bounded.
> [!proof]
> 1. Choose N with sup |f_N-f| < 1.
> 2. If |f_N| <= M, then |f| <= M+1.
> 3. The bound is global because convergence is uniform.
> 4. Finite initial functions do not control the limit unless a tail does.

> [!thm] Riemann integral passage {#thm:real-analysis-sequences-of-functions-integral}
> Uniform limits of Riemann integrable functions on [a,b] are Riemann integrable, and integrals pass to the limit.
> [!proof]
> 1. Approximate f by f_N uniformly.
> 2. Use integrability of f_N to choose a partition with small Darboux gap.
> 3. Uniform closeness controls the upper-lower gap for f.
> 4. Integral differences are bounded by interval length times sup norm.

## Worked Examples

> [!example] Analyze f_n(x)=x^n on [0,1]. {#ex:07-sequences-of-functions-1}
> **Problem.** Analyze f_n(x)=x^n on [0,1].
> **Setup.** Compute pointwise limit and test uniformity.
> **Steps.**
> 1. For 0 <= x < 1, x^n -> 0.
> 2. At x=1, x^n=1.
> 3. The pointwise limit is discontinuous.
> 4. A uniform limit of continuous functions would be continuous.
> **Answer.** Convergence is pointwise but not uniform on [0,1].
> **Check.** The endpoint carries the failure.

> [!example] Show f_n(x)=x/n converges uniformly on [0,1]. {#ex:07-sequences-of-functions-2}
> **Problem.** Show f_n(x)=x/n converges uniformly on [0,1].
> **Setup.** Use the supremum norm.
> **Steps.**
> 1. The pointwise limit is 0.
> 2. sup_{x in [0,1]} |x/n| = 1/n.
> 3. Since 1/n -> 0, convergence is uniform.
> **Answer.** f_n -> 0 uniformly.
> **Check.** A single bound works for all x.

> [!example] Compare x^n on [0,a] with a<1. {#ex:07-sequences-of-functions-3}
> **Problem.** Compare x^n on [0,a] with a<1.
> **Setup.** Domain changes the result.
> **Steps.**
> 1. sup_{x in [0,a]} x^n = a^n.
> 2. Because 0 <= a < 1, a^n -> 0.
> 3. Thus convergence to 0 is uniform on [0,a].
> **Answer.** Uniform convergence holds on compact subintervals away from 1.
> **Check.** Uniformity depends on domain.

> [!example] Use uniform convergence to pass integrals for x/n. {#ex:07-sequences-of-functions-4}
> **Problem.** Use uniform convergence to pass integrals for x/n.
> **Setup.** Bound integral error by sup norm.
> **Steps.**
> 1. The limit is 0.
> 2. sup |x/n| = 1/n.
> 3. |int_0^1 x/n dx - 0| <= 1/n.
> 4. The integral also equals 1/(2n).
> **Answer.** The integrals converge to the integral of the limit.
> **Check.** The estimate is theorem-level, not accident-level.

## Theorem Selection And Boundary Checks

Before applying a theorem, record the object, domain, convergence mode, size bound, and target conclusion. Then remove one hypothesis and name the standard failure mode. If the failure mode matches the problem, the theorem has not been earned.

## Exercise Set

1. **routine.** State the quantifier difference between pointwise and uniform convergence.
   **Solution.** Pointwise lets N depend on x; uniform uses one N for all x.
2. **routine.** Prove constant functions f_n=1/n converge uniformly to 0.
   **Solution.** The sup norm equals 1/n.
3. **medium.** Show f_n(x)=x^n is uniform on [0,1/2].
   **Solution.** The sup norm is (1/2)^n.
4. **medium.** Prove the uniform limit theorem for continuity.
   **Solution.** Use epsilon/3 with uniform convergence and continuity of one f_N.
5. **medium.** Give a pointwise bounded sequence whose pointwise limit is unbounded on (0,1).
   **Solution.** Use f_n(x)=min(n,1/x); each f_n is bounded, limit is 1/x.
6. **challenge.** Prove the uniform Cauchy criterion.
   **Solution.** Use completeness of R pointwise, then pass m -> infinity in the uniform estimate.
7. **challenge.** Show uniform convergence preserves Riemann integrability.
   **Solution.** Transfer Darboux partitions from one approximating f_N and control oscillation by sup norm.
8. **challenge.** Explain why differentiability is not preserved by uniform convergence.
   **Solution.** Functions sqrt(x^2+1/n) converge uniformly to |x|, not differentiable at 0.

## Replies

Reply to objection 1: Pointwise convergence is enough to preserve continuity. The correction is to use the exact definition, verify the load-bearing hypotheses, and test the standard boundary counterexample before drawing the conclusion.

Reply to objection 2: Uniform convergence can be checked at one point. The correction is to use the exact definition, verify the load-bearing hypotheses, and test the standard boundary counterexample before drawing the conclusion.

Reply to objection 3: If every f_n is bounded then the limit is uniformly bounded. The correction is to use the exact definition, verify the load-bearing hypotheses, and test the standard boundary counterexample before drawing the conclusion.

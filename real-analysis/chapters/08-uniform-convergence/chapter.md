---
title: Uniform Convergence
status: tested
sources:
- real-analysis-repo-derived §8
kg_deps:
  def:real-analysis-uniform-convergence: []
  def:real-analysis-uniform-convergence-mtest-def: []
  def:real-analysis-uniform-convergence-interchange: []
  def:real-analysis-uniform-convergence-derivative: []
  thm:real-analysis-uniform-convergence-mtest:
  - def:real-analysis-uniform-convergence
  - def:real-analysis-uniform-convergence-mtest-def
  thm:real-analysis-uniform-convergence-continuity:
  - def:real-analysis-uniform-convergence
  - def:real-analysis-uniform-convergence-mtest-def
  thm:real-analysis-uniform-convergence-integral:
  - def:real-analysis-uniform-convergence
  - def:real-analysis-uniform-convergence-mtest-def
  thm:real-analysis-uniform-convergence-derivative:
  - def:real-analysis-uniform-convergence
  - def:real-analysis-uniform-convergence-mtest-def
exports:
- def:real-analysis-uniform-convergence
- def:real-analysis-uniform-convergence-mtest-def
- def:real-analysis-uniform-convergence-interchange
- def:real-analysis-uniform-convergence-derivative
- thm:real-analysis-uniform-convergence-mtest
- thm:real-analysis-uniform-convergence-continuity
- thm:real-analysis-uniform-convergence-integral
- thm:real-analysis-uniform-convergence-derivative
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do uniform series tests justify exchanging limits with continuity, integration, and differentiation?

## Topic-Specific Objections

1. A convergent numerical series at each x gives a uniformly convergent function series.
2. Derivative limits can always be exchanged term by term.
3. The M-test only checks pointwise convergence.

## On The Contrary

A replacement-quality chapter must show the proof route, the hypothesis ledger, the worked method, and the boundary failure. A theorem name alone is not instruction.

## Main Answer

> [!def] Uniform series convergence {#def:real-analysis-uniform-convergence}
> A series of functions sum u_n converges uniformly when its partial sums converge uniformly.

> [!def] Weierstrass majorant {#def:real-analysis-uniform-convergence-mtest-def}
> A numerical series sum M_n majorizes sum u_n on E when |u_n(x)| <= M_n for every x in E.

> [!def] Interchange theorem {#def:real-analysis-uniform-convergence-interchange}
> An interchange theorem specifies when a limit may pass through a continuous operation, integral, or derivative.

> [!def] Derivative interchange setup {#def:real-analysis-uniform-convergence-derivative}
> Derivative interchange requires convergence at a base point plus uniform convergence of derivatives, not merely uniform convergence of functions.

### Series Viewpoint

Function series are sequences of partial sums. Uniform convergence asks whether all tails are small at once across the whole domain.

### M-Test

The M-test converts a function problem into a numerical series problem. Its strength is also its limitation: it proves uniform absolute convergence but may fail when cancellation is essential.

### Interchange With Integrals

For bounded intervals, uniform convergence gives direct control over integral errors. The estimate is explicit: the error is at most length times sup-norm tail.

### Interchange With Derivatives

Derivative interchange is stricter. Uniform convergence of f_n alone can lead to a nondifferentiable limit. Uniform convergence of derivatives plus one base-point convergence repairs the argument.

### Proof Ladders

> [!thm] Weierstrass M-test {#thm:real-analysis-uniform-convergence-mtest}
> If |u_n(x)| <= M_n on E and sum M_n converges, then sum u_n converges uniformly and absolutely.
> [!proof]
> 1. Use convergence of sum M_n to make numerical tails small.
> 2. For every x, the function tail is bounded by the numerical tail.
> 3. The bound is independent of x.
> 4. The uniform Cauchy criterion gives uniform convergence.

> [!thm] Continuity interchange {#thm:real-analysis-uniform-convergence-continuity}
> A uniformly convergent series of continuous functions has a continuous sum.
> [!proof]
> 1. Partial sums are continuous.
> 2. Uniform convergence gives a uniform limit of continuous functions.
> 3. Apply the uniform limit theorem.
> 4. No pointwise-only argument is enough.

> [!thm] Integral interchange {#thm:real-analysis-uniform-convergence-integral}
> Uniform convergence of Riemann integrable functions on [a,b] permits integrating the limit term by term.
> [!proof]
> 1. Control the integral of the tail by (b-a) times the sup norm of the tail.
> 2. Uniform convergence makes that sup norm small.
> 3. Finite partial sums integrate term by term.
> 4. Pass the estimate to the limit.

> [!thm] Derivative interchange theorem {#thm:real-analysis-uniform-convergence-derivative}
> If f_n(a) converges at one point and f_n' converges uniformly on an interval, then f_n converges uniformly to a differentiable f with f'=lim f_n'.
> [!proof]
> 1. Use MVT to show f_n are uniformly Cauchy from derivative tails and one base point.
> 2. Uniform convergence gives a candidate f.
> 3. Integrate or apply difference quotients to the uniform derivative limit.
> 4. Conclude differentiability and identify f'.

## Worked Examples

> [!example] Apply the M-test to sum x^n/n^2 on [-1,1]. {#ex:08-uniform-convergence-1}
> **Problem.** Apply the M-test to sum x^n/n^2 on [-1,1].
> **Setup.** Use |x^n/n^2| <= 1/n^2.
> **Steps.**
> 1. The numerical series sum 1/n^2 converges.
> 2. The bound holds for every x in [-1,1].
> 3. M-test gives uniform absolute convergence.
> 4. The sum is continuous as a uniform limit of continuous partial sums.
> **Answer.** The series converges uniformly on [-1,1].
> **Check.** Endpoint behavior is controlled by the majorant.

> [!example] Show sum x^n does not converge uniformly on [0,1). {#ex:08-uniform-convergence-2}
> **Problem.** Show sum x^n does not converge uniformly on [0,1).
> **Setup.** Look at tails near 1.
> **Steps.**
> 1. The pointwise sum is 1/(1-x).
> 2. Partial sums are bounded by n+1 at x near 1 but the limit is unbounded.
> 3. Uniform limits of bounded partial sums on a fixed domain would be bounded if a tail were uniformly bounded.
> 4. Equivalently, tails x^{N+1}/(1-x) have unbounded sup.
> **Answer.** Convergence is not uniform on [0,1).
> **Check.** Pointwise convergence is not enough.

> [!example] Justify termwise integration of sum x^n/n^2 on [0,1]. {#ex:08-uniform-convergence-3}
> **Problem.** Justify termwise integration of sum x^n/n^2 on [0,1].
> **Setup.** Use uniform convergence.
> **Steps.**
> 1. M-test gives uniform convergence.
> 2. Each term is Riemann integrable.
> 3. Integrals of partial sums equal sums of integrals.
> 4. Integral tail is controlled by the uniform tail.
> **Answer.** int_0^1 sum x^n/n^2 dx = sum 1/(n^2(n+1)).
> **Check.** The theorem supplies the exchange.

> [!example] Show uniform convergence need not preserve differentiability. {#ex:08-uniform-convergence-4}
> **Problem.** Show uniform convergence need not preserve differentiability.
> **Setup.** Use smooth approximations to |x|.
> **Steps.**
> 1. Let f_n(x)=sqrt(x^2+1/n) on [-1,1].
> 2. f_n -> |x| uniformly because the maximum error is at x=0 and equals 1/sqrt(n).
> 3. Each f_n is differentiable.
> 4. |x| is not differentiable at 0.
> **Answer.** Differentiability is not preserved.
> **Check.** Derivative hypotheses cannot be omitted.

## Theorem Selection And Boundary Checks

Before applying a theorem, record the object, domain, convergence mode, size bound, and target conclusion. Then remove one hypothesis and name the standard failure mode. If the failure mode matches the problem, the theorem has not been earned.

## Exercise Set

1. **routine.** State the Weierstrass M-test with its majorant and uniform-convergence conclusion.
   **Solution.** Find nonnegative numbers M_n with |u_n(x)| <= M_n for every x in the domain. If the numerical series sum M_n converges, then the function series sum u_n is uniformly absolutely convergent by the uniform Cauchy criterion.
2. **routine.** Prove sum x^n/2^n converges uniformly on [-1,1].
   **Solution.** For every x in [-1,1], |x^n/2^n| <= 1/2^n. The geometric series sum 1/2^n converges, so the M-test gives uniform convergence on the whole interval.
3. **medium.** Show the M-test proves continuity of sum x^n/n^2 on [-1,1].
   **Solution.** Each partial sum is continuous. The M-test gives uniform convergence of the partial sums on [-1,1], and the uniform limit theorem then makes the infinite sum continuous.
4. **medium.** Bound the integral of a uniformly convergent series tail by a sup-norm estimate.
   **Solution.** If R_N is the tail, then |int_a^b R_N| <= int_a^b |R_N| <= (b-a) sup_{[a,b]} |R_N|. Uniform convergence makes the final sup norm tend to 0.
5. **medium.** Explain why sum x^n is uniform on [0,a] for a<1.
   **Solution.** For 0 <= x <= a < 1, the geometric tail is bounded by a^{N+1}/(1-a). This bound is independent of x and tends to 0 as N tends to infinity.
6. **challenge.** Prove the derivative interchange theorem in outline with base-point convergence.
   **Solution.** Use convergence at one base point and uniform convergence of derivatives. The mean value theorem makes f_n uniformly Cauchy, then the difference quotient of the limit is identified by the uniform derivative limit.
7. **challenge.** Give a uniformly convergent series where the M-test with obvious absolute bounds fails.
   **Solution.** An alternating function series may have cancellation that is invisible to absolute majorants. In that case the M-test can fail even though a uniform Dirichlet or Abel-type argument proves uniform convergence on the chosen domain.
8. **challenge.** Diagnose whether termwise differentiation is valid for sum x^n/n on (-1,1).
   **Solution.** On every compact subinterval [-r,r] with r<1, derivative series are uniformly controlled and termwise differentiation is valid. Near the endpoints, a separate convergence check is required.

## Replies

Reply to objection 1: A convergent numerical series at each x gives a uniformly convergent function series. The correction is to use the exact definition, verify the load-bearing hypotheses, and test the standard boundary counterexample before drawing the conclusion.

Reply to objection 2: Derivative limits can always be exchanged term by term. The correction is to use the exact definition, verify the load-bearing hypotheses, and test the standard boundary counterexample before drawing the conclusion.

Reply to objection 3: The M-test only checks pointwise convergence. The correction is to use the exact definition, verify the load-bearing hypotheses, and test the standard boundary counterexample before drawing the conclusion.

---
title: Uniform Convergence
status: tested
sources:
- real-analysis-repo-derived §8
kg_deps:
  def:real-analysis-uniform-convergence: []
  def:real-analysis-uniform-convergence-series: []
  thm:real-analysis-uniform-convergence-mtest:
  - def:real-analysis-uniform-convergence
  thm:real-analysis-uniform-convergence-interchange:
  - def:real-analysis-uniform-convergence
exports:
- def:real-analysis-uniform-convergence
- def:real-analysis-uniform-convergence-series
- thm:real-analysis-uniform-convergence-mtest
- thm:real-analysis-uniform-convergence-interchange
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

Which operations commute with uniform limits, and which require stronger hypotheses?

## Topic-Specific Objections

1. Uniform convergence lets derivatives pass to the limit.
2. The M-test proves only pointwise convergence.
3. Integral interchange has no interval-size hypothesis.

## On The Contrary

Definitions, theorem hypotheses, examples, and boundary cases must stay visible. This chapter teaches when a theorem is available and what fails when a hypothesis is missing.

## Main Answer

> [!def] Uniform convergence toolkit {#def:real-analysis-uniform-convergence}
> Uniform convergence controls sup_E |f_n-f| and therefore controls operations estimated by sup norms.

> [!def] Uniform convergence of series {#def:real-analysis-uniform-convergence-series}
> A series of functions converges uniformly when its partial sums converge uniformly.

### Series and M-test

A function series converges uniformly if its tails are uniformly small; the M-test gives this from a summable numerical majorant.

### Continuity and integration

Uniform convergence preserves continuity and permits integral interchange on bounded intervals.

### Derivative interchange

Derivative limits require more: typically uniform convergence of derivatives plus convergence at one base point.

### Counterexamples

Each interchange theorem has missing-hypothesis failures, especially for derivatives and pointwise-only convergence.

> [!thm] Weierstrass M-test {#thm:real-analysis-uniform-convergence-mtest}
> If |g_n(x)|<=M_n and sum M_n converges, then sum g_n converges uniformly and absolutely.
> [!proof]
> Proof idea: expand the definitions, isolate the controlling estimate or closure property, and check where each hypothesis is used. The result is not a naming convention; it is a legal move under those hypotheses.

> [!thm] Interchange theorems {#thm:real-analysis-uniform-convergence-interchange}
> Uniform convergence preserves continuity and integrals; derivative interchange needs separate derivative hypotheses.
> [!proof]
> Proof idea: expand the definitions, isolate the controlling estimate or closure property, and check where each hypothesis is used. The result is not a naming convention; it is a legal move under those hypotheses.

## Worked Examples

> [!example] Prove sum x^n/n^2 converges uniformly on [-1,1]. {#ex:08-uniform-mtest}
> **Problem.** Prove sum x^n/n^2 converges uniformly on [-1,1].
> **Setup.** Use M_n=1/n^2.
> **Steps.**
> 1. |x^n/n^2|<=1/n^2.
> 2. sum 1/n^2 converges.
> 3. The M-test applies.
> **Answer.** The series converges uniformly and absolutely.
> **Check.** The bound is independent of x.

> [!example] Show uniform convergence need not preserve differentiability. {#ex:08-uniform-derivative-fail}
> **Problem.** Show uniform convergence need not preserve differentiability.
> **Setup.** Use smooth approximants to |x|.
> **Steps.**
> 1. f_n=sqrt(x^2+1/n) are differentiable.
> 2. f_n->|x| uniformly on [-1,1].
> 3. |x| is not differentiable at 0.
> **Answer.** Derivative preservation fails.
> **Check.** Function uniformity alone is not enough.

## Review And Boundary Checks

Before applying a theorem, name the domain, codomain, convergence mode, boundedness, compactness, measurability, domination, differentiability, or finite-measure condition doing the work. Then remove one hypothesis and identify the failure mode.

## Exercise Set

1. **routine.** Use M-test for sum sin(nx)/n^2.
   **Solution.** Bound by 1/n^2.
2. **medium.** Prove integral convergence from uniform convergence on [a,b].
   **Solution.** Bound by (b-a)sup|f_n-f|.
3. **medium.** State derivative-interchange hypotheses.
   **Solution.** Use uniform convergence of f_n' and convergence at one point.
4. **challenge.** Give pointwise convergence with failing integral convergence.
   **Solution.** Use spikes n1_(0,1/n).
5. **challenge.** Diagnose differentiating sum x^n near endpoint 1.
   **Solution.** Termwise differentiation is safe only inside the radius, not at the endpoint.

## Replies

Reply to objection 1: Uniform convergence lets derivatives pass to the limit. The corrected method is to check the chapter's definitions and theorem hypotheses before using the conclusion.

Reply to objection 2: The M-test proves only pointwise convergence. The corrected method is to check the chapter's definitions and theorem hypotheses before using the conclusion.

Reply to objection 3: Integral interchange has no interval-size hypothesis. The corrected method is to check the chapter's definitions and theorem hypotheses before using the conclusion.

---
title: Sequences Of Functions
status: tested
sources:
- real-analysis-repo-derived §7
kg_deps:
  def:real-analysis-sequences-of-functions: []
  def:real-analysis-sequences-of-functions-uniform-cauchy: []
  thm:real-analysis-sequences-of-functions-uniform-limit:
  - def:real-analysis-sequences-of-functions
  thm:real-analysis-sequences-of-functions-cauchy-test:
  - def:real-analysis-sequences-of-functions
exports:
- def:real-analysis-sequences-of-functions
- def:real-analysis-sequences-of-functions-uniform-cauchy
- thm:real-analysis-sequences-of-functions-uniform-limit
- thm:real-analysis-sequences-of-functions-cauchy-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do pointwise, uniform, and uniform-Cauchy convergence differ for functions?

## Topic-Specific Objections

1. Pointwise convergence preserves continuity.
2. Checking many sample points proves uniform convergence.
3. Uniform Cauchy does not depend on codomain completeness.

## On The Contrary

Definitions, theorem hypotheses, examples, and boundary cases must stay visible. This chapter teaches when a theorem is available and what fails when a hypothesis is missing.

## Main Answer

> [!def] Pointwise and uniform convergence {#def:real-analysis-sequences-of-functions}
> f_n->f pointwise when each f_n(x)->f(x); uniformly when sup_E |f_n-f|->0.

> [!def] Uniform Cauchy {#def:real-analysis-sequences-of-functions-uniform-cauchy}
> For every epsilon>0 some N makes m,n>=N imply sup_E |f_m-f_n|<epsilon.

### Pointwise convergence

For each fixed x, f_n(x) is an ordinary sequence. N may depend on x.

### Uniform convergence

Uniform convergence requires one N working for every x, usually proved by a supremum bound.

### Uniform Cauchy

For real-valued functions, uniform Cauchy is equivalent to uniform convergence because R is complete.

### Preservation and failure

Uniform limits of continuous functions are continuous; pointwise limits need not be.

> [!thm] Uniform limit theorem {#thm:real-analysis-sequences-of-functions-uniform-limit}
> Uniform limits of continuous real-valued functions are continuous.
> [!proof]
> Proof idea: expand the definitions, isolate the controlling estimate or closure property, and check where each hypothesis is used. The result is not a naming convention; it is a legal move under those hypotheses.

> [!thm] Uniform Cauchy criterion {#thm:real-analysis-sequences-of-functions-cauchy-test}
> Real-valued functions converge uniformly iff they are uniformly Cauchy.
> [!proof]
> Proof idea: expand the definitions, isolate the controlling estimate or closure property, and check where each hypothesis is used. The result is not a naming convention; it is a legal move under those hypotheses.

## Worked Examples

> [!example] Analyze x^n on [0,1]. {#ex:07-functions-xn}
> **Problem.** Analyze x^n on [0,1].
> **Setup.** Compute the pointwise limit.
> **Steps.**
> 1. For 0<=x<1, x^n->0.
> 2. At x=1, x^n=1.
> 3. The limit is discontinuous.
> **Answer.** Convergence is pointwise but not uniform.
> **Check.** Uniform convergence would preserve continuity.

> [!example] Show x/n->0 uniformly on [0,1]. {#ex:07-functions-xovern}
> **Problem.** Show x/n->0 uniformly on [0,1].
> **Setup.** Use a sup bound.
> **Steps.**
> 1. For x in [0,1], |x/n|<=1/n.
> 2. Choose N>1/epsilon.
> 3. Then n>=N works for all x.
> **Answer.** The convergence is uniform.
> **Check.** One N works on the whole domain.

## Review And Boundary Checks

Before applying a theorem, name the domain, codomain, convergence mode, boundedness, compactness, measurability, domination, differentiability, or finite-measure condition doing the work. Then remove one hypothesis and identify the failure mode.

## Exercise Set

1. **routine.** Show x^n->0 uniformly on [0,a] for a<1.
   **Solution.** sup x^n=a^n->0.
2. **medium.** Give pointwise continuous approximants with discontinuous limit.
   **Solution.** Use x^n on [0,1].
3. **medium.** Prove uniform convergence implies pointwise convergence.
   **Solution.** The sup bound controls each fixed x.
4. **challenge.** Use uniform Cauchy for sum x^k/2^k on [-1,1].
   **Solution.** Tails are bounded by a geometric tail independent of x.
5. **challenge.** Why is completeness needed for uniform Cauchy?
   **Solution.** Pointwise Cauchy limits must exist in the codomain.

## Replies

Reply to objection 1: Pointwise convergence preserves continuity. The corrected method is to check the chapter's definitions and theorem hypotheses before using the conclusion.

Reply to objection 2: Checking many sample points proves uniform convergence. The corrected method is to check the chapter's definitions and theorem hypotheses before using the conclusion.

Reply to objection 3: Uniform Cauchy does not depend on codomain completeness. The corrected method is to check the chapter's definitions and theorem hypotheses before using the conclusion.

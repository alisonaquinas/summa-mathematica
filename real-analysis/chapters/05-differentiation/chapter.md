---
title: Differentiation
status: tested
sources:
- real-analysis-repo-derived §5
kg_deps:
  def:real-analysis-differentiation: []
  def:real-analysis-differentiation-taylor: []
  thm:real-analysis-differentiation-mvt:
  - def:real-analysis-differentiation
  thm:real-analysis-differentiation-consequences:
  - def:real-analysis-differentiation
exports:
- def:real-analysis-differentiation
- def:real-analysis-differentiation-taylor
- thm:real-analysis-differentiation-mvt
- thm:real-analysis-differentiation-consequences
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does the derivative control local approximation and global function behavior?

## Topic-Specific Objections

1. Derivative formulas replace the limit definition.
2. A derivative zero at one point controls a whole interval.
3. Taylor polynomials are useful without a remainder estimate.

## On The Contrary

Definitions, theorem hypotheses, examples, and boundary cases must stay visible. This chapter teaches when a theorem is available and what fails when a hypothesis is missing.

## Main Answer

> [!def] Derivative {#def:real-analysis-differentiation}
> f'(a) is the limit of (f(a+h)-f(a))/h as h tends to 0, when that limit exists.

> [!def] Taylor remainder {#def:real-analysis-differentiation-taylor}
> A Taylor expansion is controlled by an explicit remainder term, usually bounded by a later derivative.

### Derivative as approximation

The derivative at a is the coefficient of the linear approximation whose error is small compared with |x-a|. Difference quotients prove this; memorized rules only shorten later computations.

### Rolle and MVT chain

Rolle's theorem uses continuity on [a,b], differentiability on (a,b), and equal endpoint values. The mean value theorem reduces to Rolle by subtracting the secant line.

### Consequences

Derivative sign controls monotonicity. A derivative bound controls Lipschitz estimates. If f'=0 on an interval, MVT proves f is constant there.

### Taylor boundary

Taylor's theorem is a polynomial plus a remainder. The theorem teaches approximation only when the remainder is bounded or tends to zero.

> [!thm] Mean value theorem {#thm:real-analysis-differentiation-mvt}
> If f is continuous on [a,b] and differentiable on (a,b), then some c in (a,b) satisfies f'(c)=(f(b)-f(a))/(b-a).
> [!proof]
> Proof idea: expand the definitions, isolate the controlling estimate or closure property, and check where each hypothesis is used. The result is not a naming convention; it is a legal move under those hypotheses.

> [!thm] MVT consequences {#thm:real-analysis-differentiation-consequences}
> Derivative sign, derivative bounds, and zero derivative statements on intervals follow from the mean value theorem.
> [!proof]
> Proof idea: expand the definitions, isolate the controlling estimate or closure property, and check where each hypothesis is used. The result is not a naming convention; it is a legal move under those hypotheses.

## Worked Examples

> [!example] Show |x| is not differentiable at 0. {#ex:05-differentiation-abs}
> **Problem.** Show |x| is not differentiable at 0.
> **Setup.** Compare one-sided difference quotients.
> **Steps.**
> 1. For h>0 the quotient is 1.
> 2. For h<0 the quotient is -1.
> 3. The two one-sided limits differ.
> **Answer.** The derivative at 0 does not exist.
> **Check.** Continuity does not imply differentiability.

> [!example] Prove |sin x-sin y|<=|x-y|. {#ex:05-differentiation-lipschitz}
> **Problem.** Prove |sin x-sin y|<=|x-y|.
> **Setup.** Use MVT and |cos c|<=1.
> **Steps.**
> 1. If x=y the result is trivial.
> 2. For x!=y, MVT gives sin x-sin y=cos(c)(x-y).
> 3. Taking absolute values gives the bound.
> **Answer.** sin is 1-Lipschitz on R.
> **Check.** The hypotheses of MVT are satisfied on the interval between x and y.

## Review And Boundary Checks

Before applying a theorem, name the domain, codomain, convergence mode, boundedness, compactness, measurability, domination, differentiability, or finite-measure condition doing the work. Then remove one hypothesis and identify the failure mode.

## Exercise Set

1. **routine.** Differentiate x^2 from the definition.
   **Solution.** The quotient ((a+h)^2-a^2)/h=2a+h tends to 2a.
2. **medium.** Prove f'>0 on an interval implies f is strictly increasing.
   **Solution.** For x<y, MVT gives f(y)-f(x)=f'(c)(y-x)>0.
3. **medium.** State why Rolle needs continuity on [a,b].
   **Solution.** The proof needs an attained maximum or minimum from EVT.
4. **challenge.** Give a Taylor error bound for e^x at 0 through degree 2 on |x|<=1.
   **Solution.** The remainder is e^c x^3/6, hence bounded by e|x|^3/6.
5. **challenge.** Explain why f'(a)=0 alone does not imply f has an extremum at a.
   **Solution.** f(x)=x^3 has f'(0)=0 but is increasing through 0.

## Replies

Reply to objection 1: Derivative formulas replace the limit definition. The corrected method is to check the chapter's definitions and theorem hypotheses before using the conclusion.

Reply to objection 2: A derivative zero at one point controls a whole interval. The corrected method is to check the chapter's definitions and theorem hypotheses before using the conclusion.

Reply to objection 3: Taylor polynomials are useful without a remainder estimate. The corrected method is to check the chapter's definitions and theorem hypotheses before using the conclusion.

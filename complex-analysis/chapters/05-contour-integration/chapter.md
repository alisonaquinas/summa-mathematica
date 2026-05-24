---
title: Contour Integration
status: tested
sources:
  - complex-analysis-repo-derived §5
kg_deps:
  thm:complex-analysis-contour-integration-test:
    - def:complex-analysis-contour-integration
    - def:complex-analysis-path
    - def:complex-analysis-reparameterization
    - def:complex-analysis-ml-estimate
    - def:complex-analysis-primitive-test
exports:
  - def:complex-analysis-contour-integration
  - def:complex-analysis-path
  - def:complex-analysis-reparameterization
  - def:complex-analysis-ml-estimate
  - def:complex-analysis-primitive-test
  - thm:complex-analysis-contour-integration-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does a complex line integral depend on a path rather than only on endpoints?

## Objections

One objection says that contour integration can be handled by pattern matching once formulas are visible. Another says that the domain hypotheses can be repaired after the computation is done.

## On The Contrary

The reliable route is to name the complex object, state the domain, and preserve the invariant that makes the method valid.

## Main Answer

This chapter's load-bearing content is paths, parameterization, contour integrals, orientation, ML estimates, and primitive tests. The working rule is to parameterize the directed path, include `gamma'(t)`, evaluate or estimate the resulting real integral, and check orientation.

> [!def] Contour integral {#def:complex-analysis-contour-integration}
> For a piecewise smooth path `gamma:[a,b]->C`, the contour integral is `int_a^b f(gamma(t)) gamma'(t) dt`.

> [!def] Path {#def:complex-analysis-path}
> A path is a continuous curve with a parameter interval; contours here are piecewise smooth paths with orientation.

> [!def] Reparameterization invariance {#def:complex-analysis-reparameterization}
> A positive smooth change of parameter preserves the value of a contour integral over the same directed path.

> [!def] ML estimate {#def:complex-analysis-ml-estimate}
> If `|f(z)|<=M` on a contour of length `L`, then `|int_gamma f(z) dz|<=ML`.

> [!def] Primitive test {#def:complex-analysis-primitive-test}
> If `f=F'` on a domain containing the path, then `int_gamma f(z) dz=F(gamma(b))-F(gamma(a))`.

`gamma'(t)dt` is the directed displacement. Reversing orientation changes its sign; traversing a contour twice doubles the integral.

Choose parameterizations that expose geometry: `gamma(t)=a+t(b-a)` for a segment and `gamma(t)=re^{it}` for a circle. After substitution, the problem becomes an ordinary integral in `t`.

Estimates often matter more than exact values. The ML estimate bounds an integral using only a supremum for `|f|` and the path length.

### Worked Example

> [!example] Contour Integration worked check {#ex:contour-integration-worked-check}
> **Problem.** Compute `int_gamma z dz` along the segment from `0` to `1+i`.
> > **Setup.** Use `gamma(t)=t(1+i)` for `0<=t<=1`.
> > **Steps.**
> > 1. Substitute `z=gamma(t)`.
> > 2. Include `gamma'(t)=1+i`.
> > 3. Integrate `t(1+i)^2` from `0` to `1`.
> > **Answer.** The integral is `i`.
> > **Check.** The primitive `z^2/2` gives the same endpoint difference.

### Chapter Test

> [!thm] Contour Integration Test {#thm:complex-analysis-contour-integration-test}
> A solution using contour integration is complete when it identifies the object, states the domain and hypotheses, uses the chapter method, and checks the result against the original condition.
> > [!proof]
> > The object and domain determine which definitions apply. The hypotheses license the method: parameterize the directed path, include `gamma'(t)`, evaluate or estimate the resulting real integral, and check orientation. The final check prevents a calculation that solves a nearby problem but not the stated one.

## Common Failure Mode

Forgetting the factor `gamma'(t)` drops the directed displacement and computes the wrong integral.

## Practice Directions

- parameterization: Parameterize the segment from `2` to `2+i`.
- calculation: Compute `int_C z dz` for a closed contour.
- orientation: What happens when orientation is reversed?
- estimate: If `|f|<=3` and length is `5`, bound the integral.

## Replies

To the first objection: formulas become useful only after the object and invariant are explicit. To the second: domain hypotheses are part of the mathematical claim, not a proofreading step.

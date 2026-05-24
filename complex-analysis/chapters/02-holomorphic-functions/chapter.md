---
title: Holomorphic Functions
status: tested
sources:
  - complex-analysis-repo-derived §2
kg_deps:
  thm:complex-analysis-holomorphic-functions-test:
    - def:complex-analysis-holomorphic-functions
    - def:complex-analysis-complex-derivative
    - def:complex-analysis-domain
    - def:complex-analysis-entire-function
    - def:complex-analysis-local-linearization
exports:
  - def:complex-analysis-holomorphic-functions
  - def:complex-analysis-complex-derivative
  - def:complex-analysis-domain
  - def:complex-analysis-entire-function
  - def:complex-analysis-local-linearization
  - thm:complex-analysis-holomorphic-functions-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

What extra condition makes complex differentiability much stronger than real differentiability?

## Objections

One objection says that holomorphic functions can be handled by pattern matching once formulas are visible. Another says that the domain hypotheses can be repaired after the computation is done.

## On The Contrary

The reliable route is to name the complex object, state the domain, and preserve the invariant that makes the method valid.

## Main Answer

This chapter's load-bearing content is complex difference quotients, domains, holomorphic and entire functions, local complex linearization, and closure rules. The working rule is to check that the difference quotient has one limit from every complex direction, then use holomorphic closure rules only on open sets.

> [!def] Holomorphic function {#def:complex-analysis-holomorphic-functions}
> A function is holomorphic on an open set when it has a complex derivative at every point of that set.

> [!def] Complex derivative {#def:complex-analysis-complex-derivative}
> The complex derivative at `z_0` is `lim_{h->0}(f(z_0+h)-f(z_0))/h`, when the same limit is obtained for all nonzero complex increments `h` tending to zero.

> [!def] Domain {#def:complex-analysis-domain}
> A domain is an open connected subset of the complex plane, large enough for local disks and connected enough for analytic information to propagate.

> [!def] Entire function {#def:complex-analysis-entire-function}
> An entire function is holomorphic on all of `C`.

> [!def] Complex local linearization {#def:complex-analysis-local-linearization}
> Near a point where `f'(z_0)` exists, the first-order behavior is multiplication by the complex number `f'(z_0)`, plus an error small compared with `|h|`.

For `f(z)=z^2`, the quotient `((z_0+h)^2-z_0^2)/h=2z_0+h` tends to `2z_0` no matter how `h` approaches zero. For `f(z)=bar z`, the quotient `bar h/h` gives different limits along real and imaginary increments, so the complex derivative fails.

The open-set hypothesis is not decoration. A derivative at a point uses increments from all sufficiently small complex directions. Holomorphicity on a set repeats that local demand at every point of the set.

Sums, products, quotients away from zeros, and compositions preserve holomorphicity. These are not mere algebraic conveniences; they preserve the local complex-linear structure.

### Worked Example

> [!example] Holomorphic Functions worked check {#ex:holomorphic-functions-worked-check}
> **Problem.** Decide whether `f(z)=z^2+3z` is holomorphic and find the derivative.
> > **Setup.** Polynomial terms are built from additions and products of `z`.
> > **Steps.**
> > 1. Expand `f(z+h)-f(z)`.
> > 2. Divide by `h`.
> > 3. Let `h` tend to zero without choosing a direction.
> > **Answer.** The derivative is `2z+3`, so the function is entire.
> > **Check.** The quotient has a unique complex limit.

### Chapter Test

> [!thm] Holomorphic Functions Test {#thm:complex-analysis-holomorphic-functions-test}
> A solution using holomorphic functions is complete when it identifies the object, states the domain and hypotheses, uses the chapter method, and checks the result against the original condition.
> > [!proof]
> > The object and domain determine which definitions apply. The hypotheses license the method: check that the difference quotient has one limit from every complex direction, then use holomorphic closure rules only on open sets. The final check prevents a calculation that solves a nearby problem but not the stated one.

## Common Failure Mode

Computing real partial derivatives and stopping before checking complex linearity mistakes real differentiability for holomorphicity.

## Practice Directions

- definition: Use the limit definition to differentiate `z^3`.
- counterexample: Show that `bar z` is not complex differentiable.
- domain: Why is openness part of holomorphic-on-a-set?
- operation: Where is `1/(z^2+1)` holomorphic?

## Replies

To the first objection: formulas become useful only after the object and invariant are explicit. To the second: domain hypotheses are part of the mathematical claim, not a proofreading step.

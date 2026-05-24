---
title: Integral Techniques
status: tested
sources:
  - calculus-sequence-repo-derived §7
kg_deps:
  def:calculus-sequence-integral-techniques:
    - def:calculus-sequence-definite-integral
  def:calculus-sequence-substitution-trigger:
    - def:calculus-sequence-integral-techniques
  def:calculus-sequence-integration-by-parts:
    - def:calculus-sequence-integral-techniques
  def:calculus-sequence-partial-fractions:
    - def:calculus-sequence-integral-techniques
  def:calculus-sequence-improper-integral-check:
    - def:calculus-sequence-integral-techniques
  thm:calculus-sequence-integral-techniques-test:
    - def:calculus-sequence-substitution-trigger
    - def:calculus-sequence-integration-by-parts
    - def:calculus-sequence-partial-fractions
    - def:calculus-sequence-improper-integral-check
exports:
  - def:calculus-sequence-integral-techniques
  - def:calculus-sequence-substitution-trigger
  - def:calculus-sequence-integration-by-parts
  - def:calculus-sequence-partial-fractions
  - def:calculus-sequence-improper-integral-check
  - thm:calculus-sequence-integral-techniques-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner choose an integration technique before calculating?

## Objections

One objection says that integration techniques are a bag of tricks and the
only way to learn them is memorization. Another says that a visible product
always means integration by parts. A third says that numerical and improper
integrals are fallback topics rather than part of method selection.

## On The Contrary

An integral technique is chosen from the structure of the integrand and the
domain of integration, not from the first familiar symbol seen on the page.

## Main Answer

> [!def] Integral techniques {#def:calculus-sequence-integral-techniques}
> Integral techniques are structured methods for transforming an integral into
> a form whose antiderivative, approximation, or convergence behavior can be
> justified.

The first step is classification. Do not integrate yet. Ask what kind of object
is present: a composite function, a product of unlike factors, a rational
function, a trigonometric power, a radical built from a quadratic expression, a
finite interval with no elementary antiderivative, or an infinite/undefined
endpoint.

| Signal in the integral | First technique to test | Common false start |
|---|---|---|
| Composite function with derivative nearby | Substitution | Expanding a clean composite into a mess |
| Product where differentiating one factor simplifies it | Integration by parts | Using parts on every product |
| Rational function with factorable denominator | Partial fractions | Splitting before proper division |
| Powers of sine/cosine or secant/tangent | Trigonometric identities | Treating every trig integral as substitution |
| Radical involving `a^2 - x^2`, `a^2 + x^2`, or `x^2 - a^2` | Trigonometric substitution | Substituting before matching the quadratic form |
| Smooth finite integral with no useful antiderivative | Numerical integration | Reporting decimals without error awareness |
| Infinite interval or unbounded integrand | Improper integral check | Applying FTC at a bad endpoint |

> [!def] Substitution trigger {#def:calculus-sequence-substitution-trigger}
> Substitution is triggered when the integrand contains a composite expression
> and a constant multiple of its derivative.

For `int 2x cos(x^2) dx`, the inner expression is `x^2` and its derivative is
`2x`. Substitution changes the variable so the integral becomes `int cos(u) du`.

> [!def] Integration by parts {#def:calculus-sequence-integration-by-parts}
> Integration by parts rewrites an integral of a product using
> `int u dv = uv - int v du`.

Parts is strongest when differentiating `u` simplifies it and integrating `dv`
does not make the problem worse. Polynomial times exponential, logarithmic, or
inverse trigonometric factors often fit this pattern.

> [!def] Partial fractions {#def:calculus-sequence-partial-fractions}
> Partial fractions decompose a proper rational function into simpler rational
> terms after the denominator has been factored.

If the numerator degree is at least the denominator degree, divide first. Then
split the proper rational part according to the denominator factors.

> [!def] Improper integral check {#def:calculus-sequence-improper-integral-check}
> An improper integral check replaces an infinite interval or unbounded
> integrand by a limit before evaluating or deciding convergence.

The check is part of setup, not cleanup. An endpoint where the integrand is
undefined cannot be treated like an ordinary endpoint.

> [!thm] Integral techniques test {#thm:calculus-sequence-integral-techniques-test}
> A solution using integral techniques is complete when it classifies the
> integrand, names the chosen technique and rejected alternatives, carries out
> the transformation with hypotheses visible, and checks the result against
> the original integral.
> [!proof]
> Classification prevents method choice from being driven by surface symbols.
> Naming the chosen technique records the structural reason for the
> transformation. Rejecting plausible alternatives catches common false starts.
> Keeping hypotheses visible prevents ordinary antiderivative rules from being
> applied at bad endpoints or outside their algebraic conditions. The final
> check verifies that the transformed problem still represents the original
> integral.

> [!example] Choosing parts over substitution {#ex:integral-techniques-parts}
> **Problem.** Classify `int x e^x dx` and choose a technique.
> **Setup.** The integrand is a product of unlike factors. No composite
> expression has its derivative nearby.
> **Steps.**
> 1. Reject substitution because there is no inner function whose derivative is another visible factor.
> 2. Choose parts with `u=x` and `dv=e^x dx`.
> 3. Then `du=dx` and `v=e^x`, so the remaining integral is simpler.
> **Answer.** Integration by parts is the appropriate first technique.
> **Check.** Differentiating `x` simplifies the product, which is the parts
> trigger.

> [!example] Partial fractions after division check {#ex:integral-techniques-partial-fractions}
> **Problem.** Classify `int (3x+5)/(x^2-x-2) dx`.
> **Setup.** The integrand is a proper rational function because the numerator
> degree is less than the denominator degree.
> **Steps.**
> 1. Factor the denominator: `x^2-x-2=(x-2)(x+1)`.
> 2. Use partial fractions: `(3x+5)/((x-2)(x+1)) = A/(x-2) + B/(x+1)`.
> 3. Solve for `A` and `B`, then integrate logarithmic terms.
> **Answer.** Partial fractions is the appropriate technique.
> **Check.** The denominator is factored and the rational function is proper
> before decomposition begins.

## Practice

1. Classify an integral before calculating, naming the visible structural
   signal.
2. Choose between substitution and integration by parts for three products.
3. Prepare a rational integral for partial fractions, including any polynomial
   division needed first.
4. Decide whether a definite integral is improper and write the required limit.
5. Diagnose a solution that applies the fundamental theorem at an endpoint
   where the integrand is undefined.

## Replies

To the first objection: there are techniques, but they are organized by
integrand structure. To the second: a product is only a candidate for parts
when differentiating one factor simplifies the remaining integral. To the third:
numerical and improper integrals are method-selection outcomes, not afterthoughts.

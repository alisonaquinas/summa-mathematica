---
title: Distributions
status: tested
sources:
  - harmonic-analysis-repo-derived ch.3
kg_deps:
  def:harmonic-analysis-distributions: []
  thm:harmonic-analysis-distributions-test:
    - def:harmonic-analysis-distributions
exports:
  - def:harmonic-analysis-distributions
  - thm:harmonic-analysis-distributions-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

What must a learner know to use distributions as harmonic analysis rather
than as a memorized label?

## Objections

One objection says formulas are enough. Another says theorem names can be used
without stating hypotheses. A third says convergence modes, endpoint cases, and
normalizations can be repaired after the computation.

## On The Contrary

Harmonic-analysis methods work only when the domain, normalization, function
space, and theorem output are explicit.

## Main Answer

> [!def] Distributions {#def:harmonic-analysis-distributions}
> A distribution is a continuous linear functional on a test-function space, written `<T,phi>`. Compactly supported smooth tests give D'(Omega); Schwartz tests give tempered distributions S'(Rn). Operations are defined by duality, for example `<partial_j T,phi>=-<T,partial_j phi>`. Delta satisfies `<delta_a,phi>=phi(a)`.

> [!thm] Distributions Working Test {#thm:harmonic-analysis-distributions-test}
> Every locally integrable function f defines a distribution by `<T_f,phi>=integral f phi`. Weak derivatives, multiplication by smooth functions, translations, and Fourier transforms of tempered distributions are defined by moving the operation to the test function with the right sign or inverse convention. The derivative of Heaviside H is delta_0.
> [!proof]
> Test functions have compact support or rapid decay, so integration by parts has no boundary term. Defining operations by adjoint action preserves linearity and continuity. For H, `<H',phi>=-integral_0^infty phi'(x) dx=phi(0)`.

Source alignment: Murphy 2.7; Pereyra-Ward 8; Katznelson VI.4.

Load-bearing ideas:

- test functions
- Schwartz space
- distributions and tempered distributions
- delta
- principal value
- weak derivatives
- distributional Fourier transform

## Working Method

1. State the domain and normalization.
2. State the function space and hypotheses.
3. Choose the representation or operator theorem.
4. Perform the computation or estimate.
5. Verify the output in the original variables.

## Worked Examples

> [!example] Show that `H'=delta_0` distributionally. {#ex:03-distributions-heaviside}
> **Problem.** Show that `H'=delta_0` distributionally.
>
> **Setup.** Test against phi.
>
> **Steps.**
> 1. Use `<H',phi>=-<H,phi'>`.
> 2. Integrate over `(0,infty)`.
> 3. Use compact support at infinity.
>
> **Answer.** `<H',phi>=phi(0)=<delta_0,phi>`.
>
> **Check.** The jump is recorded as delta mass.

> [!example] Find the Fourier transform of delta_0. {#ex:03-distributions-delta}
> **Problem.** Find the Fourier transform of delta_0.
>
> **Setup.** Use distributional duality.
>
> **Steps.**
> 1. Pair `hat delta_0` with phi.
> 2. Move the transform to phi.
> 3. Evaluate at zero.
>
> **Answer.** `hat delta_0` is the constant distribution 1.
>
> **Check.** This is an identity in S', not an L1 computation.

## Practice Prompts

- Compute `<delta_a',phi>`.
- Why is principal value `1/x` a distribution?
- Show locally integrable f defines a distribution.
- How do distributions justify weak derivatives of discontinuous functions?
- A solution says H'=0 because H is classically constant off 0. Find the error.

## Common Failure Mode

The common failure is to use a keyword before verifying the space where the
keyword is legal. Repair it by writing:
`domain + normalization + function class + theorem output + endpoint behavior`.

## Replies

To the first objection: formulas are part of the method, but hypotheses decide
whether they describe functions, L2 limits, distributions, or operators. To the
second: theorem names carry side conditions. To the third: endpoints and
normalizations change the answer, so they must be fixed before computing.

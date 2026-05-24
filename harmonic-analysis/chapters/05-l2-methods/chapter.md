---
title: L2 Methods
status: tested
sources:
  - harmonic-analysis-repo-derived ch.5
kg_deps:
  def:harmonic-analysis-l2-methods: []
  thm:harmonic-analysis-l2-methods-test:
    - def:harmonic-analysis-l2-methods
exports:
  - def:harmonic-analysis-l2-methods
  - thm:harmonic-analysis-l2-methods-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

What must a learner know to use l2 methods as harmonic analysis rather
than as a memorized label?

## Objections

One objection says formulas are enough. Another says theorem names can be used
without stating hypotheses. A third says convergence modes, endpoint cases, and
normalizations can be repaired after the computation.

## On The Contrary

Harmonic-analysis methods work only when the domain, normalization, function
space, and theorem output are explicit.

## Main Answer

> [!def] L2 Methods {#def:harmonic-analysis-l2-methods}
> L2 is the Hilbert space of square-integrable functions modulo equality almost everywhere, with inner product `integral f conjugate(g)` or a normalized version on T. An orthonormal system has unit norm and pairwise zero inner products. Fourier coefficients are Hilbert-space coordinates.

> [!thm] L2 Methods Working Test {#thm:harmonic-analysis-l2-methods-test}
> For any orthonormal system, Bessel gives `sum |<f,e_n>|^2<=||f||_2^2`. If the system is complete, Parseval gives equality and Fourier series converge in L2. Riesz-Fischer gives the converse from square-summable coefficients. Plancherel extends the Fourier transform to a unitary map on L2.
> [!proof]
> Finite orthogonal projection minimizes error and gives Pythagoras. Letting the finite set grow gives Bessel. Completeness removes the residual and yields Parseval. Density transfers the Fourier isometry from good functions to all L2.

Source alignment: Murphy 2 and Appendix A; Pereyra-Ward 5 and 7.6; Katznelson I.5 and VI.3.

Load-bearing ideas:

- Hilbert geometry
- orthogonal projections
- complete orthonormal systems
- Bessel inequality
- Parseval
- Riesz-Fischer
- Plancherel
- L2 convergence versus pointwise behavior

## Working Method

1. State the domain and normalization.
2. State the function space and hypotheses.
3. Choose the representation or operator theorem.
4. Perform the computation or estimate.
5. Verify the output in the original variables.

## Worked Examples

> [!example] Project `1+2 cos t+sin(2t)` onto span `{1,cos t}`. {#ex:05-l2-methods-projection}
> **Problem.** Project `1+2 cos t+sin(2t)` onto span `{1,cos t}`.
>
> **Setup.** The modes are orthogonal.
>
> **Steps.**
> 1. Keep the constant term.
> 2. Keep the `2 cos t` term.
> 3. Drop the orthogonal `sin(2t)` term.
>
> **Answer.** `1+2 cos t`.
>
> **Check.** The residual is orthogonal to the target subspace.

> [!example] If only `hat f(1)=2` and `hat f(-1)=2` are nonzero, compute normalized L2 energy. {#ex:05-l2-methods-parseval}
> **Problem.** If only `hat f(1)=2` and `hat f(-1)=2` are nonzero, compute normalized L2 energy.
>
> **Setup.** Use Parseval.
>
> **Steps.**
> 1. Square magnitudes.
> 2. Add them.
> 3. Take square root if norm is requested.
>
> **Answer.** `||f||_2^2=4+4=8`.
>
> **Check.** This is an energy statement, not pointwise evaluation.

## Practice Prompts

- State Bessel's inequality.
- Why can L2 convergence fail to determine point values?
- Prove the projection error identity.
- Do coefficients `1/(1+|n|)` define an L2(T) function?
- A proof uses Parseval before completeness. What's wrong?

## Common Failure Mode

The common failure is to use a keyword before verifying the space where the
keyword is legal. Repair it by writing:
`domain + normalization + function class + theorem output + endpoint behavior`.

## Replies

To the first objection: formulas are part of the method, but hypotheses decide
whether they describe functions, L2 limits, distributions, or operators. To the
second: theorem names carry side conditions. To the third: endpoints and
normalizations change the answer, so they must be fixed before computing.

---
title: L2 Methods
status: tested
sources:
  - harmonic-analysis-repo-derived ch.5
kg_deps:
  def:harmonic-analysis-l2-methods: []
  thm:harmonic-analysis-l2-methods-test:
    - def:harmonic-analysis-l2-methods
    - 01-fourier-series
    - 02-fourier-transform
exports:
  - def:harmonic-analysis-l2-methods
  - thm:harmonic-analysis-l2-methods-test
  - def:05-l2-methods:1
  - def:05-l2-methods:2
  - def:05-l2-methods:3
  - def:05-l2-methods:4
  - thm:05-l2-methods:1
  - thm:05-l2-methods:2
  - thm:05-l2-methods:3
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

Why does harmonic analysis repeatedly return to `L2`?

## Objections

One objection says the familiar formula is enough. Another says theorem names can be used without restating their hypotheses. A third says endpoint cases, constants, and topology can be repaired after the computation.

## On The Contrary

`L2` is the space where frequency coordinates become Hilbert-space geometry.

## Main Answer

> [!def] L2 Methods {#def:harmonic-analysis-l2-methods}
> This chapter studies Hilbert space geometry, orthonormal expansions, Bessel, Parseval, Riesz-Fischer, projection, and Plancherel. The working object is not a bare formula; it is a formula plus domain, measure normalization, function space, and output type.

> [!thm] L2 Methods Working Test {#thm:harmonic-analysis-l2-methods-test}
> A solution in this chapter is valid when it identifies the object, applies a theorem with its real hypotheses, performs the estimate or computation, and returns an answer in the original variables.
> [!proof]
> The proof strategy is local to l2 methods: choose the correct representation, use the structural estimate, and check the endpoint or normalization before interpreting the result.

Source alignment: Murphy 2 and Appendix A supply Hilbert and Plancherel structure; Pereyra-Ward 5 and 7.6 supply orthogonal expansion pedagogy; Katznelson I.5 and VI.3 supply classical completeness.

### Load-Bearing Objects

> [!def] Inner product {#def:05-l2-methods:1}
> `<f,g>=integral f conjugate(g)` with the book's measure normalization.

> [!def] Orthonormal system {#def:05-l2-methods:2}
> A family with unit norms and zero pairwise inner products.

> [!def] Projection {#def:05-l2-methods:3}
> The best approximation from a closed subspace is characterized by orthogonal error.

> [!def] Complete system {#def:05-l2-methods:4}
> An orthonormal system whose closed span is the whole Hilbert space.

### Theorem Shelf

> [!thm] Bessel inequality {#thm:05-l2-methods:1}
> For any orthonormal system, `sum |<f,e_n>|^2<=||f||_2^2`.

> [!thm] Parseval identity {#thm:05-l2-methods:2}
> If the system is complete, equality holds and the expansion converges in `L2`.

> [!thm] Plancherel theorem {#thm:05-l2-methods:3}
> Fourier transform or Fourier coefficients preserve `L2` energy with the chosen normalization.

### Proof Architecture

- Projection onto a finite orthonormal span gives the Pythagorean identity and Bessel inequality.
- Completeness turns finite projection limits into full recovery.
- Riesz-Fischer constructs an `L2` object from square-summable coordinates, closing the converse direction.

### Working Method

1. State the domain and normalization.
2. State the object class and hypotheses.
3. Choose the representation or operator theorem.
4. Perform the computation, estimate, or limiting argument.
5. Verify the output in the original variables.

## Worked Examples

> [!example] Project `1+2 cos t+sin(2t)` onto span `{1,cos t}`. {#ex:05-l2-methods-projection}
> **Problem.** Project `1+2 cos t+sin(2t)` onto span `{1,cos t}`.
>
> **Setup.** Use normalized `L2(T)` inner products.
>
> **Steps.**
> 1. The basis components already appear in the expansion.
> 2. The `sin(2t)` term is orthogonal to `1` and `cos t`.
> 3. Keep the coefficients of the selected components.
>
> **Answer.** The projection is `1+2 cos t`.
>
> **Check.** This is an `L2` best approximation, not a pointwise truncation theorem.

> [!example] If only `hat f(1)=2` and `hat f(-1)=2` are nonzero, compute normalized L2 energy. {#ex:05-l2-methods-parseval}
> **Problem.** If only `hat f(1)=2` and `hat f(-1)=2` are nonzero, compute normalized L2 energy.
>
> **Setup.** Use Parseval on `T`.
>
> **Steps.**
> 1. Square the two nonzero coefficients under the normalized orthonormal basis.
> 2. Sum the squared coefficient magnitudes to get the L2 energy.
> 3. Use the normalized convention so no extra `2*pi` factor appears.
>
> **Answer.** `||f||_2^2=8`.
>
> **Check.** A different circle normalization changes constants.

> [!example] Use Bessel to control partial coefficient energy. {#ex:05-l2-methods-bessel}
> **Problem.** Use Bessel to control partial coefficient energy.
>
> **Setup.** Take any orthonormal set `{e_1,...,e_N}`.
>
> **Steps.**
> 1. Project `f` onto the finite span of the orthonormal family.
> 2. Use Pythagoras to split `||f||_2^2` into projection energy plus residual energy.
> 3. Drop the nonnegative residual term to obtain the Bessel upper bound.
>
> **Answer.** `sum_{j<=N}|<f,e_j>|^2<=||f||_2^2`.
>
> **Check.** No completeness is needed.

> [!example] What fails if an orthonormal system is not complete? {#ex:05-l2-methods-noncomplete}
> **Problem.** What fails if an orthonormal system is not complete?
>
> **Setup.** Use constants and sine functions as a warning.
>
> **Steps.**
> 1. The coefficient sequence only sees the closed span.
> 2. A nonzero vector orthogonal to the span has all listed coefficients zero.
> 3. Parseval equality fails for the incomplete system.
>
> **Answer.** Bessel still holds; reconstruction does not.
>
> **Check.** Completeness is a theorem, not notation.

## Edge Cases And Repairs

`L2` convergence does not identify pointwise values. It identifies equivalence classes and norm limits.

## Verification Lab

- Fix the inner product normalization.
- Check orthonormality.
- Distinguish Bessel from Parseval.
- State whether the result is projection, expansion, or pointwise assertion.

## Practice Prompts

- Compute the projection of `3+sin t+cos(4t)` onto span `{1,sin t}`.
- Prove Bessel inequality for a finite orthonormal family.
- Explain why completeness is required for Parseval equality.
- Construct an `L2` function from a square-summable coefficient sequence using Riesz-Fischer.
- Diagnose the error: `S_N f -> f` in `L2`, so `S_N f(x)->f(x)` for every `x`.

## Common Failure Mode

The common failure is to use a keyword before verifying the space where the keyword is legal. Repair it by writing: `domain + normalization + function class + theorem output + endpoint behavior`.

## Replies

To the first objection: formulas are part of the method, but hypotheses decide whether they describe functions, norm limits, distributions, or operators. To the second: theorem names carry side conditions. To the third: endpoints and normalizations change the answer, so they must be fixed before computing.

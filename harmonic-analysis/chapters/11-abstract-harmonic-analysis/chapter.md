---
title: Abstract Harmonic Analysis
status: tested
sources:
  - harmonic-analysis-repo-derived ch.11
kg_deps:
  def:harmonic-analysis-abstract-harmonic-analysis: []
  thm:harmonic-analysis-abstract-harmonic-analysis-test:
    - def:harmonic-analysis-abstract-harmonic-analysis
exports:
  - def:harmonic-analysis-abstract-harmonic-analysis
  - thm:harmonic-analysis-abstract-harmonic-analysis-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

What must a learner know to use abstract harmonic analysis as harmonic analysis rather
than as a memorized label?

## Objections

One objection says formulas are enough. Another says theorem names can be used
without stating hypotheses. A third says convergence modes, endpoint cases, and
normalizations can be repaired after the computation.

## On The Contrary

Harmonic-analysis methods work only when the domain, normalization, function
space, and theorem output are explicit.

## Main Answer

> [!def] Abstract Harmonic Analysis {#def:harmonic-analysis-abstract-harmonic-analysis}
> A locally compact abelian group G has Haar measure: a nonzero translation-invariant measure, unique up to scale. A character is a continuous homomorphism `gamma:G->T`. The dual group `G_hat` is the character group. For integrable f, `hat f(gamma)=integral_G f(x)conjugate(gamma(x)) dx` after Haar normalization.

> [!thm] Abstract Harmonic Analysis Working Test {#thm:harmonic-analysis-abstract-harmonic-analysis-test}
> Finite abelian groups, Z, T, Rn, and products fit one character framework. With compatible Haar measures, inversion and Plancherel hold in the LCA setting. Key dualities are `Z_hat=T`, `T_hat=Z`, `R_hat=R`, and finite cyclic groups dual to themselves. Banach algebra methods reinterpret convolution and lead toward Wiener Tauberian and spectral synthesis.
> [!proof]
> Characters diagonalize translations. Haar measure supplies invariant integration for orthogonality. Finite groups reduce to character tables; compact groups use discrete duals; noncompact groups require integration over the dual. Pontryagin duality identifies G with its double dual under standard hypotheses.

Source alignment: Murphy 4; Pereyra-Ward 6.9; Katznelson VII-VIII.

Load-bearing ideas:

- locally compact abelian groups
- Haar measure
- characters
- dual group
- finite, compact, and LCA transforms
- Pontryagin duality
- Banach algebra and Tauberian outlook

## Working Method

1. State the domain and normalization.
2. State the function space and hypotheses.
3. Choose the representation or operator theorem.
4. Perform the computation or estimate.
5. Verify the output in the original variables.

## Worked Examples

> [!example] Describe characters of C3. {#ex:11-abstract-harmonic-analysis-c3}
> **Problem.** Describe characters of C3.
>
> **Setup.** Write C3 as `{0,1,2}` and `omega=e^{2pi i/3}`.
>
> **Steps.**
> 1. Define `gamma_j(k)=omega^{jk}` for j=0,1,2.
> 2. Check homomorphism.
> 3. Use the three characters as basis.
>
> **Answer.** The dual has three characters and is isomorphic to C3.
>
> **Check.** The count matches the group order.

> [!example] Compare duals of Z, T, and R. {#ex:11-abstract-harmonic-analysis-duals}
> **Problem.** Compare duals of Z, T, and R.
>
> **Setup.** Use continuous characters.
>
> **Steps.**
> 1. Z characters are determined by image of 1 in T.
> 2. T characters are integer modes.
> 3. R characters are `x->e^{2pi i x xi}`.
>
> **Answer.** `Z_hat=T`, `T_hat=Z`, `R_hat=R`.
>
> **Check.** Compact/discrete swap is the main lesson.

## Practice Prompts

- Define Haar measure.
- Why state Haar normalization?
- Show characters of Z are determined by one unit complex number.
- Why does convolution become multiplication on an LCA group?
- A solution treats the dual of T as T. Correct it.

## Common Failure Mode

The common failure is to use a keyword before verifying the space where the
keyword is legal. Repair it by writing:
`domain + normalization + function class + theorem output + endpoint behavior`.

## Replies

To the first objection: formulas are part of the method, but hypotheses decide
whether they describe functions, L2 limits, distributions, or operators. To the
second: theorem names carry side conditions. To the third: endpoints and
normalizations change the answer, so they must be fixed before computing.

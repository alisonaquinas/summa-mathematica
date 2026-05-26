---
title: Fourier Transform
status: tested
sources:
  - harmonic-analysis-repo-derived ch.2
kg_deps:
  def:harmonic-analysis-fourier-transform: []
  thm:harmonic-analysis-fourier-transform-test:
    - def:harmonic-analysis-fourier-transform
    - 01-fourier-series
exports:
  - def:harmonic-analysis-fourier-transform
  - thm:harmonic-analysis-fourier-transform-test
  - def:02-fourier-transform:1
  - def:02-fourier-transform:2
  - def:02-fourier-transform:3
  - def:02-fourier-transform:4
  - thm:02-fourier-transform:1
  - thm:02-fourier-transform:2
  - thm:02-fourier-transform:3
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

What changes when frequency becomes continuous rather than indexed by integers?

## Objections

One objection says the familiar formula is enough. Another says theorem names can be used without restating their hypotheses. A third says endpoint cases, constants, and topology can be repaired after the computation.

## On The Contrary

The Euclidean transform is not one theorem; it is a family of compatible theorems on `L1`, Schwartz space, `L2`, and tempered distributions.

## Main Answer

> [!def] Fourier Transform {#def:harmonic-analysis-fourier-transform}
> This chapter studies Euclidean Fourier transform, inversion, Plancherel, transform pairs, Poisson summation, and PDE diagonalization. The working object is not a bare formula; it is a formula plus domain, measure normalization, function space, and output type.

> [!thm] Fourier Transform Working Test {#thm:harmonic-analysis-fourier-transform-test}
> A solution in this chapter is valid when it identifies the object, applies a theorem with its real hypotheses, performs the estimate or computation, and returns an answer in the original variables.
> [!proof]
> The proof strategy is local to fourier transform: choose the correct representation, use the structural estimate, and check the endpoint or normalization before interpreting the result.

Source alignment: Murphy 2.5-2.8 supplies the transform and PDE route; Pereyra-Ward 7-8 supplies pedagogical transform pairs and wavelet preparation; Katznelson VI supplies the classical rigor.

### Load-Bearing Objects

> [!def] Transform convention {#def:02-fourier-transform:1}
> `hat f(xi)=integral_Rn f(x)e^{-2 pi i x dot xi} dx`; inversion uses `e^{2 pi i x dot xi}`.

> [!def] Schwartz class {#def:02-fourier-transform:2}
> Rapid decay and all derivatives decay; this is the safest space for calculation and integration by parts.

> [!def] Plancherel extension {#def:02-fourier-transform:3}
> The transform extends from `S` to a unitary map on `L2` after completion.

> [!def] Poisson summation {#def:02-fourier-transform:4}
> For good `f`, sampling in physical space is tied to periodizing in frequency.

### Theorem Shelf

> [!thm] Inversion {#thm:02-fourier-transform:1}
> If `f` and `hat f` are integrable, the inverse transform recovers `f` at continuity points; on `S`, recovery is pointwise and stable.

> [!thm] Plancherel {#thm:02-fourier-transform:2}
> `||hat f||_2=||f||_2`; the transform is unitary on `L2` but values of `hat f(xi)` need not be pointwise meaningful.

> [!thm] Differentiation rules {#thm:02-fourier-transform:3}
> Derivatives become polynomial multipliers: `widehat{partial_j f}=2 pi i xi_j hat f` under this convention.

### Proof Architecture

- Prove inversion first on Schwartz functions by inserting a Gaussian approximate identity in frequency.
- Extend to `L2` by density and the isometry identity, not by pointwise integrals.
- Use distributional pairing when neither side is a classical function.

### Working Method

1. State the domain and normalization.
2. State the object class and hypotheses.
3. Choose the representation or operator theorem.
4. Perform the computation, estimate, or limiting argument.
5. Verify the output in the original variables.

## Worked Examples

> [!example] Compute the transform of `e^{-pi x^2}`. {#ex:02-fourier-transform-gaussian}
> **Problem.** Compute the transform of `e^{-pi x^2}`.
>
> **Setup.** Use the chosen `2pi` convention.
>
> **Steps.**
> 1. Differentiate the integral with respect to `xi` after justifying decay.
> 2. Solve the resulting first-order ODE for the transform.
> 3. Use value `hat f(0)=1` from the Gaussian integral.
>
> **Answer.** The transform is again `e^{-pi xi^2}`.
>
> **Check.** This self-duality depends on normalization.

> [!example] Solve `u_t=u_xx` on `R` for Schwartz initial data `f`. {#ex:02-fourier-transform-heat}
> **Problem.** Solve `u_t=u_xx` on `R` for Schwartz initial data `f`.
>
> **Setup.** Transform in `x`.
>
> **Steps.**
> 1. The PDE becomes `partial_t hat u=-4pi^2 xi^2 hat u`.
> 2. Solve the scalar ODE.
> 3. Invert the transform.
>
> **Answer.** `hat u(t,xi)=e^{-4pi^2 t xi^2}hat f(xi)`.
>
> **Check.** High frequencies decay faster, giving smoothing.

> [!example] Use Poisson summation to relate a Gaussian lattice sum to its dual sum. {#ex:02-fourier-transform-poisson-summation}
> **Problem.** Use Poisson summation to relate a Gaussian lattice sum to its dual sum.
>
> **Setup.** Take `g_a(x)=e^{-pi a x^2}` with `a>0`.
>
> **Steps.**
> 1. Compute `hat g_a(xi)=a^{-1/2}e^{-pi xi^2/a}`.
> 2. Apply the summation formula in the Schwartz setting.
> 3. Track the scale factor.
>
> **Answer.** `sum_n e^{-pi a n^2}=a^{-1/2}sum_k e^{-pi k^2/a}`.
>
> **Check.** This is a theorem about a good test function, not arbitrary samples.

> [!example] Why does Plancherel not give pointwise values of `hat f` for every `L2` function? {#ex:02-fourier-transform-l2}
> **Problem.** Why does Plancherel not give pointwise values of `hat f` for every `L2` function?
>
> **Setup.** The transform is defined by completion.
>
> **Steps.**
> 1. Approximate `f` in `L2` by Schwartz functions.
> 2. Take the `L2` limit of their transforms.
> 3. Observe that representatives can differ on null sets.
>
> **Answer.** Plancherel gives an equivalence class in frequency space.
>
> **Check.** Use additional hypotheses for pointwise inversion.

## Edge Cases And Repairs

Never apply the `L1` inversion formula to a function known only to be `L2`. Move through Schwartz approximation or distributional pairing instead.

## Verification Lab

- Write the transform convention.
- Identify the space of `f`.
- Choose inversion, Plancherel, or distribution pairing.
- Check all constants in multiplier formulas.

## Practice Prompts

- Compute the transform of a translated Schwartz function in this convention.
- Prove the derivative multiplier rule for Schwartz functions.
- State inversion hypotheses for `L1` data and contrast them with Plancherel.
- Use a Gaussian to derive the heat kernel on `R`.
- Diagnose the error: `f in L2`, so `hat f(xi)` is an absolutely convergent integral.

## Common Failure Mode

The common failure is to use a keyword before verifying the space where the keyword is legal. Repair it by writing: `domain + normalization + function class + theorem output + endpoint behavior`.

## Replies

To the first objection: formulas are part of the method, but hypotheses decide whether they describe functions, norm limits, distributions, or operators. To the second: theorem names carry side conditions. To the third: endpoints and normalizations change the answer, so they must be fixed before computing.

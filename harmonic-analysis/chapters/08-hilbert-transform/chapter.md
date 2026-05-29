---
title: Hilbert Transform
status: tested
sources:
  - harmonic-analysis-repo-derived ch.8
kg_deps:
  def:harmonic-analysis-hilbert-transform: []
  thm:harmonic-analysis-hilbert-transform-test:
    - def:harmonic-analysis-hilbert-transform
    - 07-singular-integrals
exports:
  - def:harmonic-analysis-hilbert-transform
  - thm:harmonic-analysis-hilbert-transform-test
  - def:08-hilbert-transform:1
  - def:08-hilbert-transform:2
  - def:08-hilbert-transform:3
  - def:08-hilbert-transform:4
  - thm:08-hilbert-transform:1
  - thm:08-hilbert-transform:2
  - thm:08-hilbert-transform:3
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

Why is the Hilbert transform the test case for singular-integral thinking?

## Objections

One objection says the familiar formula is enough. Another says theorem names can be used without restating their hypotheses. A third says endpoint cases, constants, and topology can be repaired after the computation.

## On The Contrary

The Hilbert transform is simple enough to compute and singular enough to expose every endpoint mistake.

## Main Answer

> [!def] Hilbert Transform {#def:harmonic-analysis-hilbert-transform}
> This chapter studies real-line and circle Hilbert transforms, principal values, multipliers, conjugate functions, endpoints, and Hardy-space boundaries. The working object is not a bare formula; it is a formula plus domain, measure normalization, function space, and output type.

> [!thm] Hilbert Transform Working Test {#thm:harmonic-analysis-hilbert-transform-test}
> A solution in this chapter is valid when it identifies the object, applies a theorem with its real hypotheses, performs the estimate or computation, and returns an answer in the original variables.
> [!proof]
> The proof strategy is local to hilbert transform: choose the correct representation, use the structural estimate, and check the endpoint or normalization before interpreting the result.

Source alignment: Katznelson III supplies conjugate-function and classical boundary material; Pereyra-Ward 6.8 and 8.7 supply computational projects; Murphy 6-7 supplies singular-integral and multiplier framing.

### Load-Bearing Objects

> [!def] Real-line Hilbert transform {#def:08-hilbert-transform:1}
> `Hf(x)=pv (1/pi) integral f(y)/(x-y) dy`.

> [!def] Multiplier {#def:08-hilbert-transform:2}
> Under the book convention, the multiplier is `-i sign(xi)`.

> [!def] Circle version {#def:08-hilbert-transform:3}
> On `T`, positive and negative Fourier modes are multiplied by opposite imaginary signs; constants map to zero.

> [!def] Hardy boundary link {#def:08-hilbert-transform:4}
> Hilbert transform pairs boundary real and imaginary parts for analytic functions under appropriate hypotheses.

### Theorem Shelf

> [!thm] L2 boundedness {#thm:08-hilbert-transform:1}
> On `L2`, multiplier modulus one away from zero gives boundedness and `H^2=-I` on the zero-mean real-line model.

> [!thm] Lp boundedness {#thm:08-hilbert-transform:2}
> Calderon-Zygmund theory gives boundedness for `1<p<infinity`.

> [!thm] Endpoint boundary {#thm:08-hilbert-transform:3}
> `H` is not strong type `(1,1)` or `L_infinity -> L_infinity`; endpoint replacements use weak type, BMO, or Hardy-space language.

### Proof Architecture

- `L2` is multiplier theory: bounded multiplier gives bounded operator by Plancherel.
- `Lp` uses the kernel `1/(pi x)`, principal-value truncations, cancellation, and the Calderon-Zygmund theorem.
- Hardy-space statements require nontangential boundary limits and cannot be inferred from formal Fourier signs alone.

### Working Method

1. State the domain and normalization.
2. State the object class and hypotheses.
3. Choose the representation or operator theorem.
4. Perform the computation, estimate, or limiting argument.
5. Verify the output in the original variables.

## Worked Examples

> [!example] Compute `H(cos t)` on `T`. {#ex:08-hilbert-transform-cosine}
> **Problem.** Compute `H(cos t)` on `T`.
>
> **Setup.** Use `cos t=(e^{it}+e^{-it})/2` and circle multipliers.
>
> **Steps.**
> 1. Apply the multiplier `-i` to the positive frequency mode.
> 2. Apply the multiplier `i` to the negative frequency mode.
> 3. Combine the two transformed modes and simplify using the sine identity.
>
> **Answer.** `H(cos t)=sin t` under this sign convention.
>
> **Check.** Some books choose the opposite sign; always verify convention.

> [!example] Compute `H` of `1_[a,b]` for `x` outside `[a,b]`. {#ex:08-hilbert-transform-interval}
> **Problem.** Compute `H` of `1_[a,b]` for `x` outside `[a,b]`.
>
> **Setup.** No principal-value singularity is crossed outside the interval.
>
> **Steps.**
> 1. Integrate `(1/pi)int_a^b (x-y)^{-1}dy` when `x` is outside the support.
> 2. Antidifferentiate in `y`, remembering that the derivative of `log|x-y|` has a sign.
> 3. Keep the log absolute values so the formula remains meaningful on both sides of the interval.
>
> **Answer.** `H1_[a,b](x)=(1/pi) log |(x-a)/(x-b)|` for outside points.
>
> **Check.** Inside the interval, principal value is needed.

> [!example] Why does bounded data not necessarily transform to bounded data? {#ex:08-hilbert-transform-endpoint}
> **Problem.** Why does bounded data not necessarily transform to bounded data?
>
> **Setup.** Use endpoint theory.
>
> **Steps.**
> 1. The Calderon-Zygmund range is `1<p<infinity`.
> 2. `p=infinity` is replaced by BMO control.
> 3. Logarithmic singularities appear even from interval indicators.
>
> **Answer.** Hilbert transform has endpoint substitutes, not strong `L_infinity` boundedness.
>
> **Check.** Do not extrapolate from `L2`.

> [!example] Explain the conjugate-function link for analytic boundary data. {#ex:08-hilbert-transform-hardy}
> **Problem.** Explain the conjugate-function link for analytic boundary data.
>
> **Setup.** Start with analytic functions in the disk.
>
> **Steps.**
> 1. Real and imaginary boundary components have linked Fourier modes.
> 2. The Hilbert transform supplies the conjugate component after fixing the constant.
> 3. Hardy-space hypotheses control boundary limits.
>
> **Answer.** Hilbert transform is the boundary conjugation operator up to constants and signs.
>
> **Check.** This is a boundary theorem, not arbitrary pointwise integration.

## Solved Proof Practice

**Principal value for an interval.** For `f=1_[a,b]` and `x` outside `[a,b]`, compute `Hf(x)=(1/pi) int_a^b (x-y)^{-1}dy = (1/pi) log(|x-a|/|x-b|)`. For `x` inside the interval, remove `(x-epsilon,x+epsilon)` and take the symmetric principal value; the same logarithmic expression records the one-sided endpoint blow-up. The logarithm comes from the antiderivative of `(x-y)^{-1}`, not from Fourier coefficients.

**Endpoint replacement.** Plancherel proves `||Hf||_2=||f||_2` because the multiplier has modulus one. That Hilbert-space proof does not control `L1` or `L_infinity`. The correct endpoint posture is weak type or Hardy-space substitutes near `L1`, and `L_infinity` mapping into BMO rather than into `L_infinity`.

## Edge Cases And Repairs

Principal value domain matters. A formula valid away from support may fail inside support unless the symmetric limit exists.

## Verification Lab

- Choose real line or circle.
- State sign convention.
- Use multiplier for `L2`, Calderon-Zygmund for `Lp`, and endpoint substitutes for `p=1,infinity`.
- Check constants and zero modes.

## Practice Prompts

- Compute the Hilbert transform of `sin t` on `T` with the chapter convention.
- Use the multiplier to prove `L2` boundedness.
- Explain why interval indicators produce logarithms.
- State the endpoint replacement for `L_infinity` boundedness.
- Diagnose the error: because `|-i sign(xi)|=1`, the Hilbert transform is bounded on every endpoint space.

## Common Failure Mode

The common failure is to use a keyword before verifying the space where the keyword is legal. Repair it by writing: `domain + normalization + function class + theorem output + endpoint behavior`.

## Replies

To the first objection: formulas are part of the method, but hypotheses decide whether they describe functions, norm limits, distributions, or operators. To the second: theorem names carry side conditions. To the third: endpoints and normalizations change the answer, so they must be fixed before computing.

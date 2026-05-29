---
title: Singular Integrals
status: tested
sources:
  - harmonic-analysis-repo-derived ch.7
kg_deps:
  def:harmonic-analysis-singular-integrals: []
  thm:harmonic-analysis-singular-integrals-test:
    - def:harmonic-analysis-singular-integrals
    - 05-l2-methods
    - 06-maximal-functions
exports:
  - def:harmonic-analysis-singular-integrals
  - thm:harmonic-analysis-singular-integrals-test
  - def:07-singular-integrals:1
  - def:07-singular-integrals:2
  - def:07-singular-integrals:3
  - def:07-singular-integrals:4
  - thm:07-singular-integrals:1
  - thm:07-singular-integrals:2
  - thm:07-singular-integrals:3
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

When can a divergent-looking integral still define a bounded operator?

## Objections

One objection says the familiar formula is enough. Another says theorem names can be used without restating their hypotheses. A third says endpoint cases, constants, and topology can be repaired after the computation.

## On The Contrary

A singular integral works because size, smoothness, and cancellation are checked together.

## Main Answer

> [!def] Singular Integrals {#def:harmonic-analysis-singular-integrals}
> This chapter studies Calderon-Zygmund kernels, principal values, cancellation, decomposition, Mihlin multipliers, and Littlewood-Paley square functions. The working object is not a bare formula; it is a formula plus domain, measure normalization, function space, and output type.

> [!thm] Singular Integrals Working Test {#thm:harmonic-analysis-singular-integrals-test}
> A solution in this chapter is valid when it identifies the object, applies a theorem with its real hypotheses, performs the estimate or computation, and returns an answer in the original variables.
> [!proof]
> The proof strategy is local to singular integrals: choose the correct representation, use the structural estimate, and check the endpoint or normalization before interpreting the result.

Source alignment: Murphy 6.4 and 7.1-7.4 supply Calderon-Zygmund and multiplier theory; Katznelson III-IV supplies classical singular-integral background.

### Load-Bearing Objects

> [!def] Standard kernel {#def:07-singular-integrals:1}
> Away from zero, `|K(x)|<=C|x|^{-n}` and `|K(x-h)-K(x)|<=C|h|^alpha |x|^{-n-alpha}` when `|h|<=|x|/2`.

> [!def] Principal value operator {#def:07-singular-integrals:2}
> `Tf(x)=lim_{epsilon->0} integral_{|x-y|>epsilon} K(x-y)f(y)dy` when the limit exists.

> [!def] Cancellation {#def:07-singular-integrals:3}
> Mean-zero behavior on annuli or the sphere prevents pure size from causing logarithmic divergence.

> [!def] Mihlin multiplier {#def:07-singular-integrals:4}
> A Fourier multiplier `m(xi)` with derivative bounds `|partial^beta m(xi)|<=C_beta |xi|^{-|beta|}`.

### Theorem Shelf

> [!thm] Calderon-Zygmund theorem {#thm:07-singular-integrals:1}
> An operator bounded on `L2` with a standard kernel is bounded on `Lp` for `1<p<infinity` and weak type `(1,1)` under standard hypotheses.

> [!thm] Decomposition principle {#thm:07-singular-integrals:2}
> Split `f=g+b` at height `lambda`; good part is bounded in `L2`, bad part has mean-zero pieces on cubes.

> [!thm] Littlewood-Paley equivalence {#thm:07-singular-integrals:3}
> Dyadic frequency pieces yield square functions comparable to `Lp` norms for `1<p<infinity` in the standard setting.

### Proof Architecture

- Truncate the kernel, prove uniform bounds, then pass to limits in a space where convergence is justified.
- Calderon-Zygmund decomposition uses maximal cubes where averages are high; outside enlarged cubes, cancellation of each bad piece controls tails.
- Multiplier theorems convert derivative bounds in frequency into kernel smoothness in space.

### Working Method

1. State the domain and normalization.
2. State the object class and hypotheses.
3. Choose the representation or operator theorem.
4. Perform the computation, estimate, or limiting argument.
5. Verify the output in the original variables.

## Worked Examples

> [!example] Why is the Riesz transform a model singular integral? {#ex:07-singular-integrals-riesz}
> **Problem.** Why is the Riesz transform a model singular integral?
>
> **Setup.** Use multiplier `m_j(xi)=-i xi_j/|xi|` away from zero.
>
> **Steps.**
> 1. The multiplier is bounded on the sphere.
> 2. Derivative bounds have the correct homogeneity.
> 3. The associated kernel has cancellation and size `|x|^{-n}`.
>
> **Answer.** Riesz transforms fit the Calderon-Zygmund model.
>
> **Check.** The singularity at `xi=0` is handled by multiplier theory, not pointwise division.

> [!example] What does a Littlewood-Paley square function measure? {#ex:07-singular-integrals-littlewood-paley}
> **Problem.** What does a Littlewood-Paley square function measure?
>
> **Setup.** Decompose `f` into dyadic frequency bands `Delta_k f`.
>
> **Steps.**
> 1. Each piece measures one scale.
> 2. The square function sums scale energy pointwise.
> 3. Norm equivalence compares the square function to `f` in `Lp`.
>
> **Answer.** It measures distributed frequency energy across scales.
>
> **Check.** It is not just a finite-dimensional Pythagorean identity unless `p=2`.

> [!example] Verify a smoothness condition for a homogeneous kernel away from zero. {#ex:07-singular-integrals-smoothness}
> **Problem.** Verify a smoothness condition for a homogeneous kernel away from zero.
>
> **Setup.** Assume `|grad K(x)|<=C|x|^{-n-1}`.
>
> **Steps.**
> 1. Apply the mean value theorem to `K(x-h)-K(x)`.
> 2. Use `|h|<=|x|/2` so the segment stays away from zero.
> 3. Bound the denominator by a constant multiple of `|x|`.
>
> **Answer.** `|K(x-h)-K(x)|<=C'|h||x|^{-n-1}`.
>
> **Check.** The condition is local away from the singularity.

> [!example] Outline the bad part estimate in a Calderon-Zygmund decomposition. {#ex:07-singular-integrals-decomposition}
> **Problem.** Outline the bad part estimate in a Calderon-Zygmund decomposition.
>
> **Setup.** Let `b=sum b_Q` with each `b_Q` supported on `Q` and integral zero.
>
> **Steps.**
> 1. Exclude enlarged cubes so the evaluation point is separated from each bad cube.
> 2. Subtract the kernel at the cube center and use the zero integral of `b_Q`.
> 3. Use kernel smoothness times `||b_Q||_1` to get a summable tail, then sum over cubes.
>
> **Answer.** Cancellation turns the bad part into a summable tail estimate.
>
> **Check.** Without zero mean, size alone gives the wrong bound.

## Solved Proof Practice

**Bad-cube tail estimate.** For a bad cube `Q`, write `b_Q` with support in `Q`, integral zero, and center `c_Q`. Outside an enlarged cube, `Tb_Q(x)=int_Q [K(x-y)-K(x-c_Q)]b_Q(y)dy`. Kernel smoothness gives `|K(x-y)-K(x-c_Q)| <= C ell(Q)^alpha |x-c_Q|^{-n-alpha}`. Integrating in `x` outside the enlargement gives a constant independent of `Q`, so `int_{(Q*)^c}|Tb_Q| <= C||b_Q||_1`. Summing uses `sum_Q ||b_Q||_1 <= C||f||_1`.

**Mihlin check for a Riesz multiplier.** For `m_j(xi)=xi_j/|xi|`, `m_j` is homogeneous of degree zero away from the origin. Each derivative of order `|beta|` is homogeneous of degree `-|beta|`, hence on the unit sphere it is bounded and on every annulus it obeys `|partial^beta m_j(xi)| <= C_beta |xi|^{-|beta|}`. This is exactly the derivative scaling required by the Mihlin condition away from `xi=0`.

## Edge Cases And Repairs

Principal value notation is not decoration. The truncation family, convergence mode, and operator domain must be stated.

## Verification Lab

- Check kernel size.
- Check kernel smoothness difference.
- Check cancellation or `L2` boundedness.
- Declare truncation and endpoint claim.
- Use decomposition or multiplier theorem with exact `p` range.

## Practice Prompts

- State size and smoothness bounds for a standard kernel.
- Use the mean value theorem to prove a kernel smoothness estimate.
- Explain how bad cubes gain cancellation in the decomposition.
- Verify Mihlin derivative scaling for `xi_j/|xi|` away from zero.
- Diagnose the error: `|K(x)|<=C|x|^{-n}` alone proves boundedness of `Tf` on every `Lp`.

## Common Failure Mode

The common failure is to use a keyword before verifying the space where the keyword is legal. Repair it by writing: `domain + normalization + function class + theorem output + endpoint behavior`.

## Replies

To the first objection: formulas are part of the method, but hypotheses decide whether they describe functions, norm limits, distributions, or operators. To the second: theorem names carry side conditions. To the third: endpoints and normalizations change the answer, so they must be fixed before computing.

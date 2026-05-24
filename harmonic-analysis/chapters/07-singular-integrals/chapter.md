---
title: Singular Integrals
status: tested
sources:
  - harmonic-analysis-repo-derived ch.7
kg_deps:
  def:harmonic-analysis-singular-integrals: []
  thm:harmonic-analysis-singular-integrals-test:
    - def:harmonic-analysis-singular-integrals
exports:
  - def:harmonic-analysis-singular-integrals
  - thm:harmonic-analysis-singular-integrals-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

What must a learner know to use singular integrals as harmonic analysis rather
than as a memorized label?

## Objections

One objection says formulas are enough. Another says theorem names can be used
without stating hypotheses. A third says convergence modes, endpoint cases, and
normalizations can be repaired after the computation.

## On The Contrary

Harmonic-analysis methods work only when the domain, normalization, function
space, and theorem output are explicit.

## Main Answer

> [!def] Singular Integrals {#def:harmonic-analysis-singular-integrals}
> A Calderon-Zygmund kernel is singular near the diagonal but satisfies size such as `|K(x,y)|<=C/|x-y|^n` and smoothness differences away from the diagonal. Operators are interpreted by principal values or by an L2-bounded operator agreeing with the kernel off support.

> [!thm] Singular Integrals Working Test {#thm:harmonic-analysis-singular-integrals-test}
> A standard Calderon-Zygmund operator bounded on L2 extends to weak type (1,1) and bounded maps on Lp for `1<p<infinity`. Mihlin multiplier estimates are a main source: enough scale-invariant derivative bounds on m imply Lp boundedness of `inverseFT(m hat f)`.
> [!proof]
> Calderon-Zygmund decomposition splits f into bounded good part and mean-zero bad pieces. L2 handles the good part. Kernel smoothness and cancellation control the bad part away from selected cubes. Interpolation gives the full p range.

Source alignment: Murphy 6.4 and 7.1-7.4; Katznelson III-IV.

Load-bearing ideas:

- principal value operators
- Calderon-Zygmund kernels
- size and smoothness conditions
- cancellation
- weak type and Lp boundedness
- Mihlin multipliers
- Littlewood-Paley square functions

## Working Method

1. State the domain and normalization.
2. State the function space and hypotheses.
3. Choose the representation or operator theorem.
4. Perform the computation or estimate.
5. Verify the output in the original variables.

## Worked Examples

> [!example] Why is the Riesz transform a model singular integral? {#ex:07-singular-integrals-riesz}
> **Problem.** Why is the Riesz transform a model singular integral?
>
> **Setup.** Its multiplier is `-i xi_j/|xi|`.
>
> **Steps.**
> 1. Plancherel gives L2 boundedness.
> 2. Mihlin derivative bounds hold on annuli.
> 3. The kernel has principal-value cancellation.
>
> **Answer.** It is Lp bounded for `1<p<infinity`.
>
> **Check.** The singularity is controlled by cancellation, not absolute integrability.

> [!example] What does a Littlewood-Paley square function measure? {#ex:07-singular-integrals-littlewood-paley}
> **Problem.** What does a Littlewood-Paley square function measure?
>
> **Setup.** Use dyadic pieces `P_k f`.
>
> **Steps.**
> 1. Localize to frequency annuli.
> 2. Form `(sum |P_k f|^2)^{1/2}`.
> 3. Compare its Lp norm with `||f||_p`.
>
> **Answer.** It measures energy by frequency scale.
>
> **Check.** This is scale analysis, not pointwise Fourier summation.

## Practice Prompts

- State a kernel size condition.
- Why is cancellation needed?
- Use Plancherel for bounded multipliers.
- Which theorem fits smooth dyadic multiplier bounds?
- Why can absolute integration of a singular kernel fail?

## Common Failure Mode

The common failure is to use a keyword before verifying the space where the
keyword is legal. Repair it by writing:
`domain + normalization + function class + theorem output + endpoint behavior`.

## Replies

To the first objection: formulas are part of the method, but hypotheses decide
whether they describe functions, L2 limits, distributions, or operators. To the
second: theorem names carry side conditions. To the third: endpoints and
normalizations change the answer, so they must be fixed before computing.

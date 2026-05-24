---
title: Hilbert Transform
status: tested
sources:
  - harmonic-analysis-repo-derived ch.8
kg_deps:
  def:harmonic-analysis-hilbert-transform: []
  thm:harmonic-analysis-hilbert-transform-test:
    - def:harmonic-analysis-hilbert-transform
exports:
  - def:harmonic-analysis-hilbert-transform
  - thm:harmonic-analysis-hilbert-transform-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

What must a learner know to use hilbert transform as harmonic analysis rather
than as a memorized label?

## Objections

One objection says formulas are enough. Another says theorem names can be used
without stating hypotheses. A third says convergence modes, endpoint cases, and
normalizations can be repaired after the computation.

## On The Contrary

Harmonic-analysis methods work only when the domain, normalization, function
space, and theorem output are explicit.

## Main Answer

> [!def] Hilbert Transform {#def:harmonic-analysis-hilbert-transform}
> On R, `Hf(x)=p.v. (1/pi) integral f(t)/(x-t) dt`. On the Fourier side the multiplier is `-i sign(xi)`. On T, `H(e^{int})=-i sign(n)e^{int}` and the zero mode is sent to 0.

> [!thm] Hilbert Transform Working Test {#thm:harmonic-analysis-hilbert-transform-test}
> H is bounded on L2 because its multiplier has modulus one away from zero. Calderon-Zygmund theory gives Lp boundedness for `1<p<infinity` and weak endpoint control. On T, H sends cosine modes to sine modes and sine modes to negative cosine modes under this convention.
> [!proof]
> Compute the Fourier transform of the principal-value kernel `1/(pi x)` as `-i sign(xi)`. Plancherel gives L2 boundedness. The odd kernel has Calderon-Zygmund size, smoothness, and cancellation, giving Lp bounds.

Source alignment: Katznelson III; Pereyra-Ward 6.8 and 8.7 project material; Murphy 6-7.

Load-bearing ideas:

- principal value formula
- multiplier -i sign(xi)
- L2 and Lp boundedness
- conjugate function on T
- Hardy spaces
- interval example

## Working Method

1. State the domain and normalization.
2. State the function space and hypotheses.
3. Choose the representation or operator theorem.
4. Perform the computation or estimate.
5. Verify the output in the original variables.

## Worked Examples

> [!example] Compute H(cos t) on T. {#ex:08-hilbert-transform-cosine}
> **Problem.** Compute H(cos t) on T.
>
> **Setup.** Use complex modes.
>
> **Steps.**
> 1. Write cos as `(e^{it}+e^{-it})/2`.
> 2. Apply `-i sign(n)`.
> 3. Recombine.
>
> **Answer.** `H(cos t)=sin t`.
>
> **Check.** The zero mode is absent and the convention is stated.

> [!example] Compute H of `1_[a,b]` for x outside [a,b]. {#ex:08-hilbert-transform-interval}
> **Problem.** Compute H of `1_[a,b]` for x outside [a,b].
>
> **Setup.** No singularity occurs outside the interval.
>
> **Steps.**
> 1. Integrate `(1/pi) integral_a^b 1/(x-t) dt`.
> 2. Use antiderivative `-log|x-t|`.
> 3. Simplify endpoints.
>
> **Answer.** `(1/pi) log |(x-a)/(x-b)|`.
>
> **Check.** Log blow-up near endpoints signals the singular operator.

## Practice Prompts

- What is H(sin t)?
- Why does H kill constants on T?
- Use the multiplier to prove L2 boundedness.
- Why is H both a multiplier and a singular integral?
- A solution says H is undefined on support of f. Correct it.

## Common Failure Mode

The common failure is to use a keyword before verifying the space where the
keyword is legal. Repair it by writing:
`domain + normalization + function class + theorem output + endpoint behavior`.

## Replies

To the first objection: formulas are part of the method, but hypotheses decide
whether they describe functions, L2 limits, distributions, or operators. To the
second: theorem names carry side conditions. To the third: endpoints and
normalizations change the answer, so they must be fixed before computing.

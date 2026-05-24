---
title: Fourier Series
status: tested
sources:
  - harmonic-analysis-repo-derived ch.1
kg_deps:
  def:harmonic-analysis-fourier-series: []
  thm:harmonic-analysis-fourier-series-test:
    - def:harmonic-analysis-fourier-series
exports:
  - def:harmonic-analysis-fourier-series
  - thm:harmonic-analysis-fourier-series-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

What must a learner know to use fourier series as harmonic analysis rather
than as a memorized label?

## Objections

One objection says formulas are enough. Another says theorem names can be used
without stating hypotheses. A third says convergence modes, endpoint cases, and
normalizations can be repaired after the computation.

## On The Contrary

Harmonic-analysis methods work only when the domain, normalization, function
space, and theorem output are explicit.

## Main Answer

> [!def] Fourier Series {#def:harmonic-analysis-fourier-series}
> On T = R/(2 pi Z), the Fourier coefficient of f in L1(T) is `hat f(n) = (1/2pi) integral_0^{2pi} f(t)e^{-int} dt`. The partial sum is `S_N f(t)=sum_{|n|<=N} hat f(n)e^{int}`. In L2 this is orthogonal projection onto trigonometric modes; in L1 it is convolution with the Dirichlet kernel.

> [!thm] Fourier Series Working Test {#thm:harmonic-analysis-fourier-series-test}
> The exponentials `e^{int}` are orthonormal in L2(T). If f is in L2(T), then `S_N f` converges to f in L2 and Parseval holds. If f is continuous, Fejer means converge uniformly to f. At a jump with one-sided limits, Fejer means converge to the midpoint, while ordinary partial sums may show Gibbs overshoot.
> [!proof]
> Orthogonality comes from integrating `e^{i(n-m)t}` over one period. Completeness gives L2 convergence and Parseval. Fejer kernels are positive approximate identities: mass one, bounded L1 norm, and tail mass tending to zero. The Dirichlet kernel is oscillatory and its L1 norm grows, explaining partial-sum instability.

Source alignment: Murphy 2.1-2.4; Pereyra-Ward 1, 3-5; Katznelson I-II.

Load-bearing ideas:

- Fourier coefficients on T
- orthogonality of exponentials
- partial sums and Dirichlet kernels
- Fejer/Cesaro and Poisson/Abel summability
- pointwise, uniform, L2, and Lp convergence
- Gibbs phenomenon

## Working Method

1. State the domain and normalization.
2. State the function space and hypotheses.
3. Choose the representation or operator theorem.
4. Perform the computation or estimate.
5. Verify the output in the original variables.

## Worked Examples

> [!example] Find the nonzero Fourier coefficients of `cos(2t)+3 sin(t)`. {#ex:01-fourier-series-coefficients}
> **Problem.** Find the nonzero Fourier coefficients of `cos(2t)+3 sin(t)`.
>
> **Setup.** Rewrite with exponentials.
>
> **Steps.**
> 1. Use `cos(2t)=(e^{2it}+e^{-2it})/2`.
> 2. Use `sin(t)=(e^{it}-e^{-it})/(2i)`.
> 3. Read coefficients of each mode.
>
> **Answer.** `hat f(2)=hat f(-2)=1/2`, `hat f(1)=-3i/2`, `hat f(-1)=3i/2`, others zero.
>
> **Check.** Recombining gives the original trigonometric polynomial.

> [!example] A periodic step has left limit 0 and right limit 2 at t=0. What do Fejer means approach there? {#ex:01-fourier-series-fejer}
> **Problem.** A periodic step has left limit 0 and right limit 2 at t=0. What do Fejer means approach there?
>
> **Setup.** Use Fejer summability, not ordinary partial sums.
>
> **Steps.**
> 1. Identify the one-sided limits.
> 2. Average them.
> 3. Separate this claim from Gibbs behavior of partial sums.
>
> **Answer.** The limit is `(0+2)/2=1`.
>
> **Check.** The theorem used is Cesaro/Fejer convergence at a jump.

## Practice Prompts

- Compute the Fourier coefficients of `2+4 cos t - sin(3t)`.
- Why does L2 convergence not imply convergence at a named point?
- Derive orthogonality of `e^{int}` and `e^{imt}`.
- For continuous periodic f, choose a stable uniform approximation method.
- A solution says Gibbs disappears because coefficients tend to zero. Find the error.

## Common Failure Mode

The common failure is to use a keyword before verifying the space where the
keyword is legal. Repair it by writing:
`domain + normalization + function class + theorem output + endpoint behavior`.

## Replies

To the first objection: formulas are part of the method, but hypotheses decide
whether they describe functions, L2 limits, distributions, or operators. To the
second: theorem names carry side conditions. To the third: endpoints and
normalizations change the answer, so they must be fixed before computing.

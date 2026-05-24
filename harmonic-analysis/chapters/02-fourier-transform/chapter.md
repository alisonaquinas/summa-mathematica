---
title: Fourier Transform
status: tested
sources:
  - harmonic-analysis-repo-derived ch.2
kg_deps:
  def:harmonic-analysis-fourier-transform: []
  thm:harmonic-analysis-fourier-transform-test:
    - def:harmonic-analysis-fourier-transform
exports:
  - def:harmonic-analysis-fourier-transform
  - thm:harmonic-analysis-fourier-transform-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

What must a learner know to use fourier transform as harmonic analysis rather
than as a memorized label?

## Objections

One objection says formulas are enough. Another says theorem names can be used
without stating hypotheses. A third says convergence modes, endpoint cases, and
normalizations can be repaired after the computation.

## On The Contrary

Harmonic-analysis methods work only when the domain, normalization, function
space, and theorem output are explicit.

## Main Answer

> [!def] Fourier Transform {#def:harmonic-analysis-fourier-transform}
> This book uses `hat f(xi)=integral_R f(x)e^{-2 pi i x xi} dx` and inverse `f(x)=integral_R hat f(xi)e^{2 pi i x xi} dxi` when the hypotheses justify both integrals. In Rn use `x dot xi`. Outside L1, use Plancherel or tempered distributions rather than the divergent integral.

> [!thm] Fourier Transform Working Test {#thm:harmonic-analysis-fourier-transform-test}
> The Fourier transform maps S(Rn) bijectively to itself, sends derivatives to polynomial multipliers, sends convolution to multiplication, satisfies inversion on Schwartz functions and standard L1 classes, and extends uniquely to a unitary map on L2(Rn). For f in L1, `hat f` is continuous and vanishes at infinity.
> [!proof]
> Integration by parts gives derivative and decay rules on Schwartz functions. Fubini gives the convolution identity for L1 data. Inversion is proved first for good kernels or Gaussians, then by density. Plancherel follows from preservation of the inner product on a dense good class.

Source alignment: Murphy 2.5-2.8; Pereyra-Ward 7-8; Katznelson VI.

Load-bearing ideas:

- transform convention on R and Rn
- Schwartz class
- L1 inversion
- Plancherel on L2
- Riemann-Lebesgue lemma
- Poisson summation
- PDE multipliers

## Working Method

1. State the domain and normalization.
2. State the function space and hypotheses.
3. Choose the representation or operator theorem.
4. Perform the computation or estimate.
5. Verify the output in the original variables.

## Worked Examples

> [!example] Compute the transform of `e^{-pi x^2}`. {#ex:02-fourier-transform-gaussian}
> **Problem.** Compute the transform of `e^{-pi x^2}`.
>
> **Setup.** Use the convention that fixes the Gaussian.
>
> **Steps.**
> 1. Use the Gaussian integral.
> 2. Differentiate the transform equation to get the same ODE.
> 3. Use value 1 at xi=0.
>
> **Answer.** `hat g(xi)=e^{-pi xi^2}`.
>
> **Check.** The normalization is essential; other conventions change constants.

> [!example] Solve `u_t=u_xx` on R for Schwartz initial data f. {#ex:02-fourier-transform-heat}
> **Problem.** Solve `u_t=u_xx` on R for Schwartz initial data f.
>
> **Setup.** Transform in x.
>
> **Steps.**
> 1. Write `partial_t hat u=-4 pi^2 xi^2 hat u`.
> 2. Solve the scalar ODE.
> 3. Invert.
>
> **Answer.** `hat u(t,xi)=e^{-4 pi^2 xi^2 t}hat f(xi)`, so `u=G_t*f`.
>
> **Check.** At t=0 the multiplier is 1; for t>0 high frequencies are damped.

## Practice Prompts

- What is the transform of `f(x-a)`?
- Why state L1 or L2 before inversion?
- Prove `hat(f')(xi)=2 pi i xi hat f(xi)` for Schwartz f.
- Use the transform to solve `u_t=-u`.
- A solution computes the transform of `f=1` using the L1 integral. Diagnose.

## Common Failure Mode

The common failure is to use a keyword before verifying the space where the
keyword is legal. Repair it by writing:
`domain + normalization + function class + theorem output + endpoint behavior`.

## Replies

To the first objection: formulas are part of the method, but hypotheses decide
whether they describe functions, L2 limits, distributions, or operators. To the
second: theorem names carry side conditions. To the third: endpoints and
normalizations change the answer, so they must be fixed before computing.

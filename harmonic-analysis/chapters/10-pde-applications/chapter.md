---
title: PDE Applications
status: tested
sources:
  - harmonic-analysis-repo-derived ch.10
kg_deps:
  def:harmonic-analysis-pde-applications: []
  thm:harmonic-analysis-pde-applications-test:
    - def:harmonic-analysis-pde-applications
exports:
  - def:harmonic-analysis-pde-applications
  - thm:harmonic-analysis-pde-applications-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

What must a learner know to use pde applications as harmonic analysis rather
than as a memorized label?

## Objections

One objection says formulas are enough. Another says theorem names can be used
without stating hypotheses. A third says convergence modes, endpoint cases, and
normalizations can be repaired after the computation.

## On The Contrary

Harmonic-analysis methods work only when the domain, normalization, function
space, and theorem output are explicit.

## Main Answer

> [!def] PDE Applications {#def:harmonic-analysis-pde-applications}
> For constant-coefficient PDE on Rn or Tn, Fourier transform diagonalizes translation-invariant differential operators: derivatives become polynomial multipliers. A fundamental solution E satisfies `L E=delta`, so `Lu=f` becomes `u=E*f` when justified. Sobolev spaces encode weak solutions and energy estimates.

> [!thm] PDE Applications Working Test {#thm:harmonic-analysis-pde-applications-test}
> The heat equation has multiplier `e^{-4 pi^2 t |xi|^2}`, smoothing high frequencies for t>0. Poisson `-Delta u=f` has multiplier `(4 pi^2 |xi|^2)^{-1}` away from zero frequency, so mean-zero or compatibility conditions matter. Dispersive PDE require restriction and Strichartz estimates beyond pointwise multipliers.
> [!proof]
> Fourier transform converts constant-coefficient PDE into algebraic equations or ODEs in frequency. Multiplier bounds give Sobolev estimates. Heat smoothing follows from exponential high-frequency damping. Poisson gains two derivatives away from zero frequency. Dispersive estimates use oscillatory-integral decay.

Source alignment: Murphy 2.6 and 8-11, especially sharp Sobolev, restriction, Strichartz, and scattering topics.

Load-bearing ideas:

- heat, wave, Laplace, and Poisson equations
- fundamental solutions
- Sobolev weak formulations
- Fourier multipliers
- Littlewood-Paley estimates
- restriction and Strichartz outlook

## Working Method

1. State the domain and normalization.
2. State the function space and hypotheses.
3. Choose the representation or operator theorem.
4. Perform the computation or estimate.
5. Verify the output in the original variables.

## Worked Examples

> [!example] Show why heat smooths high frequencies. {#ex:10-pde-applications-heat}
> **Problem.** Show why heat smooths high frequencies.
>
> **Setup.** Transform `u_t=Delta u`.
>
> **Steps.**
> 1. Get `partial_t hat u=-4pi^2|xi|^2 hat u`.
> 2. Solve the ODE.
> 3. Read high-frequency damping.
>
> **Answer.** `hat u(t,xi)=e^{-4pi^2t|xi|^2}hat f(xi)`.
>
> **Check.** Smoothing starts only for t>0.

> [!example] Solve `-Delta u=f` on Tn by coefficients. {#ex:10-pde-applications-poisson}
> **Problem.** Solve `-Delta u=f` on Tn by coefficients.
>
> **Setup.** The zero mode is not invertible.
>
> **Steps.**
> 1. For k not zero, solve `4pi^2|k|^2 hat u(k)=hat f(k)`.
> 2. Require `hat f(0)=0`.
> 3. Normalize `hat u(0)=0`.
>
> **Answer.** `hat u(k)=hat f(k)/(4pi^2|k|^2)` for k not zero.
>
> **Check.** The zero mode is the solvability condition.

## Practice Prompts

- What is the multiplier for `partial_j`?
- Why can Fourier methods fail on bounded rough domains?
- Derive the heat multiplier.
- Explain the two-derivative gain for Poisson.
- A solution inverts `-Delta` on Tn without checking mean f. Fix it.

## Common Failure Mode

The common failure is to use a keyword before verifying the space where the
keyword is legal. Repair it by writing:
`domain + normalization + function class + theorem output + endpoint behavior`.

## Replies

To the first objection: formulas are part of the method, but hypotheses decide
whether they describe functions, L2 limits, distributions, or operators. To the
second: theorem names carry side conditions. To the third: endpoints and
normalizations change the answer, so they must be fixed before computing.

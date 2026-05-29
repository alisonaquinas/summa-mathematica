---
title: PDE Applications
status: tested
sources:
  - harmonic-analysis-repo-derived ch.10
kg_deps:
  def:harmonic-analysis-pde-applications: []
  thm:harmonic-analysis-pde-applications-test:
    - def:harmonic-analysis-pde-applications
    - 02-fourier-transform
    - 03-distributions
    - 09-sobolev-spaces
exports:
  - def:harmonic-analysis-pde-applications
  - thm:harmonic-analysis-pde-applications-test
  - def:10-pde-applications:1
  - def:10-pde-applications:2
  - def:10-pde-applications:3
  - def:10-pde-applications:4
  - thm:10-pde-applications:1
  - thm:10-pde-applications:2
  - thm:10-pde-applications:3
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does harmonic analysis turn PDE into multipliers without forgetting compatibility and estimates?

## Objections

One objection says the familiar formula is enough. Another says theorem names can be used without restating their hypotheses. A third says endpoint cases, constants, and topology can be repaired after the computation.

## On The Contrary

A Fourier solution is not complete until the multiplier, function space, compatibility condition, and returned estimate are checked.

## Main Answer

> [!def] PDE Applications {#def:harmonic-analysis-pde-applications}
> This chapter studies Fourier diagonalization of constant-coefficient PDE, heat and wave equations, fundamental solutions, Sobolev weak formulations, Littlewood-Paley estimates, restriction, Strichartz, and scattering boundaries. The working object is not a bare formula; it is a formula plus domain, measure normalization, function space, and output type.

> [!thm] PDE Applications Working Test {#thm:harmonic-analysis-pde-applications-test}
> A solution in this chapter is valid when it identifies the object, applies a theorem with its real hypotheses, performs the estimate or computation, and returns an answer in the original variables.
> [!proof]
> The proof strategy is local to pde applications: choose the correct representation, use the structural estimate, and check the endpoint or normalization before interpreting the result.

Source alignment: Murphy 2.6 and 8-11 supply the PDE arc: heat, sharp Sobolev, restriction, Strichartz, and scattering. The chapter teaches the core route and marks advanced dispersive theory as handoff material.

### Load-Bearing Objects

> [!def] Symbol {#def:10-pde-applications:1}
> A constant-coefficient operator `P(D)` becomes multiplication by `P(2pi i xi)` after Fourier transform.

> [!def] Fundamental solution {#def:10-pde-applications:2}
> A distribution `E` with `P(D)E=delta_0`; convolution with `E` solves `P(D)u=f` when legal.

> [!def] Weak formulation {#def:10-pde-applications:3}
> Derivatives move to test functions or Sobolev spaces so rough solutions can be defined.

> [!def] Dispersive estimate {#def:10-pde-applications:4}
> Wave and Schrodinger flows require oscillatory integral bounds beyond algebraic coefficient solving.

### Theorem Shelf

> [!thm] Heat smoothing {#thm:10-pde-applications:1}
> `hat u(t,xi)=e^{-4pi^2t|xi|^2}hat f(xi)` gains derivatives for every `t>0`.

> [!thm] Poisson compatibility {#thm:10-pde-applications:2}
> On `T^n`, solving `-Delta u=f` requires zero mean; then nonzero Fourier modes determine `u` up to constants.

> [!thm] Energy estimate {#thm:10-pde-applications:3}
> For the wave equation, Fourier modes conserve `|partial_t hat u|^2+4pi^2|xi|^2|hat u|^2` mode by mode.

### Proof Architecture

- Transform the PDE in spatial variables, solve scalar ODEs or algebraic equations in frequency, then invert in the correct function space.
- For heat estimates, multiply by powers of `|xi|` and maximize `|xi|^s e^{-ct|xi|^2}` to get `t^{-s/2}` smoothing.
- For weak formulations, test against smooth functions and integrate by parts; Sobolev spaces encode which derivatives are controlled.

### Working Method

1. State the domain and normalization.
2. State the object class and hypotheses.
3. Choose the representation or operator theorem.
4. Perform the computation, estimate, or limiting argument.
5. Verify the output in the original variables.

## Worked Examples

> [!example] Show why heat smooths high frequencies. {#ex:10-pde-applications-heat}
> **Problem.** Show why heat smooths high frequencies.
>
> **Setup.** Use the heat multiplier.
>
> **Steps.**
> 1. Transform the heat equation.
> 2. Get `e^{-4pi^2t|xi|^2}`.
> 3. Observe exponential damping dominates polynomial frequency weights for `t>0`.
>
> **Answer.** Heat flow maps rough data to smoother data instantly in the standard scale.
>
> **Check.** Smoothing constants worsen as `t` tends to zero.

> [!example] Solve `-Delta u=f` on `T^n` by coefficients. {#ex:10-pde-applications-poisson}
> **Problem.** Solve `-Delta u=f` on `T^n` by coefficients.
>
> **Setup.** Use Fourier series and normalized torus coefficients.
>
> **Steps.**
> 1. The zero mode gives `0=hat f(0)`.
> 2. For `k != 0`, set `4pi^2|k|^2 hat u(k)=hat f(k)`.
> 3. Choose `hat u(0)=0` to fix the constant.
>
> **Answer.** `hat u(k)=hat f(k)/(4pi^2|k|^2)` for nonzero `k`, provided `hat f(0)=0`.
>
> **Check.** Compatibility is not optional.

> [!example] Derive the Fourier solution for the free wave equation. {#ex:10-pde-applications-wave}
> **Problem.** Derive the Fourier solution for the free wave equation.
>
> **Setup.** Solve `u_tt-Delta u=0`.
>
> **Steps.**
> 1. Transform to `hat u_tt+4pi^2|xi|^2hat u=0`.
> 2. Solve the oscillator for each `xi`.
> 3. Use initial data `hat f` and `hat g`.
>
> **Answer.** `hat u=cos(2pi t|xi|)hat f+sin(2pi t|xi|)/(2pi|xi|)hat g` with the zero mode interpreted by limit.
>
> **Check.** The zero frequency requires a separate check.

> [!example] Prove a heat Sobolev estimate. {#ex:10-pde-applications-estimate}
> **Problem.** Prove a heat Sobolev estimate.
>
> **Setup.** Estimate `||(-Delta)^{s/2}e^{tDelta}f||_2`.
>
> **Steps.**
> 1. On the Fourier side multiply by `|xi|^s e^{-4pi^2t|xi|^2}`.
> 2. Bound the multiplier by `C_s t^{-s/2}`.
> 3. Use Plancherel.
>
> **Answer.** `||(-Delta)^{s/2}u(t)||_2<=C_s t^{-s/2}||f||_2`.
>
> **Check.** This is a real estimate, not just coefficient solving.

## Solved Proof Practice

**Heat smoothing by Plancherel.** If `hat u(t,xi)=e^{-t|xi|^2}hat f(xi)`, then `|| |D|^s u(t)||_2^2 = int |xi|^{2s}e^{-2t|xi|^2}|hat f(xi)|^2 dxi`. The scalar bound `r^s e^{-t r^2} <= C_s t^{-s/2}` gives `|| |D|^s u(t)||_2 <= C_s t^{-s/2}||f||_2`. This proves smoothing for `t>0` without claiming pointwise regularity of the initial data.

**Poisson compatibility on the torus.** In Fourier series, `-Delta u=f` gives `|k|^2 hat u(k)=hat f(k)` for `k != 0`. At `k=0`, the left side is always zero. Hence solvability requires `hat f(0)=0`, equivalently zero mean. If this holds, choose `hat u(0)=0` for a mean-zero solution and set `hat u(k)=hat f(k)/|k|^2` for nonzero modes.

**Advanced boundary.** Semiclassical analysis, microlocal analysis, restriction, Strichartz estimates, NLS well-posedness, scattering, and distorted Fourier transforms are continuation topics. This chapter teaches the Fourier/PDE estimates needed to approach them; it does not claim full replacement coverage of those advanced Murphy chapters.

## Edge Cases And Repairs

Restriction, Strichartz, and scattering are advanced handoff topics here. The book introduces the estimates and decision points but does not claim to replace a dispersive PDE text.

## Verification Lab

- Write the symbol.
- Check zero modes and compatibility.
- State the function space.
- Invert by Fourier, convolution, or weak formulation.
- Prove one norm estimate in the returned variables.

## Practice Prompts

- Solve the heat equation on `R^n` in Fourier variables.
- Derive the zero-mean condition for Poisson on `T^n`.
- Prove the wave energy identity in Fourier variables.
- Use Plancherel to prove a heat smoothing estimate with derivative order `s`.
- Diagnose the error: dividing by `|k|^2` solves Poisson on the torus even when the forcing has nonzero mean.

## Common Failure Mode

The common failure is to use a keyword before verifying the space where the keyword is legal. Repair it by writing: `domain + normalization + function class + theorem output + endpoint behavior`.

## Replies

To the first objection: formulas are part of the method, but hypotheses decide whether they describe functions, norm limits, distributions, or operators. To the second: theorem names carry side conditions. To the third: endpoints and normalizations change the answer, so they must be fixed before computing.

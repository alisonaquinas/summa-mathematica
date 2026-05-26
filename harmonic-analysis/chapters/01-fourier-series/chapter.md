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
  - def:01-fourier-series:1
  - def:01-fourier-series:2
  - def:01-fourier-series:3
  - def:01-fourier-series:4
  - thm:01-fourier-series:1
  - thm:01-fourier-series:2
  - thm:01-fourier-series:3
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does a periodic function become a teachable list of frequencies without hiding convergence failures?

## Objections

One objection says the familiar formula is enough. Another says theorem names can be used without restating their hypotheses. A third says endpoint cases, constants, and topology can be repaired after the computation.

## On The Contrary

A Fourier series is useful only after the space, normalization, kernel, and convergence claim are fixed.

## Main Answer

> [!def] Fourier Series {#def:harmonic-analysis-fourier-series}
> This chapter studies periodic functions on the normalized torus, Fourier coefficients, trigonometric polynomials, kernels, and convergence modes. The working object is not a bare formula; it is a formula plus domain, measure normalization, function space, and output type.

> [!thm] Fourier Series Working Test {#thm:harmonic-analysis-fourier-series-test}
> A solution in this chapter is valid when it identifies the object, applies a theorem with its real hypotheses, performs the estimate or computation, and returns an answer in the original variables.
> [!proof]
> The proof strategy is local to fourier series: choose the correct representation, use the structural estimate, and check the endpoint or normalization before interpreting the result.

Source alignment: Murphy 2.1-2.4 supplies the modern course ladder; Pereyra-Ward 1 and 3-5 supply the Fourier-to-wavelets motivation; Katznelson I-II supply the classical convergence discipline.

### Load-Bearing Objects

> [!def] Fourier coefficient {#def:01-fourier-series:1}
> `hat f(n)=(1/2pi) integral_0^{2pi} f(t)e^{-int} dt` on the normalized circle.

> [!def] Partial sum {#def:01-fourier-series:2}
> `S_N f(t)=sum_{|n|<=N} hat f(n)e^{int}`; equivalently `f*D_N`, where `D_N(t)=sum_{|n|<=N}e^{int}`.

> [!def] Fejer mean {#def:01-fourier-series:3}
> `sigma_N f=f*F_N`, with `F_N(t)=(1/N)(sin(Nt/2)/sin(t/2))^2` after normalization.

> [!def] Poisson mean {#def:01-fourier-series:4}
> `P_r*f`, where `P_r(t)=sum_{n in Z} r^{|n|}e^{int}` and `0<r<1`.

### Theorem Shelf

> [!thm] Projection theorem {#thm:01-fourier-series:1}
> For `f in L2(T)`, the nth coefficient is an orthogonal coordinate and `S_N f` is the best L2 approximation from frequencies `|n|<=N`.

> [!thm] Fejer theorem {#thm:01-fourier-series:2}
> If `f` is continuous, `sigma_N f` converges uniformly to `f`; if one-sided limits exist at a jump, the means converge to their average.

> [!thm] Dirichlet warning {#thm:01-fourier-series:3}
> Pointwise convergence of `S_N f` needs hypotheses such as bounded variation or related smoothness; L2 convergence alone is not pointwise convergence.

### Proof Architecture

- Orthogonality gives coefficient extraction and best approximation: subtract any trigonometric polynomial and all cross terms vanish.
- Fejer replaces the oscillating Dirichlet kernel by a positive approximate identity; positivity controls overshoot in averaged sums.
- Poisson sums insert the damping factor `r^{|n|}`; Abel limiting lets the learner separate stable summability from raw partial sums.

### Working Method

1. State the domain and normalization.
2. State the object class and hypotheses.
3. Choose the representation or operator theorem.
4. Perform the computation, estimate, or limiting argument.
5. Verify the output in the original variables.

## Worked Examples

> [!example] Find the nonzero Fourier coefficients of `cos(2t)+3 sin(t)`. {#ex:01-fourier-series-coefficients}
> **Problem.** Find the nonzero Fourier coefficients of `cos(2t)+3 sin(t)`.
>
> **Setup.** Use `cos(2t)=(e^{2it}+e^{-2it})/2` and `sin(t)=(e^{it}-e^{-it})/(2i)`.
>
> **Steps.**
> 1. Read coefficients from the exponential form.
> 2. Set `hat f(2)=hat f(-2)=1/2`.
> 3. Set `hat f(1)=3/(2i)` and `hat f(-1)=-3/(2i)`.
>
> **Answer.** Only four coefficients are nonzero.
>
> **Check.** Normalization is consistent because the circle measure includes `1/(2pi)`.

> [!example] A periodic step has left limit 0 and right limit 2 at `t=0`. What do Fejer means approach? {#ex:01-fourier-series-fejer}
> **Problem.** A periodic step has left limit 0 and right limit 2 at `t=0`. What do Fejer means approach?
>
> **Setup.** Use the positive approximate identity theorem for Fejer kernels.
>
> **Steps.**
> 1. Identify the two one-sided limits.
> 2. Take the arithmetic average.
> 3. Do not claim ordinary partial sums behave the same way.
>
> **Answer.** `sigma_N f(0)` tends to `1`.
>
> **Check.** This is a summability conclusion, not a raw Dirichlet-kernel conclusion.

> [!example] Compare `D_N` and `F_N` for teaching convergence. {#ex:01-fourier-series-kernels}
> **Problem.** Compare `D_N` and `F_N` for teaching convergence.
>
> **Setup.** Both kernels generate trigonometric approximants by convolution.
>
> **Steps.**
> 1. `D_N` has integral one but large oscillation.
> 2. `F_N` is nonnegative and has integral one.
> 3. Positive mass near zero gives an approximate identity argument.
>
> **Answer.** Fejer means are stable where raw partial sums may oscillate.
>
> **Check.** Kernel shape decides which theorem can be used.

> [!example] Explain why `P_r*f` is safer near rough data than `S_N f`. {#ex:01-fourier-series-poisson}
> **Problem.** Explain why `P_r*f` is safer near rough data than `S_N f`.
>
> **Setup.** Poisson damping weights frequency `n` by `r^{|n|}`.
>
> **Steps.**
> 1. High frequencies are suppressed for fixed `r<1`.
> 2. The kernel is positive and integrates to one.
> 3. Let `r` tend to one only after obtaining the stable harmonic extension.
>
> **Answer.** Poisson means give Abel summability and harmonic extension in the disk.
>
> **Check.** The limit parameter is radial, not an integer cutoff.

## Edge Cases And Repairs

Do not identify all convergence claims. Uniform convergence, L2 convergence, pointwise convergence, Cesaro summability, and Abel summability answer different questions.

## Verification Lab

- Compute coefficients with the chosen normalization.
- State whether the approximant is `S_N`, `sigma_N`, or `P_r*f`.
- Name the theorem and hypotheses.
- Return to the value, norm, or limiting process requested.

## Practice Prompts

- State the normalized coefficient formula on `T` and compute the coefficients of `2+cos(3t)`.
- Prove that `S_N f` is the L2 projection onto frequencies `|n|<=N`.
- Show why positivity of `F_N` matters in Fejer convergence.
- Give an example where L2 convergence says nothing about pointwise values on a null set.
- Diagnose the error: `D_N` integrates to one, so `S_N f` converges uniformly for every continuous `f`.

## Common Failure Mode

The common failure is to use a keyword before verifying the space where the keyword is legal. Repair it by writing: `domain + normalization + function class + theorem output + endpoint behavior`.

## Replies

To the first objection: formulas are part of the method, but hypotheses decide whether they describe functions, norm limits, distributions, or operators. To the second: theorem names carry side conditions. To the third: endpoints and normalizations change the answer, so they must be fixed before computing.

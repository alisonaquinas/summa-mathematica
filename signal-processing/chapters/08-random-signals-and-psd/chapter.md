---
title: Random Signals And PSD
status: drafted
sources:
  - signal-processing-source-notes section-random-signals-and-psd
kg_deps: []
exports:
  - def:signal-processing-random-signals-and-psd
  - thm:signal-processing-random-signals-and-psd
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

A random signal is a time-indexed family of random variables. Correlation and covariance describe second-order structure; PSD is frequency-domain power structure for suitable stationary processes.

## Objections

One objection says the topic is only vocabulary. Another says formulas can be used before hypotheses. A third says boundary cases can be repaired after the calculation.

## On The Contrary

A signal-processing method is valid only after the signal model, system model, units, and failure mode are explicit.

## Main Answer

> [!def] Random Signals And PSD Core Object {#def:signal-processing-random-signals-and-psd}
> A random signal is a time-indexed family of random variables. Correlation and covariance describe second-order structure; PSD is frequency-domain power structure for suitable stationary processes.

> [!thm] Random Signals And PSD Working Test {#thm:signal-processing-random-signals-and-psd}
> A problem belongs in this chapter when the solution changes if one of the chapter targets is removed. The route is model, compute, verify, then state the design tradeoff or boundary case.
> [!proof]
> The test follows from dependency: load-bearing signal objects change admissible inputs, legal transformations, and interpretation of the answer.

Source alignment: clean-room synthesis from `docs/signal-processing-source-notes.md` and the local `sources/signal-processing/` boundary map. Restricted source prose was not copied.

### Load-Bearing Objects

> [!def] Correlation {#def:08-random-signals-and-psd:1}
> `correlation` is a load-bearing object here. State its domain, units, assumptions, and failure mode before using it in a computation.

> [!def] Covariance {#def:08-random-signals-and-psd:2}
> `covariance` is a load-bearing object here. State its domain, units, assumptions, and failure mode before using it in a computation.

> [!def] Wiener-Khinchin {#def:08-random-signals-and-psd:3}
> `Wiener-Khinchin` is a load-bearing object here. State its domain, units, assumptions, and failure mode before using it in a computation.

### Theorem Shelf

> [!thm] Correlation Test {#thm:08-random-signals-and-psd:1}
> A valid use of `correlation` must expose the hypotheses, perform the calculation in the declared convention, and check one boundary case.

> [!thm] Covariance Test {#thm:08-random-signals-and-psd:2}
> A valid use of `covariance` must expose the hypotheses, perform the calculation in the declared convention, and check one boundary case.

> [!thm] Wiener-Khinchin Test {#thm:08-random-signals-and-psd:3}
> A valid use of `Wiener-Khinchin` must expose the hypotheses, perform the calculation in the declared convention, and check one boundary case.

### Proof And Design Architecture

- Name the random process and stationarity assumption before computing PSD; separate ensemble expectation from one-record averages; use covariance when means matter.
- Declare indexing, units, and finite-record convention.
- Run one numeric trace to catch scaling or support errors.
- State what would make the answer fail.

## Worked Examples

> [!example] Find autocorrelation and PSD of zero-mean white noise variance `sigma^2`. {#ex:08-white-noise}
> **Problem.** Find autocorrelation and PSD of zero-mean white noise variance `sigma^2`.
>
> **Setup.** Samples are uncorrelated with common variance.
>
> **Steps.**
> 1. At lag `0`, `R_w[0]=sigma^2`.
> 2. At nonzero lag, correlation is `0`.
> 3. DTFT of `sigma^2 delta[k]` is constant `sigma^2`.
>
> **Answer.** `R_w[k]=sigma^2 delta[k]`; PSD is flat.
>
> **Check.** Flat PSD matches the word white.

> [!example] Compute autocorrelation of `A cos(omega0 n+Phi)` with uniform phase. {#ex:08-random-phase}
> **Problem.** Compute autocorrelation of `A cos(omega0 n+Phi)` with uniform phase.
>
> **Setup.** Average over random phase.
>
> **Steps.**
> 1. Mean is zero.
> 2. Use product-to-sum on two cosine terms.
> 3. The double-frequency phase term averages to zero.
>
> **Answer.** `R_x[k]=(A^2/2)cos(omega0 k)`.
>
> **Check.** Correlation depends only on lag.

> [!example] How does LTI response `H` change PSD `S_x`? {#ex:08-filter-noise}
> **Problem.** How does LTI response `H` change PSD `S_x`?
>
> **Setup.** Assume WSS input and stable LTI filter.
>
> **Steps.**
> 1. Frequency response shapes each frequency component.
> 2. PSD ignores output phase directly.
> 3. Use `S_y=|H|^2 S_x`.
>
> **Answer.** Output PSD is input PSD times squared gain.
>
> **Check.** Low-pass filters reduce high-frequency noise power.

## Edge Cases And Repairs

A periodogram from one finite record estimates PSD. It is not the PSD definition.

## Verification Lab

- Name the random process and stationarity assumption before computing PSD; separate ensemble expectation from one-record averages; use covariance when means matter.
- Check normalization, units, and boundary convention.
- Compare the answer with a nonexample.
- Explain what design choice was made.

## Practice Prompts

- For zero-mean process, relate covariance and autocorrelation.
- Why can nonzero mean distort autocorrelation?
- Show white-noise PSD is flat.
- Diagnose: uncorrelated samples imply Gaussian process.

## Common Failure Mode

The common failure is to apply a recognizable formula before proving the problem satisfies that formula's model. Repair it by writing model, units, hypotheses, computation, and boundary check in that order.

## Replies

To the first objection: vocabulary is not enough; the object must constrain the calculation. To the second: formulas inherit hypotheses. To the third: boundary cases are part of the answer.

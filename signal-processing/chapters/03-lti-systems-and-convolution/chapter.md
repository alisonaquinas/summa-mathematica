---
title: LTI Systems And Convolution
status: drafted
sources:
  - signal-processing-source-notes section-lti-systems-and-convolution
kg_deps: []
exports:
  - def:signal-processing-lti-systems-and-convolution
  - thm:signal-processing-lti-systems-and-convolution
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

For an LTI system, the impulse response `h[n]=T{delta[n]}` determines the zero-state output by convolution. Stability and causality become properties of `h`.

## Objections

One objection says the topic is only vocabulary. Another says formulas can be used before hypotheses. A third says boundary cases can be repaired after the calculation.

## On The Contrary

A signal-processing method is valid only after the signal model, system model, units, and failure mode are explicit.

## Main Answer

> [!def] LTI Systems And Convolution Core Object {#def:signal-processing-lti-systems-and-convolution}
> For an LTI system, the impulse response `h[n]=T{delta[n]}` determines the zero-state output by convolution. Stability and causality become properties of `h`.

> [!thm] LTI Systems And Convolution Working Test {#thm:signal-processing-lti-systems-and-convolution}
> A problem belongs in this chapter when the solution changes if one of the chapter targets is removed. The route is model, compute, verify, then state the design tradeoff or boundary case.
> [!proof]
> The test follows from dependency: load-bearing signal objects change admissible inputs, legal transformations, and interpretation of the answer.

Source alignment: clean-room synthesis from `docs/signal-processing-source-notes.md` and the local `sources/signal-processing/` boundary map. Restricted source prose was not copied.

### Load-Bearing Objects

> [!def] Impulse Response {#def:03-lti-systems-and-convolution:1}
> `impulse response` is a load-bearing object here. State its domain, units, assumptions, and failure mode before using it in a computation.

> [!def] Convolution {#def:03-lti-systems-and-convolution:2}
> `convolution` is a load-bearing object here. State its domain, units, assumptions, and failure mode before using it in a computation.

> [!def] Stability {#def:03-lti-systems-and-convolution:3}
> `stability` is a load-bearing object here. State its domain, units, assumptions, and failure mode before using it in a computation.

### Theorem Shelf

> [!thm] Impulse Response Test {#thm:03-lti-systems-and-convolution:1}
> A valid use of `impulse response` must expose the hypotheses, perform the calculation in the declared convention, and check one boundary case.

> [!thm] Convolution Test {#thm:03-lti-systems-and-convolution:2}
> A valid use of `convolution` must expose the hypotheses, perform the calculation in the declared convention, and check one boundary case.

> [!thm] Stability Test {#thm:03-lti-systems-and-convolution:3}
> A valid use of `stability` must expose the hypotheses, perform the calculation in the declared convention, and check one boundary case.

### Proof And Design Architecture

- Prove LTI first, write convolution support and indexing, then check absolute summability for BIBO stability.
- Declare indexing, units, and finite-record convention.
- Run one numeric trace to catch scaling or support errors.
- State what would make the answer fail.

## Worked Examples

> [!example] Compute `[1,2,1]*[1,-1]`, both starting at `0`. {#ex:03-convolution}
> **Problem.** Compute `[1,2,1]*[1,-1]`, both starting at `0`.
>
> **Setup.** Full support is indices `0` through `3`.
>
> **Steps.**
> 1. `y[0]=1`.
> 2. `y[1]=2-1=1`.
> 3. `y[2]=1-2=-1`, and `y[3]=-1`.
>
> **Answer.** `[1,1,-1,-1]`.
>
> **Check.** Length is `3+2-1=4`.

> [!example] Filter `[4,6,8]` by `h=[1/2,1/2]`. {#ex:03-moving-average}
> **Problem.** Filter `[4,6,8]` by `h=[1/2,1/2]`.
>
> **Setup.** Use zero outside the finite record.
>
> **Steps.**
> 1. `y[0]=2`.
> 2. `y[1]=3+2=5`.
> 3. `y[2]=4+3=7`, `y[3]=4`.
>
> **Answer.** Full output is `[2,5,7,4]`.
>
> **Check.** Same-length output needs a boundary convention.

> [!example] Check `h[n]=0.8^n u[n]` for stability. {#ex:03-stability}
> **Problem.** Check `h[n]=0.8^n u[n]` for stability.
>
> **Setup.** Use the LTI BIBO criterion.
>
> **Steps.**
> 1. `sum |h[n]|=sum_{n=0}^infty 0.8^n`.
> 2. The sum is `5`.
> 3. Absolute summability holds.
>
> **Answer.** The system is stable and causal.
>
> **Check.** `1.1^n u[n]` would be causal but unstable.

## Edge Cases And Repairs

Difference equations need initial-state conventions. Zero-state behavior is convolution; nonzero initial state adds a transient.

## Verification Lab

- Prove LTI first, write convolution support and indexing, then check absolute summability for BIBO stability.
- Check normalization, units, and boundary convention.
- Compare the answer with a nonexample.
- Explain what design choice was made.

## Practice Prompts

- Compute `[1,0,2]*[1,1]`.
- State the causal LTI impulse-response test.
- Derive convolution from impulse expansion.
- Diagnose: every decaying impulse response is stable.

## Common Failure Mode

The common failure is to apply a recognizable formula before proving the problem satisfies that formula's model. Repair it by writing model, units, hypotheses, computation, and boundary check in that order.

## Replies

To the first objection: vocabulary is not enough; the object must constrain the calculation. To the second: formulas inherit hypotheses. To the third: boundary cases are part of the answer.

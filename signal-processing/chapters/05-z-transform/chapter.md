---
title: Z Transform
status: drafted
sources:
  - signal-processing-source-notes section-z-transform
kg_deps: []
exports:
  - def:signal-processing-z-transform
  - thm:signal-processing-z-transform
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

The z-transform records exponential modes and convergence regions. A rational expression without its ROC is incomplete; the same formula can describe different time-sided sequences.

## Objections

One objection says the topic is only vocabulary. Another says formulas can be used before hypotheses. A third says boundary cases can be repaired after the calculation.

## On The Contrary

A signal-processing method is valid only after the signal model, system model, units, and failure mode are explicit.

## Main Answer

> [!def] Z Transform Core Object {#def:signal-processing-z-transform}
> The z-transform records exponential modes and convergence regions. A rational expression without its ROC is incomplete; the same formula can describe different time-sided sequences.

> [!thm] Z Transform Working Test {#thm:signal-processing-z-transform}
> A problem belongs in this chapter when the solution changes if one of the chapter targets is removed. The route is model, compute, verify, then state the design tradeoff or boundary case.
> [!proof]
> The test follows from dependency: load-bearing signal objects change admissible inputs, legal transformations, and interpretation of the answer.

Source alignment: clean-room synthesis from `docs/signal-processing-source-notes.md` and the local `sources/signal-processing/` boundary map. Restricted source prose was not copied.

### Load-Bearing Objects

> [!def] System Functions {#def:05-z-transform:1}
> `system functions` is a load-bearing object here. State its domain, units, assumptions, and failure mode before using it in a computation.

> [!def] Poles {#def:05-z-transform:2}
> `poles` is a load-bearing object here. State its domain, units, assumptions, and failure mode before using it in a computation.

> [!def] Regions Of Convergence {#def:05-z-transform:3}
> `regions of convergence` is a load-bearing object here. State its domain, units, assumptions, and failure mode before using it in a computation.

### Theorem Shelf

> [!thm] System Functions Test {#thm:05-z-transform:1}
> A valid use of `system functions` must expose the hypotheses, perform the calculation in the declared convention, and check one boundary case.

> [!thm] Poles Test {#thm:05-z-transform:2}
> A valid use of `poles` must expose the hypotheses, perform the calculation in the declared convention, and check one boundary case.

> [!thm] Regions Of Convergence Test {#thm:05-z-transform:3}
> A valid use of `regions of convergence` must expose the hypotheses, perform the calculation in the declared convention, and check one boundary case.

### Proof And Design Architecture

- Compute algebra and ROC together; infer sidedness, causality, and stability from pole locations plus ROC; use DTFT only if the unit circle lies in the ROC.
- Declare indexing, units, and finite-record convention.
- Run one numeric trace to catch scaling or support errors.
- State what would make the answer fail.

## Worked Examples

> [!example] Find z-transform of `a^n u[n]`. {#ex:05-roc}
> **Problem.** Find z-transform of `a^n u[n]`.
>
> **Setup.** Use a geometric series in `a z^{-1}`.
>
> **Steps.**
> 1. `X(z)=sum_{n=0}^infty (a z^{-1})^n`.
> 2. Convergence requires `|a z^{-1}|<1`.
> 3. Therefore ROC is `|z|>|a|`.
>
> **Answer.** `X(z)=1/(1-a z^{-1})`, ROC `|z|>|a|`.
>
> **Check.** Right-sided signals have outside-pole ROC.

> [!example] Is causal `1/(1-1.2z^{-1})` stable? {#ex:05-stability}
> **Problem.** Is causal `1/(1-1.2z^{-1})` stable?
>
> **Setup.** Causal ROC lies outside pole radius.
>
> **Steps.**
> 1. Pole is at `1.2`.
> 2. Causal ROC is `|z|>1.2`.
> 3. Unit circle is not in the ROC.
>
> **Answer.** Not stable.
>
> **Check.** Impulse response grows like `1.2^n u[n]`.

> [!example] Find `H(z)` for `y[n]-0.5y[n-1]=x[n]`. {#ex:05-difference}
> **Problem.** Find `H(z)` for `y[n]-0.5y[n-1]=x[n]`.
>
> **Setup.** Assume zero initial state.
>
> **Steps.**
> 1. `Y-0.5z^{-1}Y=X`.
> 2. Factor `Y(1-0.5z^{-1})=X`.
> 3. Divide by `X`.
>
> **Answer.** `H(z)=1/(1-0.5z^{-1})`.
>
> **Check.** Causal ROC `|z|>0.5` is stable.

## Edge Cases And Repairs

Pole-zero plots without ROC invite wrong stability and causality conclusions.

## Verification Lab

- Compute algebra and ROC together; infer sidedness, causality, and stability from pole locations plus ROC; use DTFT only if the unit circle lies in the ROC.
- Check normalization, units, and boundary convention.
- Compare the answer with a nonexample.
- Explain what design choice was made.

## Practice Prompts

- Transform `(-0.3)^n u[n]`.
- Why does unit circle inclusion matter?
- Find `H(z)` for `y[n]=x[n]+0.25x[n-1]`.
- Diagnose: poles inside unit circle always means stable.

## Common Failure Mode

The common failure is to apply a recognizable formula before proving the problem satisfies that formula's model. Repair it by writing model, units, hypotheses, computation, and boundary check in that order.

## Replies

To the first objection: vocabulary is not enough; the object must constrain the calculation. To the second: formulas inherit hypotheses. To the third: boundary cases are part of the answer.

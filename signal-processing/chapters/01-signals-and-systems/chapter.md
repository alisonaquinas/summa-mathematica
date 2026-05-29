---
title: Signals And Systems
status: drafted
sources:
  - signal-processing-source-notes section-signals-and-systems
kg_deps: []
exports:
  - def:signal-processing-signals-and-systems
  - thm:signal-processing-signals-and-systems
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

A signal is a function or record with an index set, units, and admissible operations. A system is a rule from input signals to output signals. Energy and power decide whether a transient, decaying, or persistent signal is being measured.

## Objections

One objection says the topic is only vocabulary. Another says formulas can be used before hypotheses. A third says boundary cases can be repaired after the calculation.

## On The Contrary

A signal-processing method is valid only after the signal model, system model, units, and failure mode are explicit.

## Main Answer

> [!def] Signals And Systems Core Object {#def:signal-processing-signals-and-systems}
> A signal is a function or record with an index set, units, and admissible operations. A system is a rule from input signals to output signals. Energy and power decide whether a transient, decaying, or persistent signal is being measured.

> [!thm] Signals And Systems Working Test {#thm:signal-processing-signals-and-systems}
> A problem belongs in this chapter when the solution changes if one of the chapter targets is removed. The route is model, compute, verify, then state the design tradeoff or boundary case.
> [!proof]
> The test follows from dependency: load-bearing signal objects change admissible inputs, legal transformations, and interpretation of the answer.

Source alignment: clean-room synthesis from `docs/signal-processing-source-notes.md` and the local `sources/signal-processing/` boundary map. Restricted source prose was not copied.

### Load-Bearing Objects

> [!def] Signal Classes {#def:01-signals-and-systems:1}
> `signal classes` is a load-bearing object here. State its domain, units, assumptions, and failure mode before using it in a computation.

> [!def] Systems {#def:01-signals-and-systems:2}
> `systems` is a load-bearing object here. State its domain, units, assumptions, and failure mode before using it in a computation.

> [!def] Energy And Power {#def:01-signals-and-systems:3}
> `energy and power` is a load-bearing object here. State its domain, units, assumptions, and failure mode before using it in a computation.

### Theorem Shelf

> [!thm] Signal Classes Test {#thm:01-signals-and-systems:1}
> A valid use of `signal classes` must expose the hypotheses, perform the calculation in the declared convention, and check one boundary case.

> [!thm] Systems Test {#thm:01-signals-and-systems:2}
> A valid use of `systems` must expose the hypotheses, perform the calculation in the declared convention, and check one boundary case.

> [!thm] Energy And Power Test {#thm:01-signals-and-systems:3}
> A valid use of `energy and power` must expose the hypotheses, perform the calculation in the declared convention, and check one boundary case.

### Proof And Design Architecture

- Test domain, support, periodicity, linearity, time invariance, memory, causality, stability, and the energy or average-power limit before using later tools.
- Declare indexing, units, and finite-record convention.
- Run one numeric trace to catch scaling or support errors.
- State what would make the answer fail.

## Worked Examples

> [!example] Classify `x[n]=(1/2)^n u[n]` by energy and average power. {#ex:01-signal-energy-power}
> **Problem.** Classify `x[n]=(1/2)^n u[n]` by energy and average power.
>
> **Setup.** `u[n]=1` for `n>=0` and `0` otherwise.
>
> **Steps.**
> 1. Compute `E_x=sum_{n=0}^infty (1/4)^n`.
> 2. The geometric sum is `4/3`.
> 3. Average power divides bounded partial energy by `2N+1`, so the limit is `0`.
>
> **Answer.** Finite-energy, zero-power.
>
> **Check.** A decaying one-sided signal should not behave like a persistent tone.

> [!example] Test `T{x}[n]=x[n]-x[n-1]`. {#ex:01-system-property-trace}
> **Problem.** Test `T{x}[n]=x[n]-x[n-1]`.
>
> **Setup.** Use arbitrary inputs and inspect sample dependencies.
>
> **Steps.**
> 1. Linearity follows by distributing subtraction over `a x+y`.
> 2. A shift of input shifts both terms, so time invariance holds.
> 3. The output uses present and past samples only.
>
> **Answer.** Linear, time-invariant, causal, and not memoryless.
>
> **Check.** Impulse response is `delta[n]-delta[n-1]`.

> [!example] Explain why `cos(pi n/3)` is not finite-energy. {#ex:01-periodic-boundary}
> **Problem.** Explain why `cos(pi n/3)` is not finite-energy.
>
> **Setup.** The sequence is nonzero and periodic with period six.
>
> **Steps.**
> 1. One period has positive squared sum.
> 2. Infinitely many periods repeat that contribution.
> 3. Total energy diverges, while average power is the one-period squared average.
>
> **Answer.** It is a power signal, not an energy signal.
>
> **Check.** Persistent periodic content routes to power or spectrum language.

## Edge Cases And Repairs

Finite records can model truncated signals, periodic extensions, or samples of continuous signals. State the convention before computing shifts, spectra, or energy.

## Verification Lab

- Test domain, support, periodicity, linearity, time invariance, memory, causality, stability, and the energy or average-power limit before using later tools.
- Check normalization, units, and boundary convention.
- Compare the answer with a nonexample.
- Explain what design choice was made.

## Practice Prompts

- Classify `u[n]-u[n-5]` by support, energy, and power.
- Give a causal nonlinear system.
- Prove a nonzero bounded periodic discrete signal has infinite energy.
- Diagnose: `T{x}[n]=x[-n]` is time invariant.

## Common Failure Mode

The common failure is to apply a recognizable formula before proving the problem satisfies that formula's model. Repair it by writing model, units, hypotheses, computation, and boundary check in that order.

## Replies

To the first objection: vocabulary is not enough; the object must constrain the calculation. To the second: formulas inherit hypotheses. To the third: boundary cases are part of the answer.

---
title: Sampling And Quantization
status: drafted
sources:
  - signal-processing-source-notes section-sampling-and-quantization
kg_deps: []
exports:
  - def:signal-processing-sampling-and-quantization
  - thm:signal-processing-sampling-and-quantization
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

Sampling maps `x_c(t)` to `x[n]=x_c(nT_s)`. The sampling theorem is a conditional reconstruction result, aliasing is a frequency ambiguity caused by sampling, and quantization is amplitude distortion caused by finite levels.

## Objections

One objection says the topic is only vocabulary. Another says formulas can be used before hypotheses. A third says boundary cases can be repaired after the calculation.

## On The Contrary

A signal-processing method is valid only after the signal model, system model, units, and failure mode are explicit.

## Main Answer

> [!def] Sampling And Quantization Core Object {#def:signal-processing-sampling-and-quantization}
> Sampling maps `x_c(t)` to `x[n]=x_c(nT_s)`. The sampling theorem is a conditional reconstruction result, aliasing is a frequency ambiguity caused by sampling, and quantization is amplitude distortion caused by finite levels.

> [!thm] Sampling And Quantization Working Test {#thm:signal-processing-sampling-and-quantization}
> A problem belongs in this chapter when the solution changes if one of the chapter targets is removed. The route is model, compute, verify, then state the design tradeoff or boundary case.
> [!proof]
> The test follows from dependency: load-bearing signal objects change admissible inputs, legal transformations, and interpretation of the answer.

Source alignment: clean-room synthesis from `docs/signal-processing-source-notes.md` and the local `sources/signal-processing/` boundary map. Restricted source prose was not copied.

### Load-Bearing Objects

> [!def] Sampling Theorem {#def:02-sampling-and-quantization:1}
> `sampling theorem` is a load-bearing object here. State its domain, units, assumptions, and failure mode before using it in a computation.

> [!def] Aliasing {#def:02-sampling-and-quantization:2}
> `aliasing` is a load-bearing object here. State its domain, units, assumptions, and failure mode before using it in a computation.

> [!def] Quantization {#def:02-sampling-and-quantization:3}
> `quantization` is a load-bearing object here. State its domain, units, assumptions, and failure mode before using it in a computation.

### Theorem Shelf

> [!thm] Sampling Theorem Test {#thm:02-sampling-and-quantization:1}
> A valid use of `sampling theorem` must expose the hypotheses, perform the calculation in the declared convention, and check one boundary case.

> [!thm] Aliasing Test {#thm:02-sampling-and-quantization:2}
> A valid use of `aliasing` must expose the hypotheses, perform the calculation in the declared convention, and check one boundary case.

> [!thm] Quantization Test {#thm:02-sampling-and-quantization:3}
> A valid use of `quantization` must expose the hypotheses, perform the calculation in the declared convention, and check one boundary case.

### Proof And Design Architecture

- Use hertz and radians/sample consistently; check bandwidth before invoking reconstruction; check quantizer range before using `Delta^2/12` noise estimates.
- Declare indexing, units, and finite-record convention.
- Run one numeric trace to catch scaling or support errors.
- State what would make the answer fail.

## Worked Examples

> [!example] A `700` Hz sinusoid is sampled at `1000` samples/s. What is observed? {#ex:02-alias-tone}
> **Problem.** A `700` Hz sinusoid is sampled at `1000` samples/s. What is observed?
>
> **Setup.** Reduce `700` Hz modulo `1000` Hz into `[-500,500]` Hz.
>
> **Steps.**
> 1. Subtract `1000` Hz: `700-1000=-300` Hz.
> 2. Digital frequency is `2 pi (-300)/1000=-0.6 pi`.
> 3. A real sinusoid has the same samples as a `300` Hz tone up to phase.
>
> **Answer.** Observed tone magnitude is `300` Hz.
>
> **Check.** The original exceeds the Nyquist limit.

> [!example] Choose a rate for content below `4` kHz. {#ex:02-rate-design}
> **Problem.** Choose a rate for content below `4` kHz.
>
> **Setup.** Ideal theorem says more than `8` kHz.
>
> **Steps.**
> 1. The lower mathematical bound is `f_s>2B=8` kHz.
> 2. Real anti-alias filters need transition width.
> 3. A simplified safe choice is `10` kHz or higher.
>
> **Answer.** Use more than `8` kHz; `10` kHz gives guard room.
>
> **Check.** The theorem boundary is not an engineering margin.

> [!example] Quantize `x=0.37` with `Delta=0.1` by nearest-level rounding. {#ex:02-quantizer}
> **Problem.** Quantize `x=0.37` with `Delta=0.1` by nearest-level rounding.
>
> **Setup.** Levels are multiples of `0.1`.
>
> **Steps.**
> 1. Nearest level is `0.4`.
> 2. Error is `0.4-0.37=0.03`.
> 3. The error magnitude is below `Delta/2=0.05`.
>
> **Answer.** Quantized value `0.4`, error `0.03`.
>
> **Check.** The bound assumes no overload.

## Edge Cases And Repairs

Sampling and quantization are separate damage mechanisms. Fixing one does not repair the other.

## Verification Lab

- Use hertz and radians/sample consistently; check bandwidth before invoking reconstruction; check quantizer range before using `Delta^2/12` noise estimates.
- Check normalization, units, and boundary convention.
- Compare the answer with a nonexample.
- Explain what design choice was made.

## Practice Prompts

- Find the alias of a `1.3` kHz tone sampled at `2` kHz.
- Why is `f_s=2B` fragile?
- Show tones differing by `k f_s` have identical samples.
- Diagnose: every ADC has error variance `Delta^2/12`.

## Common Failure Mode

The common failure is to apply a recognizable formula before proving the problem satisfies that formula's model. Repair it by writing model, units, hypotheses, computation, and boundary check in that order.

## Replies

To the first objection: vocabulary is not enough; the object must constrain the calculation. To the second: formulas inherit hypotheses. To the third: boundary cases are part of the answer.

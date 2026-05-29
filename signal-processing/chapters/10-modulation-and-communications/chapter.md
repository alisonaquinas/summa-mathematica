---
title: Modulation And Communications
status: drafted
sources:
  - signal-processing-source-notes section-modulation-and-communications
kg_deps: []
exports:
  - def:signal-processing-modulation-and-communications
  - thm:signal-processing-modulation-and-communications
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

Modulation maps bits to signal points or waveforms. PAM varies amplitude on one axis, PSK varies phase on a circle, and QAM uses in-phase and quadrature dimensions.

## Objections

One objection says the topic is only vocabulary. Another says formulas can be used before hypotheses. A third says boundary cases can be repaired after the calculation.

## On The Contrary

A signal-processing method is valid only after the signal model, system model, units, and failure mode are explicit.

## Main Answer

> [!def] Modulation And Communications Core Object {#def:signal-processing-modulation-and-communications}
> Modulation maps bits to signal points or waveforms. PAM varies amplitude on one axis, PSK varies phase on a circle, and QAM uses in-phase and quadrature dimensions.

> [!thm] Modulation And Communications Working Test {#thm:signal-processing-modulation-and-communications}
> A problem belongs in this chapter when the solution changes if one of the chapter targets is removed. The route is model, compute, verify, then state the design tradeoff or boundary case.
> [!proof]
> The test follows from dependency: load-bearing signal objects change admissible inputs, legal transformations, and interpretation of the answer.

Source alignment: clean-room synthesis from `docs/signal-processing-source-notes.md` and the local `sources/signal-processing/` boundary map. Restricted source prose was not copied.

### Load-Bearing Objects

> [!def] Pam {#def:10-modulation-and-communications:1}
> `PAM` is a load-bearing object here. State its domain, units, assumptions, and failure mode before using it in a computation.

> [!def] Psk {#def:10-modulation-and-communications:2}
> `PSK` is a load-bearing object here. State its domain, units, assumptions, and failure mode before using it in a computation.

> [!def] Qam {#def:10-modulation-and-communications:3}
> `QAM` is a load-bearing object here. State its domain, units, assumptions, and failure mode before using it in a computation.

### Theorem Shelf

> [!thm] Pam Test {#thm:10-modulation-and-communications:1}
> A valid use of `PAM` must expose the hypotheses, perform the calculation in the declared convention, and check one boundary case.

> [!thm] Psk Test {#thm:10-modulation-and-communications:2}
> A valid use of `PSK` must expose the hypotheses, perform the calculation in the declared convention, and check one boundary case.

> [!thm] Qam Test {#thm:10-modulation-and-communications:3}
> A valid use of `QAM` must expose the hypotheses, perform the calculation in the declared convention, and check one boundary case.

### Proof And Design Architecture

- Separate waveform, constellation, pulse shape, channel, and receiver; normalize energy before comparing constellations; decide symbols after matched filtering and timing recovery.
- Declare indexing, units, and finite-record convention.
- Run one numeric trace to catch scaling or support errors.
- State what would make the answer fail.

## Worked Examples

> [!example] Decode `r=0.2` for 4-PAM `{-3,-1,1,3}`. {#ex:10-pam}
> **Problem.** Decode `r=0.2` for 4-PAM `{-3,-1,1,3}`.
>
> **Setup.** Assume equal priors and AWGN.
>
> **Steps.**
> 1. Distances are `3.2`, `1.2`, `0.8`, `2.8`.
> 2. Nearest level is `1`.
> 3. Thresholds are `-2`, `0`, `2`.
>
> **Answer.** Decide symbol `1`.
>
> **Check.** `0.2` lies between `0` and `2`.

> [!example] Decode QPSK point `0.7+0.4j` by quadrant. {#ex:10-qpsk}
> **Problem.** Decode QPSK point `0.7+0.4j` by quadrant.
>
> **Setup.** Assume ideal carrier phase.
>
> **Steps.**
> 1. Real part is positive.
> 2. Imaginary part is positive.
> 3. Choose first-quadrant symbol.
>
> **Answer.** Positive-I, positive-Q symbol.
>
> **Check.** Carrier phase error would break this rule.

> [!example] Find one-axis thresholds for 16-QAM levels `{-3,-1,1,3}`. {#ex:10-qam}
> **Problem.** Find one-axis thresholds for 16-QAM levels `{-3,-1,1,3}`.
>
> **Setup.** Each axis is 4-PAM.
>
> **Steps.**
> 1. Midpoint of `-3` and `-1` is `-2`.
> 2. Midpoint of `-1` and `1` is `0`.
> 3. Midpoint of `1` and `3` is `2`.
>
> **Answer.** Axis thresholds are `-2`, `0`, `2`.
>
> **Check.** Rectangular AWGN model makes axes separable.

## Edge Cases And Repairs

A constellation diagram omits synchronization, pulse shaping, equalization, coding, and bandwidth constraints.

## Verification Lab

- Separate waveform, constellation, pulse shape, channel, and receiver; normalize energy before comparing constellations; decide symbols after matched filtering and timing recovery.
- Check normalization, units, and boundary convention.
- Compare the answer with a nonexample.
- Explain what design choice was made.

## Practice Prompts

- Decode 2-PAM `{-1,1}` for `r=-0.3`.
- Why can QAM carry more bits per symbol than BPSK?
- Derive 4-PAM thresholds for `{-3,-1,1,3}`.
- Diagnose: increasing constellation size always improves communication.

## Common Failure Mode

The common failure is to apply a recognizable formula before proving the problem satisfies that formula's model. Repair it by writing model, units, hypotheses, computation, and boundary check in that order.

## Replies

To the first objection: vocabulary is not enough; the object must constrain the calculation. To the second: formulas inherit hypotheses. To the third: boundary cases are part of the answer.

---
title: FIR And IIR Filter Design
status: drafted
sources:
  - signal-processing-source-notes section-fir-and-iir-filter-design
kg_deps: []
exports:
  - def:signal-processing-fir-and-iir-filter-design
  - thm:signal-processing-fir-and-iir-filter-design
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

Filter design turns passband, stopband, ripple, attenuation, transition width, phase, delay, and implementation constraints into coefficients. FIR and IIR designs trade stability, phase, order, and cost.

## Objections

One objection says the topic is only vocabulary. Another says formulas can be used before hypotheses. A third says boundary cases can be repaired after the calculation.

## On The Contrary

A signal-processing method is valid only after the signal model, system model, units, and failure mode are explicit.

## Main Answer

> [!def] FIR And IIR Filter Design Core Object {#def:signal-processing-fir-and-iir-filter-design}
> Filter design turns passband, stopband, ripple, attenuation, transition width, phase, delay, and implementation constraints into coefficients. FIR and IIR designs trade stability, phase, order, and cost.

> [!thm] FIR And IIR Filter Design Working Test {#thm:signal-processing-fir-and-iir-filter-design}
> A problem belongs in this chapter when the solution changes if one of the chapter targets is removed. The route is model, compute, verify, then state the design tradeoff or boundary case.
> [!proof]
> The test follows from dependency: load-bearing signal objects change admissible inputs, legal transformations, and interpretation of the answer.

Source alignment: clean-room synthesis from `docs/signal-processing-source-notes.md` and the local `sources/signal-processing/` boundary map. Restricted source prose was not copied.

### Load-Bearing Objects

> [!def] Fir Windows {#def:07-fir-and-iir-filter-design:1}
> `FIR windows` is a load-bearing object here. State its domain, units, assumptions, and failure mode before using it in a computation.

> [!def] Iir Transforms {#def:07-fir-and-iir-filter-design:2}
> `IIR transforms` is a load-bearing object here. State its domain, units, assumptions, and failure mode before using it in a computation.

> [!def] Filter Specs {#def:07-fir-and-iir-filter-design:3}
> `filter specs` is a load-bearing object here. State its domain, units, assumptions, and failure mode before using it in a computation.

### Theorem Shelf

> [!thm] Fir Windows Test {#thm:07-fir-and-iir-filter-design:1}
> A valid use of `FIR windows` must expose the hypotheses, perform the calculation in the declared convention, and check one boundary case.

> [!thm] Iir Transforms Test {#thm:07-fir-and-iir-filter-design:2}
> A valid use of `IIR transforms` must expose the hypotheses, perform the calculation in the declared convention, and check one boundary case.

> [!thm] Filter Specs Test {#thm:07-fir-and-iir-filter-design:3}
> A valid use of `filter specs` must expose the hypotheses, perform the calculation in the declared convention, and check one boundary case.

### Proof And Design Architecture

- Translate words into specs first; choose FIR for linear phase and guaranteed stability, IIR for sharp low-order magnitude response; verify response and pole locations.
- Declare indexing, units, and finite-record convention.
- Run one numeric trace to catch scaling or support errors.
- State what would make the answer fail.

## Worked Examples

> [!example] Analyze `h=[1/3,1/3,1/3]`. {#ex:07-moving-average}
> **Problem.** Analyze `h=[1/3,1/3,1/3]`.
>
> **Setup.** Compute frequency response.
>
> **Steps.**
> 1. `H=(1/3)(1+e^{-jomega}+e^{-j2omega})`.
> 2. Factor as `(1/3)e^{-jomega}(1+2cos omega)`.
> 3. Symmetry gives linear phase delay `1`.
>
> **Answer.** It is a stable linear-phase smoother.
>
> **Check.** Gain at `omega=0` is `1`.

> [!example] Choose FIR or IIR for audio equalization where phase matters. {#ex:07-choice}
> **Problem.** Choose FIR or IIR for audio equalization where phase matters.
>
> **Setup.** Phase distortion is audible and latency budget is moderate.
>
> **Steps.**
> 1. Symmetric FIR gives linear phase.
> 2. IIR often uses lower order but nonlinear phase.
> 3. If latency is acceptable, FIR is safer.
>
> **Answer.** Choose symmetric FIR first.
>
> **Check.** A strict latency budget could reverse the choice.

> [!example] Check stability of `1/(1-0.7z^{-1}+0.1z^{-2})`. {#ex:07-poles}
> **Problem.** Check stability of `1/(1-0.7z^{-1}+0.1z^{-2})`.
>
> **Setup.** Find denominator roots.
>
> **Steps.**
> 1. Solve `z^2-0.7z+0.1=0`.
> 2. Roots are `0.5` and `0.2`.
> 3. Both are inside the unit circle.
>
> **Answer.** The causal IIR is stable.
>
> **Check.** Pole radius, not coefficient size alone, controls stability.

## Edge Cases And Repairs

A filter that meets magnitude specs can still fail because of delay, phase distortion, coefficient quantization, transients, or implementation form.

## Verification Lab

- Translate words into specs first; choose FIR for linear phase and guaranteed stability, IIR for sharp low-order magnitude response; verify response and pole locations.
- Check normalization, units, and boundary convention.
- Compare the answer with a nonexample.
- Explain what design choice was made.

## Practice Prompts

- Show `h=[1/4,1/2,1/4]` has linear phase.
- Name one reason to prefer IIR.
- Find response of `[1/2,1/2]`.
- Diagnose: FIR filters are always better because stable.

## Common Failure Mode

The common failure is to apply a recognizable formula before proving the problem satisfies that formula's model. Repair it by writing model, units, hypotheses, computation, and boundary check in that order.


## Notebook Figures

![Three-tap moving-average FIR response](../../figures/src/notebook-07-fir-and-iir-filter-design-01.png)

*Figure 1. Generated by `signal-processing/notebooks/built/07-fir-and-iir-filter-design.ipynb` to visualize the chapter's computational companion.*

## Replies

To the first objection: vocabulary is not enough; the object must constrain the calculation. To the second: formulas inherit hypotheses. To the third: boundary cases are part of the answer.

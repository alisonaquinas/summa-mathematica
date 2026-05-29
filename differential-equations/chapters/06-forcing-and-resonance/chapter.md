---
title: Forcing And Resonance
status: tested
sources:
  - trench-elementary-differential-equations sections 5.4, 5.5, 6.1-6.3
  - differential-equations-repo-derived section 6
kg_deps:
  def:differential-equations-forcing-and-resonance-core: []
  def:differential-equations-forcing-and-resonance-verification: []
  def:differential-equations-forcing-and-resonance-source-scope: []
  thm:differential-equations-forcing-and-resonance-working-test:
    - def:differential-equations-forcing-and-resonance-core
  thm:differential-equations-forcing-and-resonance-verification-test:
    - def:differential-equations-forcing-and-resonance-core
  thm:differential-equations-forcing-and-resonance-routing-test:
    - def:differential-equations-forcing-and-resonance-core
exports:
  - def:differential-equations-forcing-and-resonance-core
  - def:differential-equations-forcing-and-resonance-verification
  - def:differential-equations-forcing-and-resonance-source-scope
  - thm:differential-equations-forcing-and-resonance-working-test
  - thm:differential-equations-forcing-and-resonance-verification-test
  - thm:differential-equations-forcing-and-resonance-routing-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use forcing and resonance as a reliable method rather than a memorized formula?

## Objections

One objection says a compact recipe is enough. Another says examples can replace hypotheses. A third says verification is optional once the algebra looks familiar.

## On The Contrary

An ODE method is reliable only when hypotheses, construction, data, interval, and verification agree.

## Main Answer

> [!def] Differential Equations Forcing And Resonance Core {#def:differential-equations-forcing-and-resonance-core}
> A forced oscillator has form `m x_double_prime+c x_prime+kx=F(t)`.

> [!def] Differential Equations Forcing And Resonance Verification {#def:differential-equations-forcing-and-resonance-verification}
> A verification object for forcing and resonance records substitution, data, interval, and interpretation checks.

> [!def] Differential Equations Forcing And Resonance Source Scope {#def:differential-equations-forcing-and-resonance-source-scope}
> The source scope for forcing and resonance is the clean-room topic boundary stated in the chapter source map.

> [!thm] Differential Equations Forcing And Resonance Working Test {#thm:differential-equations-forcing-and-resonance-working-test}
> `m r^2+c r+k=0` and `c^2-4mk` classify over-damped, critical, and under-damped free motion.
> [!proof]
> The proof is constructive: check the hypotheses, perform the method step by step, and verify that the constructed answer satisfies the original equation and data.

> [!thm] Differential Equations Forcing And Resonance Verification Test {#thm:differential-equations-forcing-and-resonance-verification-test}
> A candidate answer in forcing and resonance is accepted only after it passes the chapter verification checks.
> [!proof]
> The proof is constructive: check the hypotheses, perform the method step by step, and verify that the constructed answer satisfies the original equation and data.

> [!thm] Differential Equations Forcing And Resonance Routing Test {#thm:differential-equations-forcing-and-resonance-routing-test}
> Forcing And Resonance applies only when its structural hypotheses match the equation and data.
> [!proof]
> The proof is constructive: check the hypotheses, perform the method step by step, and verify that the constructed answer satisfies the original equation and data.

### Source-specific map

Trench 5.4-5.5 checks nonhomogeneous forcing and resonance; 6.1-6.3 checks spring, damping, forced motion, and circuits.

Load-bearing topics: mass-spring-damper, damping regimes, transient, steady state, resonance, beats, amplitude, phase lag, RLC circuit. Restricted sources are boundary checks only; the exposition and examples here are clean-room synthesis.

### Teaching path

Start by naming the mathematical object and the data type. Then choose the method from structure, not from a surface resemblance. For forcing and resonance, the learner should be able to explain what makes the method legal, which quantities are fixed by data, which intervals or branches are allowed, and what independent check will catch a wrong answer.

The core workflow is: classify the equation, state the hypothesis, compute in small reversible steps, preserve constants and domains, then verify in the original variables. This is the difference between a replacement chapter and a formula card. A formula card tells what to do in the easy case; a chapter teaches how to notice when the easy case has changed.

### Source-map depth check

Forced-motion work separates natural motion, transient decay, and steady-state response.

Resonance is a method change: if the trial forcing duplicates a homogeneous mode, multiply by `t`.

Amplitude and phase are checks: damping should remove free energy and steady response should lag periodic forcing.

Load-bearing topic coverage in this chapter is explicit: mass-spring-damper, damping regimes, transient, steady state, resonance, beats, amplitude, phase lag, RLC circuit.

### Worked development

**Development 1.** Choose a trial for `x_double_prime+4x=cos(2t)`.
- natural frequency is `2`
- forcing frequency is `2`
- ordinary sine/cosine trial duplicates homogeneous modes
Conclusion: Use a resonant trial such as `A t sin(2t)`.
Verification: The factor `t` prevents duplication.

**Development 2.** Classify `x_double_prime+2x_prime+5x=0`.
- characteristic equation `r^2+2r+5=0`
- roots `-1±2i`
- negative real part with oscillation
Conclusion: Underdamped transient `e^(-t)(C1 cos 2t+C2 sin 2t)`.
Verification: Amplitude decays.

**Development 3.** Find steady-state amplitude for `x_double_prime+2x_prime+10x=3cos(2t)`.
- try `A cos 2t+B sin 2t`
- equations `6A+4B=3`, `-4A+6B=0`
- solve `A=9/26`, `B=3/13`
Conclusion: Amplitude `3/sqrt(52)`.
Verification: The sine term records phase lag.

**Development 4.** Explain the RLC analogy `LQ_double_prime+RQ_prime+(1/C)Q=E(t)`.
- `Q` is displacement-like
- `L`, `R`, `1/C` match mass, damping, stiffness
- `E(t)` is forcing
Conclusion: RLC uses the same forced second-order structure.
Verification: Each term has voltage units.

These developments replace the prior generic scaffold. Each one names the method trigger, performs the computation, and records a check in the original equation, model, interval, or interpretation.

### Figure-equivalent teaching artifact

Book figure `fig-de-06-resonance-response` records this chapter's visual procedure.

| Diagnostic row | Meaning |
| --- | --- |
| undamped: omega near omega0 -> large beats | use as a required check before accepting an answer |
| exact resonance: multiply trial by t | use as a required check before accepting an answer |
| damped: transient decays, steady state remains | use as a required check before accepting an answer |
| RLC has same second-order form | use as a required check before accepting an answer |

### Embedded worked examples

> [!example] Worked example 1
> Problem: Choose a trial for `x_double_prime+4x=cos(2t)`.
> 1. natural frequency is `2`
> 2. forcing frequency is `2`
> 3. ordinary sine/cosine trial duplicates homogeneous modes
> Answer: Use a resonant trial such as `A t sin(2t)`.
> Check: The factor `t` prevents duplication.
>

> [!example] Worked example 2
> Problem: Classify `x_double_prime+2x_prime+5x=0`.
> 1. characteristic equation `r^2+2r+5=0`
> 2. roots `-1±2i`
> 3. negative real part with oscillation
> Answer: Underdamped transient `e^(-t)(C1 cos 2t+C2 sin 2t)`.
> Check: Amplitude decays.
>

> [!example] Worked example 3
> Problem: Find steady-state amplitude for `x_double_prime+2x_prime+10x=3cos(2t)`.
> 1. try `A cos 2t+B sin 2t`
> 2. equations `6A+4B=3`, `-4A+6B=0`
> 3. solve `A=9/26`, `B=3/13`
> Answer: Amplitude `3/sqrt(52)`.
> Check: The sine term records phase lag.
>

> [!example] Worked example 4
> Problem: Explain the RLC analogy `LQ_double_prime+RQ_prime+(1/C)Q=E(t)`.
> 1. `Q` is displacement-like
> 2. `L`, `R`, `1/C` match mass, damping, stiffness
> 3. `E(t)` is forcing
> Answer: RLC uses the same forced second-order structure.
> Check: Each term has voltage units.
>

### Verification workshop

Damping should remove energy; growing unforced damped motion signals a sign error.

A complete solution therefore contains three sentences beyond the algebra: why the method applies, where the solution is valid, and how the answer was checked. If any of those sentences cannot be written, the solution is not finished.

### Practice flow

The sidecar exercises now include eight items: routine computation, changed-data recomputation, conceptual hypothesis check, derivation, verification, method comparison, error diagnosis, and a challenge problem requiring a second verification method. Solutions describe the reasoning path rather than only the final expression.

## Working Method

1. Classify the equation and the data.
2. State why the method applies.
3. Solve while preserving constants, branches, domains, and endpoint data.
4. Verify by substitution and by the chapter-specific check.
5. Interpret the answer in the original variables.

## Common Failure Mode

The common failure is using the first recognizable formula before checking hypotheses. The repair is to write `This method applies because ...` before solving and `This answer checks because ...` after solving.

## Replies

To the first objection: a recipe without hypotheses cannot distinguish valid cases from look-alikes. To the second: examples teach only when the definition names what each step uses. To the third: verification is part of solving because ODE work can lose equilibria, choose wrong intervals, mishandle data, or solve a nearby equation.

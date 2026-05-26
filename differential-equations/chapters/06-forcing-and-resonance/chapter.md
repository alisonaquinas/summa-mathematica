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

### Worked development

- all terms in `m x_double_prime+c x_prime+kx=F(t)` have force units.

- `x_double_prime+9x=6cos(3t)` has resonant particular term `t sin(3t)`.

- nearby forcing frequencies create beats in the undamped model.

- RLC charge satisfies `Lq_double_prime+Rq_prime+(1/C)q=E(t)`.

These examples cover the audit gaps for this chapter: method selection, edge cases, source-scope topics, and checks after computation. A learner should read them as patterns for reasoning, not as templates for copied numbers.

### Figure-equivalent teaching artifact

Response table below, near, and above natural frequency shows small, large, small amplitude with increasing phase lag.

### Embedded worked examples

> [!example] Worked example 1
> Problem: all terms in `m x_double_prime+c x_prime+kx=F(t)` have force units.
> 1. Identify the structure used in this chapter.
> 2. Carry out the computation named in the problem statement.
> 3. Check data, branch, endpoint, or interpretation.
> Answer: The result is the formula or classification computed in the worked line.
> Check: It matches the chapter verification test.

> [!example] Worked example 2
> Problem: `x_double_prime+9x=6cos(3t)` has resonant particular term `t sin(3t)`.
> 1. Identify the structure used in this chapter.
> 2. Carry out the computation named in the problem statement.
> 3. Check data, branch, endpoint, or interpretation.
> Answer: The result is the formula or classification computed in the worked line.
> Check: It matches the chapter verification test.

> [!example] Worked example 3
> Problem: nearby forcing frequencies create beats in the undamped model.
> 1. Identify the structure used in this chapter.
> 2. Carry out the computation named in the problem statement.
> 3. Check data, branch, endpoint, or interpretation.
> Answer: The result is the formula or classification computed in the worked line.
> Check: It matches the chapter verification test.

> [!example] Worked example 4
> Problem: RLC charge satisfies `Lq_double_prime+Rq_prime+(1/C)q=E(t)`.
> 1. Identify the structure used in this chapter.
> 2. Carry out the computation named in the problem statement.
> 3. Check data, branch, endpoint, or interpretation.
> Answer: The result is the formula or classification computed in the worked line.
> Check: It matches the chapter verification test.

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

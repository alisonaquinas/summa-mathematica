---
title: Forcing And Resonance
status: tested
sources:
  - trench-elementary-differential-equations sections 5.4, 5.5, 6.1-6.3
  - differential-equations-repo-derived section 1
kg_deps:
  def:differential-equations-forcing-and-resonance: []
  thm:differential-equations-forcing-and-resonance-test:
    - def:differential-equations-forcing-and-resonance
exports:
  - def:differential-equations-forcing-and-resonance
  - thm:differential-equations-forcing-and-resonance-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use forcing and resonance without reducing it to a memorized formula?

## Objections

One objection says worked examples are enough. Another says the chapter title already tells the method. A third says checking is optional after algebra is finished.

## On The Contrary

A differential-equations answer is correct only when the equation form, data, hypotheses, and verification all agree.

## Main Answer

> [!def] Forcing And Resonance {#def:differential-equations-forcing-and-resonance}
> A forced oscillator has form `my''+cy'+ky=F(t)`, with inertia, damping, restoring force, and external forcing.

> [!thm] Forcing And Resonance Working Test {#thm:differential-equations-forcing-and-resonance-test}
> With positive damping and periodic forcing, the homogeneous solution is transient and a periodic particular solution is the steady-state response.
> [!proof]
> Positive damping gives homogeneous exponents with negative real part, so those terms decay. The particular solution remains tied to the forcing frequency.

The load-bearing ideas are: forced oscillators, damping, transient, steady state, resonance, beats, springs, RLC circuits.

### Forced spring

For `y''+2y'+5y=10cos t`, homogeneous roots are `-1 +/- 2i`, so `y_h=e^(-t)(C1cos2t+C2sin2t)`. Try `y_p=Acos t+Bsin t`. Substitution gives equations `4A+2B=10` and `-2A+4B=0`, so `A=2`, `B=1`. The transient is the exponential term; steady state is `2cos t+sin t`.

### Resonance and beats

For `y''+9y=cos3t`, forcing frequency equals natural frequency. Try `At sin3t`; substitution gives `6Acos3t`, so `y_p=(t/6)sin3t`. For `cos3.2t`, frequencies 3 and 3.2 interfere, producing beats rather than exact resonance.

### RLC analogy

A series RLC circuit satisfies `Lq''+Rq'+(1/C)q=E(t)`. Inductance acts like mass, resistance like damping, reciprocal capacitance like spring stiffness, and voltage like forcing.

## Working Method

1. Classify the equation and the data.
2. State why the method applies.
3. Solve while preserving constants, domains, and exceptional cases.
4. Verify by substitution and by the initial, boundary, qualitative, numerical, or modeling check.
5. Interpret the answer in the original variables.

## Common Failure Mode

The common failure is choosing a method from a surface pattern before checking hypotheses. The repair is to write one sentence before solving: `This method applies because ...`, and one sentence after solving: `This answer checks because ...`.

## Replies

To the first objection: examples teach only when the definition names what is being used. To the second: method names do not replace hypotheses. To the third: ODE work often creates lost equilibria, extraneous branches, wrong intervals, or data mismatches, so verification is part of the method.

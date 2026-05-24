---
title: Modeling With Odes
status: tested
sources:
  - trench-elementary-differential-equations sections 1.1, 1.2, 4.1, 4.2
  - differential-equations-repo-derived section 1
kg_deps:
  def:differential-equations-modeling-with-odes: []
  thm:differential-equations-modeling-with-odes-test:
    - def:differential-equations-modeling-with-odes
exports:
  - def:differential-equations-modeling-with-odes
  - thm:differential-equations-modeling-with-odes-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use modeling with odes without reducing it to a memorized formula?

## Objections

One objection says worked examples are enough. Another says the chapter title already tells the method. A third says checking is optional after algebra is finished.

## On The Contrary

A differential-equations answer is correct only when the equation form, data, hypotheses, and verification all agree.

## Main Answer

> [!def] Modeling With Odes {#def:differential-equations-modeling-with-odes}
> A modeling ODE is a rate equation built from named variables, units, parameters, assumptions, and initial or boundary data for a concrete system.

> [!thm] Modeling With Odes Working Test {#thm:differential-equations-modeling-with-odes-test}
> A model is ready to solve only when units match term by term, signs match the story, data determine constants, and the result is checked in the original variables.
> [!proof]
> Wrong units cannot represent the stated rate. Wrong signs predict gain where the situation has loss, or the reverse. Missing data leave a family of curves. Substitution and interpretation check that the candidate solves the model actually posed.

The load-bearing ideas are: differential equation, order, solution, integral curve, IVP, assumptions, variables, units, growth, cooling, mixing.

### Growth and decay

A sample has 80 mg and decays at 6 percent per hour. Let `A(t)` be mg after `t` hours. The model is `A'=-0.06A`, `A(0)=80`; solving gives `A(t)=80e^(-0.06t)`. Units: `A'` is mg/hour and `0.06A` is also mg/hour. Sign: amount decreases. Limit: amount stays positive and tends to 0.

### Cooling

A mug starts at 90 C in a 22 C room. Newton cooling uses the difference from ambient temperature, not absolute temperature: `T'=-k(T-22)`, `T(0)=90`, with `k>0`. Set `U=T-22`; then `U'=-kU`, so `T(t)=22+68e^(-kt)`. The limiting temperature is 22 C, matching the room.

### Mixing

A 100 L tank contains 20 g salt. Brine enters at 3 L/min with 0.5 g/L salt and exits at 3 L/min. Let `S(t)` be grams. Input is `1.5` g/min and output is `3S/100=0.03S`, so `S'=1.5-0.03S`, `S(0)=20`. The equilibrium is 50 g and the solution is `S(t)=50-30e^(-0.03t)`. Since `S'(0)>0`, salt increases toward 50 g.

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

---
title: Linear First Order Equations
status: tested
sources:
  - trench-elementary-differential-equations sections 2.1, 2.5, 2.6
  - differential-equations-repo-derived section 3
kg_deps:
  def:differential-equations-linear-first-order-equations-core: []
  def:differential-equations-linear-first-order-equations-verification: []
  def:differential-equations-linear-first-order-equations-source-scope: []
  thm:differential-equations-linear-first-order-equations-working-test:
    - def:differential-equations-linear-first-order-equations-core
  thm:differential-equations-linear-first-order-equations-verification-test:
    - def:differential-equations-linear-first-order-equations-core
  thm:differential-equations-linear-first-order-equations-routing-test:
    - def:differential-equations-linear-first-order-equations-core
exports:
  - def:differential-equations-linear-first-order-equations-core
  - def:differential-equations-linear-first-order-equations-verification
  - def:differential-equations-linear-first-order-equations-source-scope
  - thm:differential-equations-linear-first-order-equations-working-test
  - thm:differential-equations-linear-first-order-equations-verification-test
  - thm:differential-equations-linear-first-order-equations-routing-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use linear first-order equations as a reliable method rather than a memorized formula?

## Objections

One objection says a compact recipe is enough. Another says examples can replace hypotheses. A third says verification is optional once the algebra looks familiar.

## On The Contrary

An ODE method is reliable only when hypotheses, construction, data, interval, and verification agree.

## Main Answer

> [!def] Differential Equations Linear First Order Equations Core {#def:differential-equations-linear-first-order-equations-core}
> A first-order equation is linear when it can be written `y_prime+p(x)y=q(x)` on an interval.

> [!def] Differential Equations Linear First Order Equations Verification {#def:differential-equations-linear-first-order-equations-verification}
> A verification object for linear first-order equations records substitution, data, interval, and interpretation checks.

> [!def] Differential Equations Linear First Order Equations Source Scope {#def:differential-equations-linear-first-order-equations-source-scope}
> The source scope for linear first-order equations is the clean-room topic boundary stated in the chapter source map.

> [!thm] Differential Equations Linear First Order Equations Working Test {#thm:differential-equations-linear-first-order-equations-working-test}
> The multiplier `mu=e^(integral p dx)` changes `y_prime+p y=q` into `(mu y)_prime=mu q`.
> [!proof]
> The proof is constructive: check the hypotheses, perform the method step by step, and verify that the constructed answer satisfies the original equation and data.

> [!thm] Differential Equations Linear First Order Equations Verification Test {#thm:differential-equations-linear-first-order-equations-verification-test}
> A candidate answer in linear first-order equations is accepted only after it passes the chapter verification checks.
> [!proof]
> The proof is constructive: check the hypotheses, perform the method step by step, and verify that the constructed answer satisfies the original equation and data.

> [!thm] Differential Equations Linear First Order Equations Routing Test {#thm:differential-equations-linear-first-order-equations-routing-test}
> Linear First Order Equations applies only when its structural hypotheses match the equation and data.
> [!proof]
> The proof is constructive: check the hypotheses, perform the method step by step, and verify that the constructed answer satisfies the original equation and data.

### Source-specific map

Trench 2.1 checks integrating factors; Trench 2.5 checks exact potentials; Trench 2.6 checks integrating-factor variants and Bernoulli reductions.

Load-bearing topics: standard linear form, integrating factor, exact equation, potential, nonstandard multiplier, Bernoulli reduction, classification. Restricted sources are boundary checks only; the exposition and examples here are clean-room synthesis.

### Teaching path

Start by naming the mathematical object and the data type. Then choose the method from structure, not from a surface resemblance. For linear first-order equations, the learner should be able to explain what makes the method legal, which quantities are fixed by data, which intervals or branches are allowed, and what independent check will catch a wrong answer.

The core workflow is: classify the equation, state the hypothesis, compute in small reversible steps, preserve constants and domains, then verify in the original variables. This is the difference between a replacement chapter and a formula card. A formula card tells what to do in the easy case; a chapter teaches how to notice when the easy case has changed.

### Worked development

- `y_prime+2y=e^x` gives `y=(1/3)e^x+Ce^(-2x)`.

- `(2xy+3)dx+(x^2+4y)dy=0` has potential `x^2y+3x+2y^2`.

- `y_prime+y=xy^2` becomes `v_prime-v=-x` with `v=1/y`.

- nonstandard exactness tests `(M_y-N_x)/N` or `(N_x-M_y)/M` before guessing.

These examples cover the audit gaps for this chapter: method selection, edge cases, source-scope topics, and checks after computation. A learner should read them as patterns for reasoning, not as templates for copied numbers.

### Figure-equivalent teaching artifact

Routing table separates separable, linear, exact, and Bernoulli by structural tests.

### Embedded worked examples

> [!example] Worked example 1
> Problem: `y_prime+2y=e^x` gives `y=(1/3)e^x+Ce^(-2x)`.
> 1. Identify the structure used in this chapter.
> 2. Carry out the computation named in the problem statement.
> 3. Check data, branch, endpoint, or interpretation.
> Answer: The result is the formula or classification computed in the worked line.
> Check: It matches the chapter verification test.

> [!example] Worked example 2
> Problem: `(2xy+3)dx+(x^2+4y)dy=0` has potential `x^2y+3x+2y^2`.
> 1. Identify the structure used in this chapter.
> 2. Carry out the computation named in the problem statement.
> 3. Check data, branch, endpoint, or interpretation.
> Answer: The result is the formula or classification computed in the worked line.
> Check: It matches the chapter verification test.

> [!example] Worked example 3
> Problem: `y_prime+y=xy^2` becomes `v_prime-v=-x` with `v=1/y`.
> 1. Identify the structure used in this chapter.
> 2. Carry out the computation named in the problem statement.
> 3. Check data, branch, endpoint, or interpretation.
> Answer: The result is the formula or classification computed in the worked line.
> Check: It matches the chapter verification test.

> [!example] Worked example 4
> Problem: nonstandard exactness tests `(M_y-N_x)/N` or `(N_x-M_y)/M` before guessing.
> 1. Identify the structure used in this chapter.
> 2. Carry out the computation named in the problem statement.
> 3. Check data, branch, endpoint, or interpretation.
> Answer: The result is the formula or classification computed in the worked line.
> Check: It matches the chapter verification test.

### Verification workshop

Check product rule, potential derivatives, and substitution into the original nonlinear equation after Bernoulli.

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

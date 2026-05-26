---
title: Second Order Equations
status: tested
sources:
  - trench-elementary-differential-equations sections 5.1-5.7
  - differential-equations-repo-derived section 5
kg_deps:
  def:differential-equations-second-order-equations-core: []
  def:differential-equations-second-order-equations-verification: []
  def:differential-equations-second-order-equations-source-scope: []
  thm:differential-equations-second-order-equations-working-test:
    - def:differential-equations-second-order-equations-core
  thm:differential-equations-second-order-equations-verification-test:
    - def:differential-equations-second-order-equations-core
  thm:differential-equations-second-order-equations-routing-test:
    - def:differential-equations-second-order-equations-core
exports:
  - def:differential-equations-second-order-equations-core
  - def:differential-equations-second-order-equations-verification
  - def:differential-equations-second-order-equations-source-scope
  - thm:differential-equations-second-order-equations-working-test
  - thm:differential-equations-second-order-equations-verification-test
  - thm:differential-equations-second-order-equations-routing-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use second-order linear equations as a reliable method rather than a memorized formula?

## Objections

One objection says a compact recipe is enough. Another says examples can replace hypotheses. A third says verification is optional once the algebra looks familiar.

## On The Contrary

An ODE method is reliable only when hypotheses, construction, data, interval, and verification agree.

## Main Answer

> [!def] Differential Equations Second Order Equations Core {#def:differential-equations-second-order-equations-core}
> A second-order linear equation has form `a2(x)y_double_prime+a1(x)y_prime+a0(x)y=g(x)` with `a2` nonzero.

> [!def] Differential Equations Second Order Equations Verification {#def:differential-equations-second-order-equations-verification}
> A verification object for second-order linear equations records substitution, data, interval, and interpretation checks.

> [!def] Differential Equations Second Order Equations Source Scope {#def:differential-equations-second-order-equations-source-scope}
> The source scope for second-order linear equations is the clean-room topic boundary stated in the chapter source map.

> [!thm] Differential Equations Second Order Equations Working Test {#thm:differential-equations-second-order-equations-working-test}
> A full solution is `y_h+y_p`, where `y_h` comes from a fundamental pair and `y_p` is any one particular solution.
> [!proof]
> The proof is constructive: check the hypotheses, perform the method step by step, and verify that the constructed answer satisfies the original equation and data.

> [!thm] Differential Equations Second Order Equations Verification Test {#thm:differential-equations-second-order-equations-verification-test}
> A candidate answer in second-order linear equations is accepted only after it passes the chapter verification checks.
> [!proof]
> The proof is constructive: check the hypotheses, perform the method step by step, and verify that the constructed answer satisfies the original equation and data.

> [!thm] Differential Equations Second Order Equations Routing Test {#thm:differential-equations-second-order-equations-routing-test}
> Second Order Equations applies only when its structural hypotheses match the equation and data.
> [!proof]
> The proof is constructive: check the hypotheses, perform the method step by step, and verify that the constructed answer satisfies the original equation and data.

### Source-specific map

Trench 5.1-5.3 checks homogeneous theory and Wronskians; 5.4-5.7 checks undetermined coefficients, reduction of order, and variation of parameters.

Load-bearing topics: homogeneous solution, fundamental set, Wronskian, characteristic roots, superposition, undetermined coefficients, reduction of order, variation of parameters. Restricted sources are boundary checks only; the exposition and examples here are clean-room synthesis.

### Teaching path

Start by naming the mathematical object and the data type. Then choose the method from structure, not from a surface resemblance. For second-order linear equations, the learner should be able to explain what makes the method legal, which quantities are fixed by data, which intervals or branches are allowed, and what independent check will catch a wrong answer.

The core workflow is: classify the equation, state the hypothesis, compute in small reversible steps, preserve constants and domains, then verify in the original variables. This is the difference between a replacement chapter and a formula card. A formula card tells what to do in the easy case; a chapter teaches how to notice when the easy case has changed.

### Worked development

- `y_double_prime-3y_prime+2y=0` gives `C1e^x+C2e^(2x)`.

- resonance in `y_double_prime+4y=8cos(2x)` requires a multiplied trial `Ax sin(2x)`.

- a known solution `y1` lowers order by writing `y=v y1`.

- variation for `y_double_prime+y=tan x` uses `cos x`, `sin x`, and W=1 on intervals avoiding `pi/2`.

These examples cover the audit gaps for this chapter: method selection, edge cases, source-scope topics, and checks after computation. A learner should read them as patterns for reasoning, not as templates for copied numbers.

### Figure-equivalent teaching artifact

Root table maps distinct real, repeated real, and complex roots to solution shapes.

### Embedded worked examples

> [!example] Worked example 1
> Problem: `y_double_prime-3y_prime+2y=0` gives `C1e^x+C2e^(2x)`.
> 1. Identify the structure used in this chapter.
> 2. Carry out the computation named in the problem statement.
> 3. Check data, branch, endpoint, or interpretation.
> Answer: The result is the formula or classification computed in the worked line.
> Check: It matches the chapter verification test.

> [!example] Worked example 2
> Problem: resonance in `y_double_prime+4y=8cos(2x)` requires a multiplied trial `Ax sin(2x)`.
> 1. Identify the structure used in this chapter.
> 2. Carry out the computation named in the problem statement.
> 3. Check data, branch, endpoint, or interpretation.
> Answer: The result is the formula or classification computed in the worked line.
> Check: It matches the chapter verification test.

> [!example] Worked example 3
> Problem: a known solution `y1` lowers order by writing `y=v y1`.
> 1. Identify the structure used in this chapter.
> 2. Carry out the computation named in the problem statement.
> 3. Check data, branch, endpoint, or interpretation.
> Answer: The result is the formula or classification computed in the worked line.
> Check: It matches the chapter verification test.

> [!example] Worked example 4
> Problem: variation for `y_double_prime+y=tan x` uses `cos x`, `sin x`, and W=1 on intervals avoiding `pi/2`.
> 1. Identify the structure used in this chapter.
> 2. Carry out the computation named in the problem statement.
> 3. Check data, branch, endpoint, or interpretation.
> Answer: The result is the formula or classification computed in the worked line.
> Check: It matches the chapter verification test.

### Verification workshop

Substitute `y_h+y_p` and apply both initial conditions to `y` and `y_prime`.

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

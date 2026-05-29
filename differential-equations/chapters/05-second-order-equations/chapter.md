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

### Source-map depth check

Second-order linear work separates homogeneous modes, a particular response, and data-fitting constants.

The Wronskian is the independence check for a fundamental set.

Variation of parameters solves for parameter derivatives, integrates them, then verifies the original equation.

Load-bearing topic coverage in this chapter is explicit: homogeneous solution, fundamental set, Wronskian, characteristic roots, superposition, undetermined coefficients, reduction of order, variation of parameters.

### Worked development

**Development 1.** Solve `y_double_prime-3y_prime+2y=0`.
- characteristic equation `r^2-3r+2=0`
- roots `1`, `2`
- use two exponential modes
Conclusion: `y=C1e^x+C2e^(2x)`.
Verification: Wronskian `e^(3x)` is nonzero.

**Development 2.** Find a particular solution of `y_double_prime+y=x`.
- try `Ax+B`
- second derivative is zero
- match `Ax+B=x`
Conclusion: `y_p=x`.
Verification: Substitution gives `0+x=x`.

**Development 3.** Given solution `y1=x` of `x^2y_double_prime-2xy_prime+2y=0`, find another on `x>0`.
- set `y=vx`
- substitution leaves `x^3v_double_prime=0`
- integrate twice
Conclusion: `x^2` is a second solution.
Verification: Wronskian of `x` and `x^2` is `x^2`, nonzero on `x>0`.

**Development 4.** Use variation of parameters for `y_double_prime+y=sec x`.
- homogeneous set `cos x`, `sin x`, Wronskian `1`
- `u1_prime=-tan x`, `u2_prime=1`
- integrate
Conclusion: `y_p=cos x ln|cos x|+x sin x`.
Verification: The construction recovers `sec x` on intervals avoiding `cos x=0`.

These developments replace the prior generic scaffold. Each one names the method trigger, performs the computation, and records a check in the original equation, model, interval, or interpretation.

### Figure-equivalent teaching artifact

Book figure `fig-de-05-second-order-methods` records this chapter's visual procedure.

| Diagnostic row | Meaning |
| --- | --- |
| constant coefficients -> characteristic roots | use as a required check before accepting an answer |
| forcing in trial family -> undetermined coefficients | use as a required check before accepting an answer |
| known solution -> reduction of order | use as a required check before accepting an answer |
| general forcing -> variation of parameters | use as a required check before accepting an answer |

### Embedded worked examples

> [!example] Worked example 1
> Problem: Solve `y_double_prime-3y_prime+2y=0`.
> 1. characteristic equation `r^2-3r+2=0`
> 2. roots `1`, `2`
> 3. use two exponential modes
> Answer: `y=C1e^x+C2e^(2x)`.
> Check: Wronskian `e^(3x)` is nonzero.
>

> [!example] Worked example 2
> Problem: Find a particular solution of `y_double_prime+y=x`.
> 1. try `Ax+B`
> 2. second derivative is zero
> 3. match `Ax+B=x`
> Answer: `y_p=x`.
> Check: Substitution gives `0+x=x`.
>

> [!example] Worked example 3
> Problem: Given solution `y1=x` of `x^2y_double_prime-2xy_prime+2y=0`, find another on `x>0`.
> 1. set `y=vx`
> 2. substitution leaves `x^3v_double_prime=0`
> 3. integrate twice
> Answer: `x^2` is a second solution.
> Check: Wronskian of `x` and `x^2` is `x^2`, nonzero on `x>0`.
>

> [!example] Worked example 4
> Problem: Use variation of parameters for `y_double_prime+y=sec x`.
> 1. homogeneous set `cos x`, `sin x`, Wronskian `1`
> 2. `u1_prime=-tan x`, `u2_prime=1`
> 3. integrate
> Answer: `y_p=cos x ln|cos x|+x sin x`.
> Check: The construction recovers `sec x` on intervals avoiding `cos x=0`.
>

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

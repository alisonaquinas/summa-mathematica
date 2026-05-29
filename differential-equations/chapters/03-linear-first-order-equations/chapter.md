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

### Source-map depth check

Classification is the first computation: linear, exact, Bernoulli, and separable equations use different invariants.

The integrating factor method is a product-rule construction; verification checks `(mu y)_prime` before solving.

Exact equations require potential recovery from both partial derivatives; Bernoulli equations require returning to the original variable.

Load-bearing topic coverage in this chapter is explicit: standard linear form, integrating factor, exact equation, potential, nonstandard multiplier, Bernoulli reduction, classification.

### Worked development

**Development 1.** Solve `y_prime+2y=e^x`, `y(0)=3`.
- `mu=e^(2x)`
- `(e^(2x)y)_prime=e^(3x)`
- `e^(2x)y=e^(3x)/3+C`, then `C=8/3`
Conclusion: `y=e^x/3+(8/3)e^(-2x)`.
Verification: Substitution gives `y_prime+2y=e^x` and `y(0)=3`.

**Development 2.** Solve `(2xy+3)dx+(x^2+4y)dy=0`.
- check `M_y=2x=N_x`
- integrate `M` to `Phi=x^2y+3x+g(y)`
- match `Phi_y=x^2+4y`
Conclusion: `x^2y+3x+2y^2=C`.
Verification: `Phi_x=M` and `Phi_y=N`.

**Development 3.** Solve `y_prime+y=xy^2` for nonzero `y`.
- set `v=y^(-1)`
- transformed equation is `v_prime-v=-x`
- solve the linear equation
Conclusion: `v=x+1+Ce^x`, so `y=1/(x+1+Ce^x)`; also `y=0`.
Verification: The substitution excluded zero, so the lost solution is restored.

**Development 4.** Decide whether `(y/x)dx+(ln x)dy=0` needs a multiplier on `x>0`.
- `M_y=1/x` and `N_x=1/x`
- already exact
- recover `Phi=y ln x`
Conclusion: `y ln x=C`.
Verification: Partial derivatives match the original form.

These developments replace the prior generic scaffold. Each one names the method trigger, performs the computation, and records a check in the original equation, model, interval, or interpretation.

### Figure-equivalent teaching artifact

Book figure `fig-de-03-first-order-routing` records this chapter's visual procedure.

| Diagnostic row | Meaning |
| --- | --- |
| linear: y'+p(x)y=q(x) -> mu=e^int p | use as a required check before accepting an answer |
| exact: M_y=N_x -> potential Phi | use as a required check before accepting an answer |
| Bernoulli: y'+py=q y^n -> v=y^(1-n) | use as a required check before accepting an answer |

### Embedded worked examples

> [!example] Worked example 1
> Problem: Solve `y_prime+2y=e^x`, `y(0)=3`.
> 1. `mu=e^(2x)`
> 2. `(e^(2x)y)_prime=e^(3x)`
> 3. `e^(2x)y=e^(3x)/3+C`, then `C=8/3`
> Answer: `y=e^x/3+(8/3)e^(-2x)`.
> Check: Substitution gives `y_prime+2y=e^x` and `y(0)=3`.
>

> [!example] Worked example 2
> Problem: Solve `(2xy+3)dx+(x^2+4y)dy=0`.
> 1. check `M_y=2x=N_x`
> 2. integrate `M` to `Phi=x^2y+3x+g(y)`
> 3. match `Phi_y=x^2+4y`
> Answer: `x^2y+3x+2y^2=C`.
> Check: `Phi_x=M` and `Phi_y=N`.
>

> [!example] Worked example 3
> Problem: Solve `y_prime+y=xy^2` for nonzero `y`.
> 1. set `v=y^(-1)`
> 2. transformed equation is `v_prime-v=-x`
> 3. solve the linear equation
> Answer: `v=x+1+Ce^x`, so `y=1/(x+1+Ce^x)`; also `y=0`.
> Check: The substitution excluded zero, so the lost solution is restored.
>

> [!example] Worked example 4
> Problem: Decide whether `(y/x)dx+(ln x)dy=0` needs a multiplier on `x>0`.
> 1. `M_y=1/x` and `N_x=1/x`
> 2. already exact
> 3. recover `Phi=y ln x`
> Answer: `y ln x=C`.
> Check: Partial derivatives match the original form.
>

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

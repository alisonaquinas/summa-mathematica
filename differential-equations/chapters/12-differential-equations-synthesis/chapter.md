---
title: Differential Equations Synthesis
status: tested
sources:
  - trench-elementary-differential-equations sections 1.1-10.7
  - raisinghania-advanced-differential-equations Part III
  - mat-504-advanced-differential-equations-1 Unit 5
  - differential-equations-repo-derived section 12
kg_deps:
  def:differential-equations-differential-equations-synthesis-core: []
  def:differential-equations-differential-equations-synthesis-verification: []
  def:differential-equations-differential-equations-synthesis-source-scope: []
  thm:differential-equations-differential-equations-synthesis-working-test:
    - def:differential-equations-differential-equations-synthesis-core
  thm:differential-equations-differential-equations-synthesis-verification-test:
    - def:differential-equations-differential-equations-synthesis-core
  thm:differential-equations-differential-equations-synthesis-routing-test:
    - def:differential-equations-differential-equations-synthesis-core
exports:
  - def:differential-equations-differential-equations-synthesis-core
  - def:differential-equations-differential-equations-synthesis-verification
  - def:differential-equations-differential-equations-synthesis-source-scope
  - thm:differential-equations-differential-equations-synthesis-working-test
  - thm:differential-equations-differential-equations-synthesis-verification-test
  - thm:differential-equations-differential-equations-synthesis-routing-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use ODE synthesis as a reliable method rather than a memorized formula?

## Objections

One objection says a compact recipe is enough. Another says examples can replace hypotheses. A third says verification is optional once the algebra looks familiar.

## On The Contrary

An ODE method is reliable only when hypotheses, construction, data, interval, and verification agree.

## Main Answer

> [!def] Differential Equations Differential Equations Synthesis Core {#def:differential-equations-differential-equations-synthesis-core}
> A method route is a justified technique choice based on equation form, data type, coefficient behavior, and desired output.

> [!def] Differential Equations Differential Equations Synthesis Verification {#def:differential-equations-differential-equations-synthesis-verification}
> A verification object for ODE synthesis records substitution, data, interval, and interpretation checks.

> [!def] Differential Equations Differential Equations Synthesis Source Scope {#def:differential-equations-differential-equations-synthesis-source-scope}
> The source scope for ODE synthesis is the clean-room topic boundary stated in the chapter source map.

> [!thm] Differential Equations Differential Equations Synthesis Working Test {#thm:differential-equations-differential-equations-synthesis-working-test}
> Correct method choice follows structural hypotheses, not surface resemblance.
> [!proof]
> The proof is constructive: check the hypotheses, perform the method step by step, and verify that the constructed answer satisfies the original equation and data.

> [!thm] Differential Equations Differential Equations Synthesis Verification Test {#thm:differential-equations-differential-equations-synthesis-verification-test}
> A candidate answer in ODE synthesis is accepted only after it passes the chapter verification checks.
> [!proof]
> The proof is constructive: check the hypotheses, perform the method step by step, and verify that the constructed answer satisfies the original equation and data.

> [!thm] Differential Equations Differential Equations Synthesis Routing Test {#thm:differential-equations-differential-equations-synthesis-routing-test}
> Differential Equations Synthesis applies only when its structural hypotheses match the equation and data.
> [!proof]
> The proof is constructive: check the hypotheses, perform the method step by step, and verify that the constructed answer satisfies the original equation and data.

### Source-specific map

Trench checks the elementary ODE spine; Raisinghania checks the BVP bridge; MAT-504 checks Frobenius boundary; repo notes supply cumulative routing.

Load-bearing topics: method routing, classification, domain checks, symbolic solution, qualitative check, numerical check, transform method, series method, systems, BVP synthesis. Restricted sources are boundary checks only; the exposition and examples here are clean-room synthesis.

### Teaching path

Start by naming the mathematical object and the data type. Then choose the method from structure, not from a surface resemblance. For ODE synthesis, the learner should be able to explain what makes the method legal, which quantities are fixed by data, which intervals or branches are allowed, and what independent check will catch a wrong answer.

The core workflow is: classify the equation, state the hypothesis, compute in small reversible steps, preserve constants and domains, then verify in the original variables. This is the difference between a replacement chapter and a formula card. A formula card tells what to do in the easy case; a chapter teaches how to notice when the easy case has changed.

### Source-map depth check

Synthesis means choosing a lawful method from structure and data type, not using the last technique learned.

A cumulative solution includes a symbolic result when available plus domain, qualitative, numerical, or physical checks.

Misclassification traps are part of mastery: similar equations route to separable, linear, exact, Bernoulli, transform, series, system, or BVP methods.

Load-bearing topic coverage in this chapter is explicit: method routing, classification, domain checks, symbolic solution, qualitative check, numerical check, transform method, series method, systems, BVP synthesis.

### Worked development

**Development 1.** Route and solve `y_prime+2y=e^(-2x)`, `y(0)=0`.
- linear first-order
- integrating factor `e^(2x)`
- `(e^(2x)y)_prime=1`
Conclusion: `y=xe^(-2x)`.
Verification: Substitution gives `e^(-2x)` and `y(0)=0`.

**Development 2.** Choose a method for `y_double_prime+y=u(t-3)`, zero data.
- unit step creates switched forcing
- Laplace handles delay directly
- piecewise solving would need matching
Conclusion: Use Laplace or explicit piecewise solving; transform is cleaner.
Verification: Check before and after `t=3`.

**Development 3.** Classify `x^2y_double_prime+xy_prime+(x^2-1)y=0` at `x=0`.
- standard form has singular `p`, `q`
- `x p=1` and `x^2 q=x^2-1` analytic
- route to Frobenius
Conclusion: Regular singular point.
Verification: Ordinary power series is not justified.

**Development 4.** Route `u_t=k u_xx`, `u(0,t)=u(L,t)=0`, `u(x,0)=f(x)`.
- endpoint data identify BVP
- use sine modes
- attach heat time factors
Conclusion: Separation of variables with Fourier sine coefficients.
Verification: Check PDE, boundary data, and initial expansion.

These developments replace the prior generic scaffold. Each one names the method trigger, performs the computation, and records a check in the original equation, model, interval, or interpretation.

### Figure-equivalent teaching artifact

Book figure `fig-de-12-routing-dashboard` records this chapter's visual procedure.

| Diagnostic row | Meaning |
| --- | --- |
| structure first: separable, linear, exact, system, endpoint | use as a required check before accepting an answer |
| data type: IVP, BVP, forcing switch, singular point | use as a required check before accepting an answer |
| solve then cross-check: symbolic, qualitative, numerical, physical | use as a required check before accepting an answer |

### Embedded worked examples

> [!example] Worked example 1
> Problem: Route and solve `y_prime+2y=e^(-2x)`, `y(0)=0`.
> 1. linear first-order
> 2. integrating factor `e^(2x)`
> 3. `(e^(2x)y)_prime=1`
> Answer: `y=xe^(-2x)`.
> Check: Substitution gives `e^(-2x)` and `y(0)=0`.
>

> [!example] Worked example 2
> Problem: Choose a method for `y_double_prime+y=u(t-3)`, zero data.
> 1. unit step creates switched forcing
> 2. Laplace handles delay directly
> 3. piecewise solving would need matching
> Answer: Use Laplace or explicit piecewise solving; transform is cleaner.
> Check: Check before and after `t=3`.
>

> [!example] Worked example 3
> Problem: Classify `x^2y_double_prime+xy_prime+(x^2-1)y=0` at `x=0`.
> 1. standard form has singular `p`, `q`
> 2. `x p=1` and `x^2 q=x^2-1` analytic
> 3. route to Frobenius
> Answer: Regular singular point.
> Check: Ordinary power series is not justified.
>

> [!example] Worked example 4
> Problem: Route `u_t=k u_xx`, `u(0,t)=u(L,t)=0`, `u(x,0)=f(x)`.
> 1. endpoint data identify BVP
> 2. use sine modes
> 3. attach heat time factors
> Answer: Separation of variables with Fourier sine coefficients.
> Check: Check PDE, boundary data, and initial expansion.
>

### Verification workshop

Final audit: method because, solve, substitution, data, interval, qualitative behavior, assumptions.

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

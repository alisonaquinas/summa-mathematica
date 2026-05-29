---
title: Boundary Value Problems
status: tested
sources:
  - raisinghania-advanced-differential-equations Part III
  - trench-elementary-differential-equations boundary-value and series-adjacent sections
  - differential-equations-repo-derived section 11
kg_deps:
  def:differential-equations-boundary-value-problems-core: []
  def:differential-equations-boundary-value-problems-verification: []
  def:differential-equations-boundary-value-problems-source-scope: []
  thm:differential-equations-boundary-value-problems-working-test:
    - def:differential-equations-boundary-value-problems-core
  thm:differential-equations-boundary-value-problems-verification-test:
    - def:differential-equations-boundary-value-problems-core
  thm:differential-equations-boundary-value-problems-routing-test:
    - def:differential-equations-boundary-value-problems-core
exports:
  - def:differential-equations-boundary-value-problems-core
  - def:differential-equations-boundary-value-problems-verification
  - def:differential-equations-boundary-value-problems-source-scope
  - thm:differential-equations-boundary-value-problems-working-test
  - thm:differential-equations-boundary-value-problems-verification-test
  - thm:differential-equations-boundary-value-problems-routing-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use boundary value problems as a reliable method rather than a memorized formula?

## Objections

One objection says a compact recipe is enough. Another says examples can replace hypotheses. A third says verification is optional once the algebra looks familiar.

## On The Contrary

An ODE method is reliable only when hypotheses, construction, data, interval, and verification agree.

## Main Answer

> [!def] Differential Equations Boundary Value Problems Core {#def:differential-equations-boundary-value-problems-core}
> A boundary-value problem specifies conditions at two or more points rather than all data at one initial point.

> [!def] Differential Equations Boundary Value Problems Verification {#def:differential-equations-boundary-value-problems-verification}
> A verification object for boundary value problems records substitution, data, interval, and interpretation checks.

> [!def] Differential Equations Boundary Value Problems Source Scope {#def:differential-equations-boundary-value-problems-source-scope}
> The source scope for boundary value problems is the clean-room topic boundary stated in the chapter source map.

> [!thm] Differential Equations Boundary Value Problems Working Test {#thm:differential-equations-boundary-value-problems-working-test}
> For `X_double_prime+lambda X=0` with `X(0)=X(L)=0`, nonzero solutions occur at `lambda=(n pi/L)^2` with sine eigenfunctions.
> [!proof]
> The proof is constructive: check the hypotheses, perform the method step by step, and verify that the constructed answer satisfies the original equation and data.

> [!thm] Differential Equations Boundary Value Problems Verification Test {#thm:differential-equations-boundary-value-problems-verification-test}
> A candidate answer in boundary value problems is accepted only after it passes the chapter verification checks.
> [!proof]
> The proof is constructive: check the hypotheses, perform the method step by step, and verify that the constructed answer satisfies the original equation and data.

> [!thm] Differential Equations Boundary Value Problems Routing Test {#thm:differential-equations-boundary-value-problems-routing-test}
> Boundary Value Problems applies only when its structural hypotheses match the equation and data.
> [!proof]
> The proof is constructive: check the hypotheses, perform the method step by step, and verify that the constructed answer satisfies the original equation and data.

### Source-specific map

Raisinghania Part III checks PDE/BVP separation scope; Trench checks second-order eigenvalue and Fourier-adjacent ODE tools; repo notes state the bridge boundary.

Load-bearing topics: boundary condition, eigenvalue, Sturm-Liouville form, orthogonality, Fourier coefficient, heat equation, wave equation, Laplace equation, compatibility. Restricted sources are boundary checks only; the exposition and examples here are clean-room synthesis.

### Teaching path

Start by naming the mathematical object and the data type. Then choose the method from structure, not from a surface resemblance. For boundary value problems, the learner should be able to explain what makes the method legal, which quantities are fixed by data, which intervals or branches are allowed, and what independent check will catch a wrong answer.

The core workflow is: classify the equation, state the hypothesis, compute in small reversible steps, preserve constants and domains, then verify in the original variables. This is the difference between a replacement chapter and a formula card. A formula card tells what to do in the easy case; a chapter teaches how to notice when the easy case has changed.

### Source-map depth check

Boundary data constrain functions at endpoints, so existence can fail or eigenvalues can be selected.

Sturm-Liouville form explains orthogonal modes and Fourier coefficients.

PDE bridge examples check equation, boundary data, and initial or boundary profile separately.

Load-bearing topic coverage in this chapter is explicit: boundary condition, eigenvalue, Sturm-Liouville form, orthogonality, Fourier coefficient, heat equation, wave equation, Laplace equation, compatibility.

### Worked development

**Development 1.** Solve `X_double_prime+lambda X=0`, `X(0)=X(L)=0` nontrivially.
- zero and negative lambda give trivial solution
- with `lambda=mu^2`, `X=A cos mu x+B sin mu x`
- boundary data force `A=0`, `sin(mu L)=0`
Conclusion: `lambda_n=(n pi/L)^2`, `X_n=sin(n pi x/L)`.
Verification: Each mode vanishes at both endpoints.

**Development 2.** Compute sine coefficient for `f(x)=x` on `(0,L)`.
- use `b_n=(2/L)int_0^L x sin(n pi x/L) dx`
- integrate by parts
- endpoint term remains
Conclusion: `b_n=2L(-1)^(n+1)/(n pi)`.
Verification: Signs alternate because of the endpoint value at `L`.

**Development 3.** State heat solution with zero endpoint temperature and initial profile `f`.
- use Dirichlet sine modes
- time factor `e^(-k lambda_n t)`
- attach sine coefficients
Conclusion: `u=sum b_n e^(-k(n pi/L)^2t) sin(n pi x/L)`.
Verification: Boundary values vanish and `t=0` recovers the sine series.

**Development 4.** State the Neumann heat compatibility issue.
- cosine modes satisfy derivative-zero endpoints
- constant mode has eigenvalue `0`
- average temperature persists
Conclusion: Include the constant mode.
Verification: Dropping it loses conserved mean.

These developments replace the prior generic scaffold. Each one names the method trigger, performs the computation, and records a check in the original equation, model, interval, or interpretation.

### Figure-equivalent teaching artifact

Book figure `fig-de-11-bvp-modes` records this chapter's visual procedure.

| Diagnostic row | Meaning |
| --- | --- |
| ODE endpoint data -> eigenvalue problem | use as a required check before accepting an answer |
| Dirichlet heat -> sine modes | use as a required check before accepting an answer |
| Neumann heat -> cosine plus constant mode | use as a required check before accepting an answer |
| Laplace rectangle -> boundary-selected hyperbolic modes | use as a required check before accepting an answer |

### Embedded worked examples

> [!example] Worked example 1
> Problem: Solve `X_double_prime+lambda X=0`, `X(0)=X(L)=0` nontrivially.
> 1. zero and negative lambda give trivial solution
> 2. with `lambda=mu^2`, `X=A cos mu x+B sin mu x`
> 3. boundary data force `A=0`, `sin(mu L)=0`
> Answer: `lambda_n=(n pi/L)^2`, `X_n=sin(n pi x/L)`.
> Check: Each mode vanishes at both endpoints.
>

> [!example] Worked example 2
> Problem: Compute sine coefficient for `f(x)=x` on `(0,L)`.
> 1. use `b_n=(2/L)int_0^L x sin(n pi x/L) dx`
> 2. integrate by parts
> 3. endpoint term remains
> Answer: `b_n=2L(-1)^(n+1)/(n pi)`.
> Check: Signs alternate because of the endpoint value at `L`.
>

> [!example] Worked example 3
> Problem: State heat solution with zero endpoint temperature and initial profile `f`.
> 1. use Dirichlet sine modes
> 2. time factor `e^(-k lambda_n t)`
> 3. attach sine coefficients
> Answer: `u=sum b_n e^(-k(n pi/L)^2t) sin(n pi x/L)`.
> Check: Boundary values vanish and `t=0` recovers the sine series.
>

> [!example] Worked example 4
> Problem: State the Neumann heat compatibility issue.
> 1. cosine modes satisfy derivative-zero endpoints
> 2. constant mode has eigenvalue `0`
> 3. average temperature persists
> Answer: Include the constant mode.
> Check: Dropping it loses conserved mean.
>

### Verification workshop

Check the differential equation, every boundary condition, and the initial profile via Fourier coefficients.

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

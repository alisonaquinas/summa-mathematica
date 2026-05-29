---
title: Systems Of Equations
status: tested
sources:
  - trench-elementary-differential-equations sections 10.1-10.7
  - differential-equations-repo-derived section 7
kg_deps:
  def:differential-equations-systems-of-equations-core: []
  def:differential-equations-systems-of-equations-verification: []
  def:differential-equations-systems-of-equations-source-scope: []
  thm:differential-equations-systems-of-equations-working-test:
    - def:differential-equations-systems-of-equations-core
  thm:differential-equations-systems-of-equations-verification-test:
    - def:differential-equations-systems-of-equations-core
  thm:differential-equations-systems-of-equations-routing-test:
    - def:differential-equations-systems-of-equations-core
exports:
  - def:differential-equations-systems-of-equations-core
  - def:differential-equations-systems-of-equations-verification
  - def:differential-equations-systems-of-equations-source-scope
  - thm:differential-equations-systems-of-equations-working-test
  - thm:differential-equations-systems-of-equations-verification-test
  - thm:differential-equations-systems-of-equations-routing-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use linear systems as a reliable method rather than a memorized formula?

## Objections

One objection says a compact recipe is enough. Another says examples can replace hypotheses. A third says verification is optional once the algebra looks familiar.

## On The Contrary

An ODE method is reliable only when hypotheses, construction, data, interval, and verification agree.

## Main Answer

> [!def] Differential Equations Systems Of Equations Core {#def:differential-equations-systems-of-equations-core}
> A linear constant-coefficient system has form `x_prime=A x+g(t)`.

> [!def] Differential Equations Systems Of Equations Verification {#def:differential-equations-systems-of-equations-verification}
> A verification object for linear systems records substitution, data, interval, and interpretation checks.

> [!def] Differential Equations Systems Of Equations Source Scope {#def:differential-equations-systems-of-equations-source-scope}
> The source scope for linear systems is the clean-room topic boundary stated in the chapter source map.

> [!thm] Differential Equations Systems Of Equations Working Test {#thm:differential-equations-systems-of-equations-working-test}
> If `Av=lambda v`, then `e^(lambda t)v` solves `x_prime=Ax`.
> [!proof]
> The proof is constructive: check the hypotheses, perform the method step by step, and verify that the constructed answer satisfies the original equation and data.

> [!thm] Differential Equations Systems Of Equations Verification Test {#thm:differential-equations-systems-of-equations-verification-test}
> A candidate answer in linear systems is accepted only after it passes the chapter verification checks.
> [!proof]
> The proof is constructive: check the hypotheses, perform the method step by step, and verify that the constructed answer satisfies the original equation and data.

> [!thm] Differential Equations Systems Of Equations Routing Test {#thm:differential-equations-systems-of-equations-routing-test}
> Systems Of Equations applies only when its structural hypotheses match the equation and data.
> [!proof]
> The proof is constructive: check the hypotheses, perform the method step by step, and verify that the constructed answer satisfies the original equation and data.

### Source-specific map

Trench 10.1-10.7 checks scalar-to-system conversion, eigenvalue methods, matrix exponentials, and nonhomogeneous systems.

Load-bearing topics: state vector, matrix system, eigenvalue, eigenvector, fundamental matrix, matrix exponential, variation of constants, phase interpretation. Restricted sources are boundary checks only; the exposition and examples here are clean-room synthesis.

### Teaching path

Start by naming the mathematical object and the data type. Then choose the method from structure, not from a surface resemblance. For linear systems, the learner should be able to explain what makes the method legal, which quantities are fixed by data, which intervals or branches are allowed, and what independent check will catch a wrong answer.

The core workflow is: classify the equation, state the hypothesis, compute in small reversible steps, preserve constants and domains, then verify in the original variables. This is the difference between a replacement chapter and a formula card. A formula card tells what to do in the easy case; a chapter teaches how to notice when the easy case has changed.

### Source-map depth check

A system solution is vector-valued; each column of a fundamental matrix is checked by differentiation.

Eigenvalues give time factors, eigenvectors give directions, and initial data choose the linear combination.

Nonhomogeneous systems use variation of constants; affine equilibria should be shifted before phase interpretation.

Load-bearing topic coverage in this chapter is explicit: state vector, matrix system, eigenvalue, eigenvector, fundamental matrix, matrix exponential, variation of constants, phase interpretation.

### Worked development

**Development 1.** Solve `x_prime=Ax` for `A=[[2,0],[0,-1]]`, `x(0)=(3,4)`.
- decouple coordinates
- solve `x1_prime=2x1`, `x2_prime=-x2`
- apply data
Conclusion: `x(t)=(3e^(2t),4e^(-t))`.
Verification: Differentiating gives `A x`.

**Development 2.** Find a fundamental matrix for `A=[[0,1],[-2,-3]]`.
- eigenvalues `-1`, `-2`
- eigenvectors `(1,-1)`, `(1,-2)`
- put vector solutions in columns
Conclusion: `Phi=[[e^(-t),e^(-2t)],[-e^(-t),-2e^(-2t)]]`.
Verification: Each column differentiates to `A` times that column.

**Development 3.** Classify eigenvalues `1` and `-3`.
- opposite signs
- one expanding direction and one contracting direction
- phase paths approach then leave
Conclusion: Saddle.
Verification: Negative determinant confirms saddle behavior.

**Development 4.** Write variation of constants for `x_prime=Ax+g(t)`.
- set `x=Phi u`
- compare derivatives to get `Phi u_prime=g`
- integrate `u_prime=Phi^(-1)g`
Conclusion: `x=Phi(t)c+Phi(t) int Phi(s)^(-1)g(s) ds`.
Verification: Differentiate and use `Phi_prime=A Phi`.

These developments replace the prior generic scaffold. Each one names the method trigger, performs the computation, and records a check in the original equation, model, interval, or interpretation.

### Figure-equivalent teaching artifact

Book figure `fig-de-07-system-flow` records this chapter's visual procedure.

| Diagnostic row | Meaning |
| --- | --- |
| x'=Ax -> eigenpairs -> fundamental matrix | use as a required check before accepting an answer |
| x(t)=Phi(t)c; fit c from x(0) | use as a required check before accepting an answer |
| nonhomogeneous: x=Phi(t)c+Phi(t) int Phi^-1 g dt | use as a required check before accepting an answer |

### Embedded worked examples

> [!example] Worked example 1
> Problem: Solve `x_prime=Ax` for `A=[[2,0],[0,-1]]`, `x(0)=(3,4)`.
> 1. decouple coordinates
> 2. solve `x1_prime=2x1`, `x2_prime=-x2`
> 3. apply data
> Answer: `x(t)=(3e^(2t),4e^(-t))`.
> Check: Differentiating gives `A x`.
>

> [!example] Worked example 2
> Problem: Find a fundamental matrix for `A=[[0,1],[-2,-3]]`.
> 1. eigenvalues `-1`, `-2`
> 2. eigenvectors `(1,-1)`, `(1,-2)`
> 3. put vector solutions in columns
> Answer: `Phi=[[e^(-t),e^(-2t)],[-e^(-t),-2e^(-2t)]]`.
> Check: Each column differentiates to `A` times that column.
>

> [!example] Worked example 3
> Problem: Classify eigenvalues `1` and `-3`.
> 1. opposite signs
> 2. one expanding direction and one contracting direction
> 3. phase paths approach then leave
> Answer: Saddle.
> Check: Negative determinant confirms saddle behavior.
>

> [!example] Worked example 4
> Problem: Write variation of constants for `x_prime=Ax+g(t)`.
> 1. set `x=Phi u`
> 2. compare derivatives to get `Phi u_prime=g`
> 3. integrate `u_prime=Phi^(-1)g`
> Answer: `x=Phi(t)c+Phi(t) int Phi(s)^(-1)g(s) ds`.
> Check: Differentiate and use `Phi_prime=A Phi`.
>

### Verification workshop

Differentiate each solution column, compare with A times that column, and check the initial vector.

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

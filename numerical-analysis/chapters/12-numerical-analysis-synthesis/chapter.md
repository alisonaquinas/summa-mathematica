---
title: Numerical Analysis Synthesis
status: tested
sources:
  - numerical-analysis-repo-derived ch.12
kg_deps:
  def:numerical-analysis-verification-first-practice:
    - def:numerical-analysis-numerical-analysis-synthesis
  def:numerical-analysis-implementation-boundary:
    - def:numerical-analysis-numerical-analysis-synthesis
  def:numerical-analysis-pde-capstone-workflow:
    - def:numerical-analysis-numerical-analysis-synthesis
  def:numerical-analysis-refinement-protocol:
    - def:numerical-analysis-verification-first-practice
    - def:numerical-analysis-pde-capstone-workflow
  thm:numerical-analysis-numerical-analysis-synthesis-test:
    - def:numerical-analysis-numerical-analysis-synthesis
    - def:numerical-analysis-verification-first-practice
    - def:numerical-analysis-implementation-boundary
    - def:numerical-analysis-refinement-protocol
exports:
  - def:numerical-analysis-numerical-analysis-synthesis
  - def:numerical-analysis-verification-first-practice
  - def:numerical-analysis-implementation-boundary
  - def:numerical-analysis-pde-capstone-workflow
  - def:numerical-analysis-refinement-protocol
  - thm:numerical-analysis-numerical-analysis-synthesis-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should one select a numerical algorithm and verification plan for a new problem?

## Objections

One objection says that the method is only a computational recipe, so definitions and hypotheses can wait until after the answer is computed.

Another objection says that a small printed residual or a plausible graph is enough evidence of correctness.

A third objection says that error analysis is optional once a standard algorithm has been selected.

## On The Contrary

Good numerical practice chooses methods by problem structure, data quality, cost, error tolerance, and verifiable failure modes.

## Main Answer

> [!def] Algorithm-selection workflow {#def:numerical-analysis-numerical-analysis-synthesis}
> An algorithm-selection workflow maps a mathematical target to candidate methods, assumptions, cost, diagnostics, and fallback responses.

> [!def] Verification-first practice {#def:numerical-analysis-verification-first-practice}
> Verification-first practice designs residual, refinement, conditioning, and sanity checks before treating computed output as evidence.

> [!def] Implementation boundary {#def:numerical-analysis-implementation-boundary}
> The implementation boundary separates mathematical method choice from library calls, data types, tolerances, and reproducibility settings.

> [!def] PDE capstone workflow {#def:numerical-analysis-pde-capstone-workflow}
> A PDE capstone workflow turns a differential model into a grid, stencil, matrix or update rule, solver, refinement plan, and stability or conservation check.

> [!def] Refinement protocol {#def:numerical-analysis-refinement-protocol}
> A refinement protocol reruns a computation on related meshes, steps, tolerances, or solver thresholds so the reported answer is tied to observed numerical evidence.

Classify the target first: root, interpolant, derivative, integral, linear solve, eigenpair, least-squares fit, or time evolution.
Choose candidates by assumptions: brackets, derivatives, smoothness, matrix structure, spectral gap, rank, stiffness, and data quality.
Plan diagnostics before computation: intervals, residuals, backward error, refinement ratios, eigen-residuals, residual orthogonality, and sensitivity tests.
A SciPy-style workflow can implement the method, but it cannot decide whether the mathematical assumptions or interpretation are correct.

### Working Method

1. State the exact mathematical target and the available numerical data.
2. Choose a method whose hypotheses match the target.
3. State the relevant scale: norm, tolerance, step size, mesh, or residual.
4. Carry out the computation while tracking conditioning and stability limits.
5. Verify the result with a residual, perturbation, refinement, or invariant check.

> [!example] Choosing a root method {#ex:numerical-analysis-root-selection}
> **Problem.** Choosing a root method.
> **Setup.** A continuous expensive function has a known sign-changing bracket and no derivative access.
> **Steps.**
> 1. Use bisection or a safeguarded secant method.
> 2. Track interval width and residual.
> 3. Stop only when both match the tolerance.
> **Answer.** A safeguarded bracketing method fits the available information.
> **Check.** The verification follows from the sign-change structure.

> [!example] Choosing a fit method {#ex:numerical-analysis-least-squares-selection}
> **Problem.** Choosing a fit method.
> **Setup.** A tall matrix has badly scaled, nearly dependent columns.
> **Steps.**
> 1. Avoid normal equations as the default.
> 2. Use QR for routine stability or SVD for rank diagnostics.
> 3. Inspect residual norm, residual orthogonality, singular values, and coefficient sensitivity.
> **Answer.** QR or SVD fits the risk better than normal equations.
> **Check.** Residual alone would miss coefficient instability.

> [!thm] Numerical Analysis Synthesis Test {#thm:numerical-analysis-numerical-analysis-synthesis-test}
> A solution using numerical analysis synthesis is complete when it states the target, names the method, checks the hypotheses, reports the error scale, and verifies the computed result against the original numerical question.
> [!proof]
> The target fixes what the computation is supposed to approximate. The method and hypotheses say when the approximation is legitimate. The error scale prevents unqualified digit claims. The final check connects the computed object back to the original problem rather than to a copied pattern.

## Teaching Expansion

A book-level workflow starts by classifying the target: scalar root, interpolant, derivative, integral, linear solve, eigenpair, least-squares fit, ODE trajectory, or discretized PDE. Then choose a method whose assumptions match the data: smooth exact function values, noisy measurements, sparse matrix, stiff dynamics, conservation law, or parallel workload.

PDE discretization is the continuation lane. A finite-difference heat equation step replaces derivatives by grid differences and creates a matrix or recurrence. Explicit time stepping has a CFL-like stability restriction tying `dt` to `dx`; implicit stepping relaxes that restriction but requires linear solves. Finite-volume methods track fluxes across cell boundaries and are preferred when conservation is central.

A concrete capstone starts with the heat equation `u_t = alpha u_xx` on `0 <= x <= 1` with fixed boundary values. Put interior unknowns at `x_i=i dx`, choose time levels `t_n=n dt`, and approximate

```text
u_xx(x_i,t_n) approx (u_{i-1}^n - 2u_i^n + u_{i+1}^n)/dx^2.
```

Explicit Euler gives

```text
u_i^{n+1} = u_i^n + r(u_{i-1}^n - 2u_i^n + u_{i+1}^n),    r = alpha dt/dx^2.
```

The method is cheap and local, but the stability check is part of the algorithm: for this model problem, use `r <= 1/2` as the first safety rule. If `dx=0.1` and `alpha=1`, then `dt <= 0.005`. A request for `dt=0.02` is not merely a coding choice; it violates the numerical stability plan.

> [!example] Heat-equation CFL decision {#ex:numerical-analysis-heat-cfl-decision}
> **Problem.** Decide whether explicit heat stepping is appropriate for `dx=0.1`, `alpha=1`, `dt=0.02`.
> **Setup.** The heat stability ratio is `r=alpha dt/dx^2`.
> **Steps.**
> 1. Compute `dx^2=0.01`.
> 2. Compute `r=1*0.02/0.01=2`.
> 3. Compare with the explicit safety rule `r <= 1/2`.
> 4. Reject explicit Euler at this step size or reduce `dt`.
> **Answer.** The proposed explicit step is unstable for the standard heat-equation rule.
> **Check.** A stable run should also be compared on a refined grid.

Backward Euler changes the algebra. The update can be written

```text
(I - r T) u^{n+1} = u^n,
```

where `T` is the tridiagonal second-difference matrix with `-2` on the diagonal and `1` on neighboring diagonals. The mathematical method has now created a sparse linear system at every time step. The solver decision belongs to the same capstone: for one-dimensional tridiagonal systems use a banded direct solve; for larger multidimensional sparse systems consider preconditioned Krylov methods or multigrid. The verification plan includes residuals for implicit solves and time/space refinement for the PDE answer.

HPC constraints are numerical constraints. A dense direct method may be mathematically valid but impossible at scale. Sparse ordering, preconditioned Krylov methods, multigrid, domain decomposition, cache behavior, and communication cost can decide the algorithm. Verification must include grid refinement, residual history, conserved quantities, and sensitivity to solver tolerance.

The sparse matrix structure is visible before code is written:

```text
[ 1+2r  -r      0      0  ]
[ -r    1+2r   -r      0  ]
[  0     -r    1+2r   -r  ]
[  0      0     -r    1+2r]
```

This picture teaches the implementation boundary. Calling a dense solver on this matrix throws away structure; calling an iterative solver without a residual tolerance throws away verification. The numerical-analysis answer must name both the mathematical discretization and the computational evidence.

Capstone case study: solve a 1D heat equation. Choose a grid, derive the tridiagonal matrix, pick explicit Euler only if the stability ratio is acceptable, otherwise use backward Euler or Crank-Nicolson. Each implicit step needs a tridiagonal or sparse linear solve. Check maximum-principle behavior, grid refinement, and final-time residuals. This connects ODE stepping, linear systems, stability, and error estimation.

> [!example] Implicit heat solve structure {#ex:numerical-analysis-implicit-heat-structure}
> **Problem.** State the linear algebra created by a backward-Euler heat step.
> **Setup.** Interior finite differences produce a tridiagonal second-difference matrix.
> **Steps.**
> 1. Move the new-time unknowns to the left side.
> 2. Form `(I-rT)u^{n+1}=u^n`.
> 3. Recognize the tridiagonal sparse matrix.
> 4. Choose a banded direct solve or sparse iterative solve with residual checks.
> **Answer.** The PDE step becomes a structured sparse linear solve.
> **Check.** Solver tolerance must be small enough not to dominate discretization error.

Second case study: fit a model to noisy data and integrate the fitted curve. Do not interpolate the noise. Use scaled QR or SVD least squares, inspect residuals and singular values, then use quadrature on the fitted smooth model. The reported uncertainty combines data noise, coefficient sensitivity, and quadrature error.

> [!example] Refinement protocol for a capstone {#ex:numerical-analysis-capstone-refinement-protocol}
> **Problem.** Design checks for a heat-equation computation at final time.
> **Setup.** One run gives a final profile on a grid with spacing `dx` and step `dt`.
> **Steps.**
> 1. Repeat with `dx/2` and a compatible stable or implicit `dt`.
> 2. Compare final profiles in a fixed norm.
> 3. Track residuals of implicit solves at each time step.
> 4. Check boundary values, maximum-principle behavior, and sensitivity to solver tolerance.
> **Answer.** The reported profile is credible only when refinement and invariants agree.
> **Check.** The protocol separates discretization error from linear-solver error.

Synthesis pseudocode:

```text
classify mathematical target and data quality
state conditioning risks and stability needs
choose algorithm plus fallback
set tolerances in physical or normwise units
run independent checks: residual, refinement, conservation, perturbation
report what is verified and what remains model or data uncertainty
```

## Common Failure Mode

The common failure is to report a number or formula without the assumptions and verification evidence that make it numerically meaningful. The repair is to write the target, method, error scale, and check before interpreting the result.

## Practice Directions

- Work one routine computation with all hypotheses named.
- Work one near-miss where a method assumption fails.
- Include one residual, refinement, perturbation, conditioning, or stability check.
- Explain what the computed answer does and does not prove.

## Replies

To the first objection: a recipe becomes numerical analysis only when the object and hypotheses are visible.

To the second objection: residuals and plots are useful evidence only after scale and conditioning have been stated.

To the third objection: standard algorithms still require an error model and a verification check for the problem at hand.

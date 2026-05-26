---
title: Partial Differential Equations Synthesis
status: tested
sources:
  - partial-differential-equations-repo-derived §12
kg_deps:
  def:partial-differential-equations-partial-differential-equations-synthesis: []
  thm:partial-differential-equations-partial-differential-equations-synthesis-test:
    - def:partial-differential-equations-partial-differential-equations-synthesis
  ex:synthesis-method-table:
    - thm:partial-differential-equations-partial-differential-equations-synthesis-test
  ex:synthesis-integrated-cases:
    - def:partial-differential-equations-partial-differential-equations-synthesis
exports:
  - def:partial-differential-equations-partial-differential-equations-synthesis
  - thm:partial-differential-equations-partial-differential-equations-synthesis-test
  - ex:synthesis-method-table
  - ex:synthesis-integrated-cases
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner choose among characteristics, separation, Fourier methods, weak forms, Green functions, and nonlinear tools?

## Objections

One objection says the equation name alone determines the method. Another says explicit formulas should always be preferred over weak methods. A third says synthesis is only a summary, not a problem-solving skill.

## On The Contrary

PDE method choice depends on type, domain, boundary data, regularity, and whether the problem is linear. The same equation may call for different tools under different data.

## Main Answer

> [!def] PDE synthesis {#def:partial-differential-equations-partial-differential-equations-synthesis}
> PDE synthesis is the disciplined process of matching equation type, data, domain, and regularity to a method and then verifying the output against the original PDE and all conditions.

> [!thm] PDE synthesis test {#thm:partial-differential-equations-partial-differential-equations-synthesis-test}
> A method choice is justified when it identifies the PDE type, the data, the function space or regularity level, and the verification principle before computation begins.
> [!proof]
> Characteristics require a first-order propagation structure. Separation and Fourier methods require an operator with usable eigenfunctions or transform multipliers. Green and weak methods require linear operator identities and boundary spaces. Nonlinear conservation laws require admissibility beyond formal differentiation. Each method has hypotheses; synthesis checks them first.

> [!example] Method-selection table {#ex:synthesis-method-table}
> **Problem.** Build a decision table for the book's main PDE methods.
>
> **Answer.**
>
> | Problem signal | First method to try | Verification |
> | --- | --- | --- |
> | $Pp+Qq=R$ | Lagrange characteristics | two first integrals and substitution |
> | Heat on interval | separation/Fourier series | PDE, initial data, boundary data, decay |
> | Heat on line | Fourier transform/heat kernel | transform ODE and kernel limit |
> | Wave on line | d'Alembert characteristics | two initial conditions |
> | Laplace Dirichlet | separation or Green function | boundary data and maximum principle |
> | Rough data/source | weak or distributional form | tested identity |
> | Elliptic existence | Sobolev/Lax-Milgram | boundedness, coercivity, functional bound |
> | Burgers/conservation law | nonlinear characteristics then weak entropy | Rankine-Hugoniot and entropy |
> | Linear constant-coefficient PDE | operator factorization or Fourier symbol | complementary function plus particular integral or multiplier check |
> | Second-order variable-coefficient PDE | canonical-form reduction | discriminant/type and transformed equation |
> | Hyperbolic canonical problem | Riemann or characteristic method | data on characteristic/noncharacteristic curves |
> | Laplace-transform-friendly BVP | Laplace transform in time or space | transformed ODE, inverse transform, boundary recovery |
> | Cylindrical or spherical BVP | separation with Bessel or Legendre bridge | Sturm-Liouville orthogonality and endpoint behavior |
> | Eigenvalue/spectrum question | variational/eigenfunction route | Rayleigh quotient, orthogonality, spectral boundary conditions |
>
> **Check.** The table uses mathematical problem features, not chapter titles.

> [!example] Integrated cases {#ex:synthesis-integrated-cases}
> **Problem.** Route three problems to methods.
>
> **Case 1.** $u_t=u_{xx}$ on $(0,\pi)$, zero endpoints, $u(x,0)=x$. Use a sine series: compute the coefficients of $x$ and attach $e^{-n^2t}$.
>
> **Case 2.** $-\Delta u=f$ on a bounded domain with zero boundary data and no explicit geometry. Use the weak form in $H_0^1$ and Lax-Milgram; do not invent a separated basis.
>
> **Case 3.** $u_t+u u_x=0$ with decreasing initial data. Use characteristics until crossing; after crossing use conservation form, Rankine-Hugoniot, and entropy.
>
> **Check.** Each route names the type, domain/data, and verification principle.

## Working Method

1. Classify: first-order, parabolic, hyperbolic, elliptic, distributional, or nonlinear.
2. Record domain and boundary/initial data.
3. Decide whether a classical formula, transform, canonical-form reduction, or special-function separation route is available.
4. If regularity or geometry blocks formulas, use weak, Green, variational, or spectral tools.
5. Verify using substitution, boundary checks, energy, maximum principle, weak identity, transform inversion, orthogonality, or entropy condition.

## Common Failure Mode

The common failure is choosing a method from a familiar keyword while ignoring data. For example, "heat equation" does not decide between sine series, cosine series, a heat kernel, or a weak semigroup formulation.

## Replies

To the first objection: names help classify, but data chooses the tool. To the second: weak methods are often the correct existence method when formulas are unavailable. To the third: synthesis is the skill that prevents solving the wrong problem.

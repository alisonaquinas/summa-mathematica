---
title: Partial Differential Equations Synthesis
status: tested
sources:
  - partial-differential-equations-repo-derived §12
kg_deps:
  def:partial-differential-equations-partial-differential-equations-synthesis: []
  def:synthesis-method-selection:
    - def:partial-differential-equations-partial-differential-equations-synthesis
  def:constant-coefficient-handoff:
    - def:synthesis-method-selection
  def:canonical-form-handoff:
    - def:synthesis-method-selection
  def:special-function-bvp-routing:
    - def:synthesis-method-selection
  def:spectrum-routing:
    - def:synthesis-method-selection
  thm:partial-differential-equations-partial-differential-equations-synthesis-test:
    - def:partial-differential-equations-partial-differential-equations-synthesis
  ex:synthesis-method-table:
    - thm:partial-differential-equations-partial-differential-equations-synthesis-test
  ex:synthesis-integrated-cases:
    - def:partial-differential-equations-partial-differential-equations-synthesis
  ex:synthesis-operator-canonical-transform:
    - def:constant-coefficient-handoff
  ex:synthesis-laplace-transform-bvp:
    - def:synthesis-method-selection
  ex:synthesis-special-spectrum:
    - def:special-function-bvp-routing
exports:
  - def:partial-differential-equations-partial-differential-equations-synthesis
  - def:synthesis-method-selection
  - def:constant-coefficient-handoff
  - def:canonical-form-handoff
  - def:special-function-bvp-routing
  - def:spectrum-routing
  - thm:partial-differential-equations-partial-differential-equations-synthesis-test
  - ex:synthesis-method-table
  - ex:synthesis-integrated-cases
  - ex:synthesis-operator-canonical-transform
  - ex:synthesis-laplace-transform-bvp
  - ex:synthesis-special-spectrum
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

> [!def] Method-selection record {#def:synthesis-method-selection}
> A synthesis solution should record five items before computation: PDE type, domain, data, regularity target, and verification test. If one item is missing, the selected method may solve the wrong problem.

> [!def] Constant-coefficient handoff {#def:constant-coefficient-handoff}
> Linear constant-coefficient PDEs can often be routed through operator factorization, symbols, or transforms. The method is chosen by whether the data are polynomial/exponential, whole-space, bounded-domain, or initial-boundary data.

> [!def] Canonical-form handoff {#def:canonical-form-handoff}
> A second-order equation $Au_{xx}+2Bu_{xy}+Cu_{yy}+\cdots=0$ is routed by the discriminant $B^2-AC$: elliptic, parabolic, or hyperbolic. Canonical variables reduce the principal part before lower-order terms are handled.

> [!def] Special-function BVP routing {#def:special-function-bvp-routing}
> Coordinate boundary-value problems route to special functions when separation in a non-Cartesian geometry yields Sturm-Liouville ODEs: Bessel for radial cylindrical problems and Legendre for spherical angular problems.

> [!def] Spectrum routing {#def:spectrum-routing}
> Eigenvalue and spectrum questions ask for allowed modes of an operator with boundary conditions. The verification is not only substitution; it includes boundary conditions, orthogonality, positivity or Rayleigh quotient checks, and completeness where needed.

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

> [!example] Operator and canonical-form routing {#ex:synthesis-operator-canonical-transform}
> **Problem.** Route two equations before solving:
> $$
> (D_x-D_y)u=e^x,\qquad u_{xx}-u_{yy}=0.
> $$
>
> **Setup.** The first has a constant-coefficient first-order operator. The second has hyperbolic principal part.
>
> **Steps.**
>
> 1. For $(D_x-D_y)u=e^x$, characteristics of $D_x-D_y$ satisfy $x+y=c$. Try a particular solution depending on $x$: $u_p=e^x$ works because $(D_x-D_y)e^x=e^x$.
> 2. The complementary function solves $(D_x-D_y)u=0$, hence $u=F(x+y)$.
> 3. Thus $u=F(x+y)+e^x$.
> 4. For $u_{xx}-u_{yy}=0$, set $\xi=x+y$, $\eta=x-y$. Then $u_{xx}-u_{yy}=4u_{\xi\eta}$.
> 5. The canonical form is $u_{\xi\eta}=0$, so $u=A(\xi)+B(\eta)$.
>
> **Answer.** Constant-coefficient route gives $u=F(x+y)+e^x$; canonical hyperbolic route gives $u=A(x+y)+B(x-y)$.
>
> **Check.** Substitution verifies both equations and shows why the same word "linear" was not enough to choose one method.

> [!example] Laplace-transform BVP routing {#ex:synthesis-laplace-transform-bvp}
> **Problem.** Route $u_t=u_{xx}$ on $x>0$ with $u(x,0)=0$, $u(0,t)=g(t)$, and $u(x,t)\to0$ as $x\to\infty$.
>
> **Setup.** The boundary data are in time at one endpoint, so use a Laplace transform in $t$.
>
> **Steps.**
>
> 1. Let $U(x,s)=\mathcal L_tu(x,t)$ and $G(s)=\mathcal L_tg(t)$.
> 2. Transform the PDE: $sU=U_{xx}$ because the initial data are zero.
> 3. Solve the decaying ODE: $U(x,s)=G(s)e^{-\sqrt{s}x}$.
> 4. Invert by a known transform pair or convolution after $g$ is specified.
>
> **Answer.** The route is transformed ODE first, inverse transform second.
>
> **Check.** Boundary recovery is immediate: $U(0,s)=G(s)$, and decay as $x\to\infty$ selects the negative exponential.

> [!example] Special-function and spectrum routing {#ex:synthesis-special-spectrum}
> **Problem.** Route the membrane eigenvalue problem in a disk,
> $$
> -\Delta u=\lambda u,\qquad u|_{r=1}=0.
> $$
>
> **Setup.** Disk geometry suggests polar separation $u=R(r)\Theta(\theta)$.
>
> **Steps.**
>
> 1. Angular periodicity gives $\Theta=\cos(n\theta)$ or $\sin(n\theta)$.
> 2. The radial equation becomes Bessel's equation.
> 3. Regularity at $r=0$ keeps $J_n(\sqrt{\lambda}r)$ and rejects singular $Y_n$.
> 4. The boundary condition gives $J_n(\sqrt{\lambda})=0$.
>
> **Answer.** Eigenvalues are squares of Bessel zeros; eigenfunctions are angular sine/cosine modes times $J_n$ radial modes.
>
> **Check.** This is a spectrum route: allowed $\lambda$ values come from regularity and boundary conditions, not from arbitrary separation constants.

Synthesis grid:

| Change in problem data | Method change |
| --- | --- |
| interval heat zero endpoints to half-line boundary forcing | sine series to Laplace transform or kernel method |
| rectangle Laplace to disk Laplace | Cartesian separation to polar Fourier modes |
| smooth Burgers to crossed characteristics | classical characteristics to entropy weak solution |
| explicit geometry lost | separation to weak/Green method |
| coordinate ODE has singular endpoint | elementary modes to Sturm-Liouville/special functions |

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

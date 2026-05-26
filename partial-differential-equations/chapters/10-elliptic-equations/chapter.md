---
title: Elliptic Equations
status: tested
sources:
  - partial-differential-equations-repo-derived §10
kg_deps:
  def:partial-differential-equations-elliptic-equations: []
  def:elliptic-divergence-vs-nondivergence:
    - def:partial-differential-equations-elliptic-equations
  def:elliptic-regularity-boundary:
    - def:partial-differential-equations-elliptic-equations
  thm:partial-differential-equations-elliptic-equations-test:
    - def:partial-differential-equations-elliptic-equations
    - def:elliptic-divergence-vs-nondivergence
  thm:elliptic-maximum-principle-hypotheses:
    - def:partial-differential-equations-elliptic-equations
  ex:elliptic-weak-poisson:
    - thm:partial-differential-equations-elliptic-equations-test
  ex:elliptic-maximum-uniqueness:
    - def:partial-differential-equations-elliptic-equations
  ex:elliptic-variable-coefficient-check:
    - thm:partial-differential-equations-elliptic-equations-test
  ex:elliptic-regularity-limit:
    - def:elliptic-regularity-boundary
exports:
  - def:partial-differential-equations-elliptic-equations
  - def:elliptic-divergence-vs-nondivergence
  - def:elliptic-regularity-boundary
  - thm:partial-differential-equations-elliptic-equations-test
  - thm:elliptic-maximum-principle-hypotheses
  - ex:elliptic-weak-poisson
  - ex:elliptic-maximum-uniqueness
  - ex:elliptic-variable-coefficient-check
  - ex:elliptic-regularity-limit
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do elliptic equations combine maximum principles, weak forms, and variational existence?

## Objections

One objection says elliptic equations are only Laplace equations with lower-order terms. Another says coercivity is automatic for every second-order operator. A third says maximum principles and weak methods are separate subjects.

## On The Contrary

Elliptic theory is controlled by positivity in the principal part. That positivity appears as both maximum-principle behavior and coercive energy estimates.

## Main Answer

> [!def] Elliptic equation {#def:partial-differential-equations-elliptic-equations}
> A second-order operator in divergence form
> $$
> Lu=-\nabla\cdot(A(x)\nabla u)+c(x)u
> $$
> is uniformly elliptic when there is $\alpha>0$ such that $\xi^TA(x)\xi\ge\alpha|\xi|^2$ for every vector $\xi$ and almost every $x$.

> [!def] Divergence and non-divergence forms {#def:elliptic-divergence-vs-nondivergence}
> Divergence form places derivatives on $A\nabla u$ and is designed for weak formulations after integration by parts. Non-divergence form writes $a^{ij}(x)u_{ij}+b^i(x)u_i+c(x)u=f$ and is usually treated through maximum principles, viscosity ideas, or stronger differentiability assumptions. The same word "elliptic" therefore supports different proof tools depending on the form.

> [!def] Regularity boundary {#def:elliptic-regularity-boundary}
> Existence in $H_0^1(\Omega)$ is not the same as smoothness. Extra regularity depends on coefficient smoothness, domain boundary regularity, compatibility of boundary data, and the regularity of $f$. Corners, discontinuous coefficients, or rough boundary data can keep a weak solution from being classical.

> [!thm] Elliptic equation test {#thm:partial-differential-equations-elliptic-equations-test}
> If $A$ is bounded and uniformly elliptic, $c\ge0$, and $V=H_0^1(\Omega)$, then
> $$
> a(u,v)=\int_\Omega A\nabla u\cdot\nabla v+cuv\,dx
> $$
> is bounded and coercive on $V$. Hence $a(u,v)=F(v)$ has a unique weak solution for each bounded linear functional $F$.
> [!proof]
> Bounded coefficients give boundedness by Cauchy-Schwarz. Ellipticity gives $a(u,u)\ge\alpha\|\nabla u\|_2^2$, and Poincare controls the full $H^1$ norm on $H_0^1$. Lax-Milgram gives existence and uniqueness.

> [!thm] Weak maximum principle hypotheses {#thm:elliptic-maximum-principle-hypotheses}
> For a classical second-order elliptic operator with uniformly positive principal part, suitable sign on the zero-order term, and enough coefficient/domain regularity, a subsolution cannot attain a positive interior maximum unless it is forced by the boundary or by degeneracy.
> [!proof]
> At an interior maximum of a smooth function, the gradient vanishes and the Hessian is negative semidefinite. Uniform ellipticity makes the principal second-derivative contribution have the sign needed for comparison. The zero-order sign prevents an interior positive maximum from being hidden in a reaction term. Weak versions replace this pointwise argument with testing against positive parts.

> [!example] Weak Poisson on a domain {#ex:elliptic-weak-poisson}
> **Problem.** Formulate and solve the existence question for $-\Delta u=f$ in $\Omega$, $u=0$ on $\partial\Omega$, with $f\in L^2(\Omega)$.
>
> **Setup.** Use $V=H_0^1(\Omega)$.
>
> **Steps.**
>
> 1. Weak form: $\int_\Omega\nabla u\cdot\nabla v\,dx=\int_\Omega fv\,dx$.
> 2. The left side is bounded and coercive by Cauchy-Schwarz and Poincare.
> 3. The right side is bounded because $f\in L^2$ and $V\hookrightarrow L^2$.
>
> **Answer.** There is a unique weak solution $u\in H_0^1(\Omega)$.
>
> **Check.** The argument proves existence without an explicit formula.

> [!example] Maximum-principle uniqueness {#ex:elliptic-maximum-uniqueness}
> **Problem.** Prove uniqueness for $-\Delta u=f$ with fixed Dirichlet data using the maximum principle.
>
> **Setup.** Subtract two solutions.
>
> **Steps.**
>
> 1. $w=u-v$ satisfies $-\Delta w=0$ and $w=0$ on $\partial\Omega$.
> 2. Since $w$ is harmonic, its maximum and minimum occur on the boundary.
> 3. Both boundary extrema are zero.
>
> **Answer.** $w=0$, so the solution is unique.
>
> **Check.** The same conclusion also follows from the energy identity $\int|\nabla w|^2=0$.

> [!example] Variable-coefficient coercivity {#ex:elliptic-variable-coefficient-check}
> **Problem.** Let $A(x)$ be symmetric with eigenvalues between $2$ and $5$. Prove that $a(u,u)=\int_\Omega A\nabla u\cdot\nabla u\,dx$ is coercive on $H_0^1(\Omega)$.
>
> **Setup.** Coercivity must control the $H^1$ norm, not merely produce a nonnegative integral.
>
> **Steps.**
>
> 1. The eigenvalue lower bound gives $A\nabla u\cdot\nabla u\ge2|\nabla u|^2$.
> 2. Therefore $a(u,u)\ge2\|\nabla u\|_2^2$.
> 3. Poincare on $H_0^1(\Omega)$ gives $\|u\|_{H^1}\le C\|\nabla u\|_2$.
>
> **Answer.** $a(u,u)\ge c\|u\|_{H^1}^2$ for some $c>0$ depending on the domain.
>
> **Check.** Without the zero trace, constants would again break coercivity.

> [!example] Regularity limitation {#ex:elliptic-regularity-limit}
> **Problem.** Explain why Lax-Milgram for $-\Delta u=f$ with $f\in L^2(\Omega)$ does not automatically prove $u\in C^2(\Omega)$.
>
> **Setup.** Lax-Milgram gives an energy solution in $H_0^1$.
>
> **Steps.**
>
> 1. The theorem uses only boundedness and coercivity of the weak form.
> 2. It does not estimate all second derivatives pointwise.
> 3. Higher regularity requires additional elliptic regularity hypotheses on $\Omega$, $f$, coefficients, and boundary data.
>
> **Answer.** The weak solution exists uniquely, but classical smoothness is a separate theorem with extra assumptions.
>
> **Check.** This distinction prevents using a maximum principle or pointwise boundary argument before its hypotheses are justified.

## Working Method

1. Identify the principal coefficient matrix $A(x)$.
2. Decide whether the problem is in divergence or non-divergence form.
3. Check uniform ellipticity, coefficient boundedness, and signs of lower-order terms.
4. State boundary conditions and the weak or classical function space.
5. Build the bilinear form and prove boundedness/coercivity when using weak methods.
6. Use Lax-Milgram for existence, then separately state any maximum-principle or regularity hypotheses needed for pointwise conclusions.

## Common Failure Mode

The common failure is calling an operator elliptic without a quantitative lower bound. Uniform ellipticity is the estimate that makes the theory work.

## Replies

To the first objection: Laplace is the model case, but variable coefficients need explicit hypotheses. To the second: coercivity can fail with the wrong sign, wrong boundary space, or degenerate coefficients. To the third: maximum principles and weak energy methods express the same positivity from different angles.

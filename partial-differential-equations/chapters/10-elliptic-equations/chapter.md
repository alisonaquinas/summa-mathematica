---
title: Elliptic Equations
status: tested
sources:
  - partial-differential-equations-repo-derived §10
kg_deps:
  def:partial-differential-equations-elliptic-equations: []
  thm:partial-differential-equations-elliptic-equations-test:
    - def:partial-differential-equations-elliptic-equations
  ex:elliptic-weak-poisson:
    - thm:partial-differential-equations-elliptic-equations-test
  ex:elliptic-maximum-uniqueness:
    - def:partial-differential-equations-elliptic-equations
exports:
  - def:partial-differential-equations-elliptic-equations
  - thm:partial-differential-equations-elliptic-equations-test
  - ex:elliptic-weak-poisson
  - ex:elliptic-maximum-uniqueness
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

> [!thm] Elliptic equation test {#thm:partial-differential-equations-elliptic-equations-test}
> If $A$ is bounded and uniformly elliptic, $c\ge0$, and $V=H_0^1(\Omega)$, then
> $$
> a(u,v)=\int_\Omega A\nabla u\cdot\nabla v+cuv\,dx
> $$
> is bounded and coercive on $V$. Hence $a(u,v)=F(v)$ has a unique weak solution for each bounded linear functional $F$.
> [!proof]
> Bounded coefficients give boundedness by Cauchy-Schwarz. Ellipticity gives $a(u,u)\ge\alpha\|\nabla u\|_2^2$, and Poincare controls the full $H^1$ norm on $H_0^1$. Lax-Milgram gives existence and uniqueness.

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

## Working Method

1. Identify the principal coefficient matrix $A(x)$.
2. Check uniform ellipticity and coefficient boundedness.
3. State boundary conditions and the weak space.
4. Build the bilinear form and prove boundedness/coercivity.
5. Use Lax-Milgram for existence and a maximum or energy principle for uniqueness.

## Common Failure Mode

The common failure is calling an operator elliptic without a quantitative lower bound. Uniform ellipticity is the estimate that makes the theory work.

## Replies

To the first objection: Laplace is the model case, but variable coefficients need explicit hypotheses. To the second: coercivity can fail with the wrong sign, wrong boundary space, or degenerate coefficients. To the third: maximum principles and weak energy methods express the same positivity from different angles.

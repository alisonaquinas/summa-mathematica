---
title: Green Functions
status: tested
sources:
  - partial-differential-equations-repo-derived §7
kg_deps:
  def:partial-differential-equations-green-functions: []
  thm:partial-differential-equations-green-functions-test:
    - def:partial-differential-equations-green-functions
  ex:green-interval-dirichlet:
    - thm:partial-differential-equations-green-functions-test
  ex:green-free-space-poisson:
    - def:partial-differential-equations-green-functions
exports:
  - def:partial-differential-equations-green-functions
  - thm:partial-differential-equations-green-functions-test
  - ex:green-interval-dirichlet
  - ex:green-free-space-poisson
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does a Green function turn a source term into a solution while respecting the operator and boundary conditions?

## Objections

One objection says a Green function is just any fundamental solution. Another says the delta identity is enough, regardless of boundary data. A third says symmetry can be assumed without checking the operator.

## On The Contrary

A Green function belongs to a specific operator, domain, and boundary condition. Changing any one of those changes the function.

## Main Answer

> [!def] Green function {#def:partial-differential-equations-green-functions}
> For a linear boundary-value problem $L u=f$ on $\Omega$, a Green function $G(x,y)$ satisfies
> $$
> L_xG(x,y)=\delta_y
> $$
> in the distributional sense and satisfies the boundary condition in the $x$ variable. Then the solution is often represented by
> $$
> u(x)=\int_\Omega G(x,y)f(y)\,dy.
> $$

> [!thm] Green function test {#thm:partial-differential-equations-green-functions-test}
> For $-u''=f$ on $(0,1)$ with $u(0)=u(1)=0$, the Green function is
> $$
> G(x,y)=
> \begin{cases}
> x(1-y),&0\le x\le y\le1,\\
> y(1-x),&0\le y\le x\le1.
> \end{cases}
> $$
> [!proof]
> For $x\ne y$, $G''=0$, so $G$ is linear on each side of $y$. The boundary values give $G(0,y)=G(1,y)=0$. Continuity holds at $x=y$. The jump condition for $-G''=\delta_y$ is $G_x(y^+,y)-G_x(y^-,y)=-1$, which the displayed formula satisfies.

> [!example] Interval Dirichlet solution {#ex:green-interval-dirichlet}
> **Problem.** Solve $-u''=1$ on $(0,1)$ with $u(0)=u(1)=0$ using the Green function.
>
> **Setup.** Use $u(x)=\int_0^1G(x,y)\,dy$.
>
> **Steps.**
>
> 1. Split at $y=x$: $u(x)=\int_0^x y(1-x)\,dy+\int_x^1 x(1-y)\,dy$.
> 2. Compute: $(1-x)x^2/2+x(1-x)^2/2$.
> 3. Simplify.
>
> **Answer.** $u(x)=x(1-x)/2$.
>
> **Check.** $-u''=1$ and $u(0)=u(1)=0$.

> [!example] Free-space fundamental solution {#ex:green-free-space-poisson}
> **Problem.** State the free-space Poisson fundamental solution in $\mathbb R^3$.
>
> **Setup.** For $-\Delta u=f$, the free-space kernel is not a bounded-domain Green function.
>
> **Steps.**
>
> 1. Away from $0$, $\Gamma(x)=1/(4\pi |x|)$ is harmonic.
> 2. Distributionally, $-\Delta\Gamma=\delta_0$.
> 3. Thus $u(x)=\int_{\mathbb R^3}\Gamma(x-y)f(y)\,dy$ solves $-\Delta u=f$ when the integral is meaningful.
>
> **Answer.** $\Gamma(x)=1/(4\pi |x|)$.
>
> **Check.** There is no boundary condition; bounded domains require a boundary correction.

## Working Method

1. State $L$, the domain, and the boundary condition.
2. Solve the homogeneous equation away from the source point.
3. Impose continuity and the jump or singularity condition at $x=y$.
4. Impose boundary conditions in the $x$ variable.
5. Verify $L_xG=\delta_y$ and then integrate against $f$.

## Common Failure Mode

The common failure is using a free-space fundamental solution as if it already satisfied bounded-domain boundary data. The missing boundary correction changes the answer.

## Replies

To the first objection: a fundamental solution is a Green function only for the whole-space problem. To the second: boundary conditions are part of the definition. To the third: symmetry usually comes from self-adjointness and matching boundary conditions.

---
title: Green Functions
status: tested
sources:
  - partial-differential-equations-repo-derived §7
kg_deps:
  def:partial-differential-equations-green-functions: []
  def:green-jump-condition:
    - def:partial-differential-equations-green-functions
  def:green-boundary-correction:
    - def:partial-differential-equations-green-functions
  def:green-free-space-fundamental-solution:
    - def:partial-differential-equations-green-functions
  thm:partial-differential-equations-green-functions-test:
    - def:partial-differential-equations-green-functions
  thm:green-self-adjoint-symmetry:
    - def:partial-differential-equations-green-functions
  ex:green-interval-dirichlet:
    - thm:partial-differential-equations-green-functions-test
  ex:green-half-line-image:
    - def:green-boundary-correction
  ex:green-free-space-poisson:
    - def:green-free-space-fundamental-solution
  ex:green-jump-computation:
    - def:green-jump-condition
exports:
  - def:partial-differential-equations-green-functions
  - def:green-jump-condition
  - def:green-boundary-correction
  - def:green-free-space-fundamental-solution
  - thm:partial-differential-equations-green-functions-test
  - thm:green-self-adjoint-symmetry
  - ex:green-interval-dirichlet
  - ex:green-half-line-image
  - ex:green-free-space-poisson
  - ex:green-jump-computation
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

> [!def] Green jump condition {#def:green-jump-condition}
> In one dimension, $L=-d^2/dx^2$ gives a derivative jump at the source. If $G$ is continuous at $x=y$ and $-G_{xx}=\delta_y$, then
> $$
> G_x(y^+,y)-G_x(y^-,y)=-1.
> $$
> The sign changes if the differential operator sign changes.

> [!def] Boundary correction {#def:green-boundary-correction}
> A free-space fundamental solution solves the delta equation but usually misses boundary data. A boundary correction subtracts a homogeneous solution so the corrected kernel satisfies the boundary condition.

> [!def] Free-space fundamental solution {#def:green-free-space-fundamental-solution}
> A fundamental solution for $L$ in all space solves $L\Gamma=\delta_0$ without boundary conditions. It is a Green function only for the whole-space problem or after a domain-specific boundary correction.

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

> [!thm] Self-adjoint symmetry {#thm:green-self-adjoint-symmetry}
> If $L$ is self-adjoint and the boundary conditions make Green's identity lose its boundary term, then the Green function satisfies $G(x,y)=G(y,x)$.
> [!proof]
> Let $G_y(x)=G(x,y)$ and $G_x(z)=G(z,x)$. Green's identity gives
> $$
> \int_\Omega G_y L G_x\,dV-\int_\Omega G_x L G_y\,dV=0.
> $$
> Using $LG_x=\delta_x$ and $LG_y=\delta_y$ yields $G(y,x)-G(x,y)=0$.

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

> [!example] Boundary correction by an image source {#ex:green-half-line-image}
> **Problem.** Build the Dirichlet Green function for $-u''=f$ on $x>0$ with $u(0)=0$.
>
> **Setup.** On the line, a fundamental solution for $-d^2/dx^2$ is $\Gamma(x,y)=-|x-y|/2$ up to harmless affine terms. Reflect the source across the boundary and subtract.
>
> **Steps.**
>
> 1. Use
> $$
> G(x,y)=\frac12\left(|x+y|-|x-y|\right),\qquad x,y>0.
> $$
> 2. At $x=0$, the two absolute values agree, so $G(0,y)=0$.
> 3. Away from $x=y$, the second derivative is zero.
> 4. At $x=y$, the derivative jump is $-1$.
>
> **Answer.** $G(x,y)=\min(x,y)$ for $x,y>0$.
>
> **Check.** This kernel differs from the free-space kernel by an image term chosen only to enforce the boundary condition.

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

> [!example] Jump computation from two linear pieces {#ex:green-jump-computation}
> **Problem.** Construct the Green kernel for $-u''=f$ on $(0,L)$ with $u(0)=u(L)=0$ by solving for the two linear pieces.
>
> **Setup.** For fixed $y$, write $G(x,y)=Ax$ for $x<y$ and $G(x,y)=B(L-x)$ for $x>y$.
>
> **Steps.**
>
> 1. Continuity at $x=y$ gives $Ay=B(L-y)$.
> 2. The jump condition gives $G_x(y^+,y)-G_x(y^-,y)=-B-A=-1$.
> 3. Solving gives $A=(L-y)/L$ and $B=y/L$.
>
> **Answer.**
> $$
> G(x,y)=
> \begin{cases}
> x(L-y)/L,&x\le y,\\
> y(L-x)/L,&y\le x.
> \end{cases}
> $$
>
> **Check.** The boundary values vanish, the kernel is continuous at $x=y$, and the derivative jump is $-1$.

Kernel dependency diagram:

```text
operator L + domain Omega + boundary condition B
        |
        v
homogeneous pieces away from x=y
        |
        v
continuity/singularity/jump at x=y + boundary correction
        |
        v
representation u(x)=integral G(x,y) f(y) dy
```

## Working Method

1. State $L$, the domain, and the boundary condition.
2. Solve the homogeneous equation away from the source point.
3. Impose continuity and the jump or singularity condition at $x=y$.
4. Impose boundary conditions in the $x$ variable.
5. If $L$ is self-adjoint, check symmetry as an error test.
6. Verify $L_xG=\delta_y$ and then integrate against $f$.

## Common Failure Mode

The common failure is using a free-space fundamental solution as if it already satisfied bounded-domain boundary data. The missing boundary correction changes the answer.

## Replies

To the first objection: a fundamental solution is a Green function only for the whole-space problem. To the second: boundary conditions are part of the definition. To the third: symmetry usually comes from self-adjointness and matching boundary conditions.

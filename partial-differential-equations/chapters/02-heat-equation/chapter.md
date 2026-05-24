---
title: Heat Equation
status: tested
sources:
  - partial-differential-equations-repo-derived §2
kg_deps:
  def:partial-differential-equations-heat-equation: []
  thm:partial-differential-equations-heat-equation-test:
    - def:partial-differential-equations-heat-equation
  ex:heat-separated-bar:
    - thm:partial-differential-equations-heat-equation-test
  ex:heat-kernel-line:
    - def:partial-differential-equations-heat-equation
exports:
  - def:partial-differential-equations-heat-equation
  - thm:partial-differential-equations-heat-equation-test
  - ex:heat-separated-bar
  - ex:heat-kernel-line
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does the heat equation turn initial temperature data and boundary conditions into a decaying temperature profile?

## Objections

One objection says separation of variables is only a lucky guess. Another says the heat kernel and Fourier series are unrelated methods. A third says checking boundary conditions is secondary after solving the PDE.

## On The Contrary

The model $u_t=k u_{xx}$ is parabolic: time evolution smooths and damps high spatial frequencies. Separation, kernels, and transforms are different ways to diagonalize the same spatial operator.

## Main Answer

> [!def] Heat equation {#def:partial-differential-equations-heat-equation}
> The one-dimensional heat equation on $0<x<L$ is
> $$
> u_t=k u_{xx},\qquad k>0,
> $$
> together with an initial condition $u(x,0)=f(x)$ and boundary conditions such as $u(0,t)=u(L,t)=0$.

> [!thm] Heat equation solution test {#thm:partial-differential-equations-heat-equation-test}
> For homogeneous Dirichlet data on $(0,L)$, the separated solution is
> $$
> u(x,t)=\sum_{n=1}^{\infty} b_n e^{-k(n\pi/L)^2t}\sin(n\pi x/L),
> \qquad
> b_n=\frac{2}{L}\int_0^L f(x)\sin(n\pi x/L)\,dx.
> $$
> [!proof]
> Put $u=X(x)T(t)$. Then $T'/(kT)=X''/X=-\lambda$. The boundary conditions force $X(0)=X(L)=0$, so $\lambda=(n\pi/L)^2$ and $X_n=\sin(n\pi x/L)$. The time equation gives $T_n=e^{-k\lambda_n t}$. Orthogonality determines the coefficients from the initial condition.

> [!example] Separated bar with one mode {#ex:heat-separated-bar}
> **Problem.** Solve $u_t=4u_{xx}$ on $0<x<\pi$, $u(0,t)=u(\pi,t)=0$, $u(x,0)=3\sin(2x)$.
>
> **Setup.** Here $L=\pi$, $k=4$, and the initial data is already one sine eigenfunction.
>
> **Steps.**
>
> 1. The eigenvalue for $\sin(2x)$ is $\lambda=4$.
> 2. The time factor is $e^{-k\lambda t}=e^{-16t}$.
> 3. Multiply by the initial coefficient $3$.
>
> **Answer.** $u(x,t)=3e^{-16t}\sin(2x)$.
>
> **Check.** $u_t=-48e^{-16t}\sin(2x)$ and $4u_{xx}=4(-12e^{-16t}\sin(2x))=-48e^{-16t}\sin(2x)$. The endpoint values are zero and $u(x,0)=3\sin(2x)$.

> [!example] Heat kernel on the line {#ex:heat-kernel-line}
> **Problem.** State the line solution for $u_t=k u_{xx}$, $u(x,0)=f(x)$.
>
> **Setup.** On the whole real line there is no endpoint spectrum. The spatial Fourier transform gives multiplication by $-\xi^2$.
>
> **Steps.**
>
> 1. Transform in $x$: $\partial_t\widehat u=-k\xi^2\widehat u$.
> 2. Solve the ODE: $\widehat u(\xi,t)=e^{-k\xi^2t}\widehat f(\xi)$.
> 3. Invert as convolution with the Gaussian kernel.
>
> **Answer.** $u(x,t)=(G_t*f)(x)$, where
> $$
> G_t(x)=\frac{1}{\sqrt{4\pi kt}}e^{-x^2/(4kt)}.
> $$
>
> **Check.** $G_t$ has total mass $1$, solves the heat equation for $t>0$, and approaches the delta distribution as $t\downarrow 0$.

## Working Method

1. State the domain, $k$, initial data, and boundary conditions.
2. For a bounded interval, solve the spatial eigenvalue problem first.
3. Expand the initial data in the resulting orthogonal basis.
4. Attach the exponential decay factor $e^{-k\lambda_n t}$ to each mode.
5. Verify the PDE, initial condition, and boundary conditions separately.

## Common Failure Mode

The common failure is using cosine modes for a homogeneous Dirichlet problem or sine modes for a Neumann problem without checking endpoint conditions. Boundary conditions choose the eigenfunctions.

## Replies

To the first objection: separation is justified by the eigenvalue problem for the spatial operator. To the second: the kernel is the continuous-spectrum version of the same diagonalization. To the third: boundary conditions are part of the problem, not a later decoration.

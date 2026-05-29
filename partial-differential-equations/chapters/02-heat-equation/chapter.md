---
title: Heat Equation
status: tested
sources:
  - partial-differential-equations-repo-derived §2
kg_deps:
  def:partial-differential-equations-heat-equation: []
  def:heat-boundary-modes:
    - def:partial-differential-equations-heat-equation
  def:heat-steady-state-subtraction:
    - def:partial-differential-equations-heat-equation
  def:heat-kernel-initial-limit:
    - def:partial-differential-equations-heat-equation
  thm:partial-differential-equations-heat-equation-test:
    - def:partial-differential-equations-heat-equation
  ex:heat-separated-bar:
    - thm:partial-differential-equations-heat-equation-test
  ex:heat-multimode-coefficients:
    - thm:partial-differential-equations-heat-equation-test
  ex:heat-neumann-zero-mode:
    - def:heat-boundary-modes
  ex:heat-steady-subtraction:
    - def:heat-steady-state-subtraction
  ex:heat-kernel-line:
    - def:partial-differential-equations-heat-equation
exports:
  - def:partial-differential-equations-heat-equation
  - def:heat-boundary-modes
  - def:heat-steady-state-subtraction
  - def:heat-kernel-initial-limit
  - thm:partial-differential-equations-heat-equation-test
  - ex:heat-separated-bar
  - ex:heat-multimode-coefficients
  - ex:heat-neumann-zero-mode
  - ex:heat-steady-subtraction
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

> [!def] Heat boundary modes {#def:heat-boundary-modes}
> Boundary conditions choose the spatial eigenfunctions.
>
> | Boundary data on $(0,L)$ | Eigenfunctions | Eigenvalues | Note |
> | --- | --- | --- | --- |
> | $u(0,t)=u(L,t)=0$ | $\sin(n\pi x/L)$, $n\ge1$ | $(n\pi/L)^2$ | no zero mode |
> | $u_x(0,t)=u_x(L,t)=0$ | $\cos(n\pi x/L)$, $n\ge0$ | $(n\pi/L)^2$ | constant mode remains |
>
> The decay factor is always $e^{-k\lambda_n t}$, so higher spatial frequencies die faster.

> [!def] Steady-state subtraction {#def:heat-steady-state-subtraction}
> Nonhomogeneous endpoint temperatures are handled by subtracting a time-independent steady state. If $u(0,t)=A$ and $u(L,t)=B$, set
> $$
> s(x)=A+\frac{B-A}{L}x,\qquad v=u-s.
> $$
> Then $v_t=kv_{xx}$ with homogeneous endpoint data and initial data $v(x,0)=f(x)-s(x)$.

> [!def] Heat kernel initial limit {#def:heat-kernel-initial-limit}
> On the line, $G_t(x)=(4\pi kt)^{-1/2}e^{-x^2/(4kt)}$ is an approximate identity: its mass is $1$, it concentrates near $0$ as $t\downarrow0$, and $G_t*f\to f$ at continuity points of $f$.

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

> [!example] Multimode coefficient computation {#ex:heat-multimode-coefficients}
> **Problem.** Solve $u_t=u_{xx}$ on $0<x<\pi$, $u(0,t)=u(\pi,t)=0$, with $u(x,0)=x(\pi-x)$.
>
> **Setup.** Use
> $$
> u(x,t)=\sum_{n=1}^\infty b_ne^{-n^2t}\sin(nx),
> \qquad b_n=\frac2\pi\int_0^\pi x(\pi-x)\sin(nx)\,dx.
> $$
>
> **Steps.**
>
> 1. Integrate by parts twice to get
> $$
> \int_0^\pi x(\pi-x)\sin(nx)\,dx=\frac{2(1-(-1)^n)}{n^3}.
> $$
> 2. Therefore $b_n=4(1-(-1)^n)/(\pi n^3)$.
> 3. Even modes vanish; odd modes decay as $e^{-n^2t}$.
>
> **Answer.**
> $$
> u(x,t)=\sum_{\substack{n\ge1\\ n\ {\rm odd}}}
> \frac{8}{\pi n^3}e^{-n^2t}\sin(nx).
> $$
>
> **Check.** At $t=0$, the sine series recovers $x(\pi-x)$ on $(0,\pi)$; for $t>0$ each term solves the PDE and satisfies zero endpoint data.

> [!example] Neumann zero mode {#ex:heat-neumann-zero-mode}
> **Problem.** Solve $u_t=u_{xx}$ on $0<x<\pi$ with $u_x(0,t)=u_x(\pi,t)=0$ and $u(x,0)=2+\cos(3x)$.
>
> **Setup.** Neumann data use cosine modes, including the constant mode.
>
> **Steps.**
>
> 1. The constant part has eigenvalue $0$, so it does not decay.
> 2. The $\cos(3x)$ part has eigenvalue $9$, so it gets factor $e^{-9t}$.
>
> **Answer.** $u(x,t)=2+e^{-9t}\cos(3x)$.
>
> **Check.** $u_x=-3e^{-9t}\sin(3x)$, so both endpoint derivatives vanish. The average temperature remains $2$.

> [!example] Steady-state subtraction {#ex:heat-steady-subtraction}
> **Problem.** Solve $u_t=u_{xx}$ on $0<x<1$ with $u(0,t)=1$, $u(1,t)=3$, and $u(x,0)=1+2x+\sin(\pi x)$.
>
> **Setup.** The steady state is $s(x)=1+2x$. Write $v=u-s$.
>
> **Steps.**
>
> 1. Then $v_t=v_{xx}$ and $v(0,t)=v(1,t)=0$.
> 2. Initial data become $v(x,0)=\sin(\pi x)$.
> 3. The one sine mode decays by $e^{-\pi^2t}$.
>
> **Answer.** $u(x,t)=1+2x+e^{-\pi^2t}\sin(\pi x)$.
>
> **Check.** The endpoint temperatures are $1$ and $3$, and $u(x,0)$ is the prescribed initial profile.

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
> **Check.** $G_t$ has total mass $1$, solves the heat equation for $t>0$, and approaches the delta distribution as $t\downarrow 0$. Thus the initial condition is recovered in the approximate-identity sense.

Mode picture:

```text
boundary data -> spatial eigenfunctions -> coefficients b_n -> e^{-k lambda_n t} decay
Dirichlet     -> sine modes             -> no constant mode -> endpoints fixed at 0
Neumann       -> cosine modes           -> constant mode    -> average conserved
```

## Working Method

1. State the domain, $k$, initial data, and boundary conditions.
2. If boundary data are nonhomogeneous, subtract the steady state first.
3. For a bounded interval, solve the spatial eigenvalue problem first.
4. Expand the adjusted initial data in the resulting orthogonal basis.
5. Attach the exponential decay factor $e^{-k\lambda_n t}$ to each nonzero mode.
6. Verify the PDE, initial condition, boundary conditions, and initial-limit behavior separately.

## Common Failure Mode

The common failure is using cosine modes for a homogeneous Dirichlet problem or sine modes for a Neumann problem without checking endpoint conditions. Boundary conditions choose the eigenfunctions.

## Replies

To the first objection: separation is justified by the eigenvalue problem for the spatial operator. To the second: the kernel is the continuous-spectrum version of the same diagonalization. To the third: boundary conditions are part of the problem, not a later decoration.

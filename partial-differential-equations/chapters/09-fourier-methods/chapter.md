---
title: Fourier Methods
status: tested
sources:
  - partial-differential-equations-repo-derived §9
kg_deps:
  def:partial-differential-equations-fourier-methods: []
  thm:partial-differential-equations-fourier-methods-test:
    - def:partial-differential-equations-fourier-methods
  ex:fourier-sine-coefficients:
    - thm:partial-differential-equations-fourier-methods-test
  ex:fourier-transform-heat:
    - def:partial-differential-equations-fourier-methods
exports:
  - def:partial-differential-equations-fourier-methods
  - thm:partial-differential-equations-fourier-methods-test
  - ex:fourier-sine-coefficients
  - ex:fourier-transform-heat
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do Fourier series and transforms convert PDEs into algebraic or ordinary differential equations?

## Objections

One objection says Fourier methods are just coefficient recipes. Another says sine, cosine, and complex transforms are interchangeable. A third says convergence can be ignored once the formal answer is found.

## On The Contrary

Fourier methods work because the relevant differential operators are diagonal on the chosen Fourier basis. The boundary condition and domain determine which basis is legal.

## Main Answer

> [!def] Fourier methods {#def:partial-differential-equations-fourier-methods}
> Fourier methods expand a function in eigenfunctions or transform it into frequency space. On $(0,L)$ with zero Dirichlet data, use sine series. On the whole line, use a Fourier transform such as
> $$
> \widehat f(\xi)=\int_{\mathbb R}e^{-ix\xi}f(x)\,dx,\qquad
> f(x)=\frac{1}{2\pi}\int_{\mathbb R}e^{ix\xi}\widehat f(\xi)\,d\xi.
> $$

> [!thm] Fourier methods test {#thm:partial-differential-equations-fourier-methods-test}
> If the spatial operator maps each Fourier mode to a scalar multiple of the same mode, then the PDE decouples into scalar equations for the Fourier coefficients or transformed amplitudes.
> [!proof]
> For sine modes, $\partial_{xx}\sin(n\pi x/L)=-(n\pi/L)^2\sin(n\pi x/L)$. For the whole-line transform, $\widehat{\partial_{xx}u}=-\xi^2\widehat u$. In both cases the PDE becomes an ODE in time for each frequency.

> [!example] Sine coefficients {#ex:fourier-sine-coefficients}
> **Problem.** Expand $f(x)=x$ in a sine series on $(0,\pi)$.
>
> **Setup.** Write $x=\sum_{n=1}^\infty b_n\sin(nx)$ with $b_n=\frac{2}{\pi}\int_0^\pi x\sin(nx)\,dx$.
>
> **Steps.**
>
> 1. Integrate by parts: $\int_0^\pi x\sin(nx)\,dx=-\pi(-1)^n/n$.
> 2. Multiply by $2/\pi$.
> 3. Simplify the sign.
>
> **Answer.** $b_n=2(-1)^{n+1}/n$, so
> $$
> x\sim\sum_{n=1}^\infty \frac{2(-1)^{n+1}}{n}\sin(nx).
> $$
>
> **Check.** This is the sine expansion for the odd extension of $x$.

> [!example] Transform solve for heat {#ex:fourier-transform-heat}
> **Problem.** Solve $u_t=k u_{xx}$ on $\mathbb R$ with $u(x,0)=f(x)$ using the Fourier transform.
>
> **Setup.** Transform in $x$.
>
> **Steps.**
>
> 1. $\partial_t\widehat u=-k\xi^2\widehat u$.
> 2. $\widehat u(\xi,t)=e^{-k\xi^2t}\widehat f(\xi)$.
> 3. Invert to get convolution with the Gaussian heat kernel.
>
> **Answer.** $u(x,t)=\frac{1}{2\pi}\int e^{ix\xi}e^{-k\xi^2t}\widehat f(\xi)\,d\xi$.
>
> **Check.** Differentiating under the integral gives the PDE, and the factor tends to $1$ as $t\downarrow0$.

## Working Method

1. Determine the domain: interval, half-line, or whole line.
2. Match boundary data to sine, cosine, mixed eigenfunctions, or transforms.
3. State the transform convention or coefficient formula.
4. Convert derivatives into frequency multipliers.
5. Solve the decoupled equations and invert.

## Common Failure Mode

The common failure is using a whole-line transform on a bounded problem without encoding boundary conditions. Boundary conditions select the spectral representation.

## Replies

To the first objection: coefficients matter because they are coordinates in an eigenbasis. To the second: sine, cosine, and complex transforms encode different symmetry or boundary assumptions. To the third: convergence tells where the reconstructed solution equals the intended data.

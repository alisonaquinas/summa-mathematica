---
title: Fourier Methods
status: tested
sources:
  - partial-differential-equations-repo-derived §9
kg_deps:
  def:partial-differential-equations-fourier-methods: []
  def:fourier-boundary-basis:
    - def:partial-differential-equations-fourier-methods
  def:fourier-transform-convention:
    - def:partial-differential-equations-fourier-methods
  thm:partial-differential-equations-fourier-methods-test:
    - def:partial-differential-equations-fourier-methods
    - def:fourier-boundary-basis
  thm:fourier-inversion-convolution-parseval:
    - def:fourier-transform-convention
  ex:fourier-sine-coefficients:
    - thm:partial-differential-equations-fourier-methods-test
  ex:fourier-transform-heat:
    - def:partial-differential-equations-fourier-methods
  ex:fourier-half-line-sine-transform:
    - def:fourier-boundary-basis
  ex:fourier-parseval-decay:
    - thm:fourier-inversion-convolution-parseval
  ex:fourier-routing-table:
    - def:fourier-boundary-basis
exports:
  - def:partial-differential-equations-fourier-methods
  - def:fourier-boundary-basis
  - def:fourier-transform-convention
  - thm:partial-differential-equations-fourier-methods-test
  - thm:fourier-inversion-convolution-parseval
  - ex:fourier-sine-coefficients
  - ex:fourier-transform-heat
  - ex:fourier-half-line-sine-transform
  - ex:fourier-parseval-decay
  - ex:fourier-routing-table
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

> [!def] Boundary-selected basis {#def:fourier-boundary-basis}
> A Fourier basis is not chosen by taste. Dirichlet endpoints select sine modes, Neumann endpoints select cosine modes, periodic data select complex exponentials, and whole-line problems select Fourier integrals or transforms. Mixed or Robin conditions usually select a Sturm-Liouville eigenbasis instead of a bare sine/cosine table.

> [!def] Transform convention {#def:fourier-transform-convention}
> A transform convention is the complete pair of forward and inverse formulas, including constants. Once the convention is fixed, derivatives become multipliers: $\widehat{\partial_x u}=i\xi\widehat u$ and $\widehat{\partial_{xx}u}=-\xi^2\widehat u$ for sufficiently nice functions and then by density or distributional interpretation.

> [!thm] Fourier methods test {#thm:partial-differential-equations-fourier-methods-test}
> If the spatial operator maps each Fourier mode to a scalar multiple of the same mode, then the PDE decouples into scalar equations for the Fourier coefficients or transformed amplitudes.
> [!proof]
> For sine modes, $\partial_{xx}\sin(n\pi x/L)=-(n\pi/L)^2\sin(n\pi x/L)$. For the whole-line transform, $\widehat{\partial_{xx}u}=-\xi^2\widehat u$. In both cases the PDE becomes an ODE in time for each frequency.

> [!thm] Inversion, convolution, and Parseval checks {#thm:fourier-inversion-convolution-parseval}
> A Fourier solution must pass three separate checks: inversion reconstructs the candidate solution, convolution explains products of transforms such as heat kernels, and Parseval or Plancherel tracks $L^2$ energy.
> [!proof]
> Under the stated convention, multiplication by $e^{-k\xi^2t}$ in frequency space inverts to convolution with the heat kernel. Plancherel says that the $L^2$ norm of the solution is the $L^2$ norm of its transform up to the convention's constant. Since heat multipliers have size at most one and wave multipliers preserve oscillator energy frequency by frequency, the transform calculation gives both a formula and a stability check.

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

> [!example] Half-line sine transform {#ex:fourier-half-line-sine-transform}
> **Problem.** Explain why a heat problem on $x>0$ with $u(0,t)=0$ uses a sine transform rather than the whole-line transform directly.
>
> **Setup.** The boundary value forces an odd reflection across $x=0$.
>
> **Steps.**
>
> 1. Extend the initial data oddly to the whole line.
> 2. Odd functions have Fourier representations built from sine modes.
> 3. The heat multiplier $e^{-k\xi^2t}$ preserves oddness.
>
> **Answer.** The sine transform is the whole-line transform restricted to the odd extension that satisfies the Dirichlet boundary condition.
>
> **Check.** A cosine transform would give an even extension and would generally violate $u(0,t)=0$.

> [!example] Parseval heat decay {#ex:fourier-parseval-decay}
> **Problem.** If $u_t=u_{xx}$ on $(0,\pi)$ with zero Dirichlet data and $u(x,0)=\sum b_n\sin(nx)$, show that the $L^2$ norm decreases.
>
> **Setup.** The solution is $u(x,t)=\sum b_ne^{-n^2t}\sin(nx)$.
>
> **Steps.**
>
> 1. Orthogonality gives $\|u(\cdot,t)\|_2^2=\frac{\pi}{2}\sum |b_n|^2e^{-2n^2t}$.
> 2. Each factor $e^{-2n^2t}$ is at most $1$.
> 3. Compare with $\|u(\cdot,0)\|_2^2=\frac{\pi}{2}\sum |b_n|^2$.
>
> **Answer.** $\|u(\cdot,t)\|_2\le \|u(\cdot,0)\|_2$.
>
> **Check.** This is an energy statement, not just a coefficient computation.

> [!example] Fourier routing by domain and boundary {#ex:fourier-routing-table}
> **Problem.** Choose the representation for four heat or wave problems before doing any coefficient algebra.
>
> **Setup.** Route by domain and boundary condition first.
>
> **Steps.**
>
> 1. On $(0,L)$ with $u=0$ at both endpoints, use sine modes.
> 2. On $(0,L)$ with $u_x=0$ at both endpoints, use cosine modes, including the constant mode.
> 3. On a periodic interval, use complex exponentials.
> 4. On $\mathbb R$, use the whole-line Fourier transform; on $x>0$ use sine or cosine transforms after odd or even reflection when the boundary data allow it.
>
> **Answer.** The legal basis is selected by the operator together with domain and boundary data, not by the PDE name alone.
>
> **Check.** A wrong route usually violates a boundary condition before it fails algebraically.

## Working Method

1. Determine the domain: interval, half-line, or whole line.
2. Match boundary data to sine, cosine, periodic, mixed Sturm-Liouville, half-line, or whole-line transforms.
3. State the transform convention or coefficient formula, including inverse constants.
4. Convert derivatives into frequency multipliers.
5. Solve the decoupled equations and invert.
6. Check reconstruction, boundary conditions, and energy or convergence with Parseval, Plancherel, or an explicit kernel limit.

## Common Failure Mode

The common failure is using a whole-line transform on a bounded problem without encoding boundary conditions. Boundary conditions select the spectral representation.

## Replies

To the first objection: coefficients matter because they are coordinates in an eigenbasis. To the second: sine, cosine, and complex transforms encode different symmetry or boundary assumptions. To the third: convergence tells where the reconstructed solution equals the intended data.

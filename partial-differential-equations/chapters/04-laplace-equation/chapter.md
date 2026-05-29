---
title: Laplace Equation
status: tested
sources:
  - partial-differential-equations-repo-derived §4
kg_deps:
  def:partial-differential-equations-laplace-equation: []
  def:laplace-boundary-problems:
    - def:partial-differential-equations-laplace-equation
  def:laplace-polar-separation:
    - def:partial-differential-equations-laplace-equation
  def:laplace-green-potential-bridge:
    - def:partial-differential-equations-laplace-equation
  thm:partial-differential-equations-laplace-equation-test:
    - def:partial-differential-equations-laplace-equation
  thm:laplace-mean-value-property:
    - def:partial-differential-equations-laplace-equation
  ex:laplace-rectangle:
    - thm:partial-differential-equations-laplace-equation-test
  ex:laplace-disk-poisson-mode:
    - def:laplace-polar-separation
  ex:laplace-neumann-compatibility:
    - def:laplace-boundary-problems
  ex:laplace-maximum-principle:
    - def:partial-differential-equations-laplace-equation
exports:
  - def:partial-differential-equations-laplace-equation
  - def:laplace-boundary-problems
  - def:laplace-polar-separation
  - def:laplace-green-potential-bridge
  - thm:partial-differential-equations-laplace-equation-test
  - thm:laplace-mean-value-property
  - ex:laplace-rectangle
  - ex:laplace-disk-poisson-mode
  - ex:laplace-neumann-compatibility
  - ex:laplace-maximum-principle
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does Laplace's equation determine an interior harmonic function from boundary data?

## Objections

One objection says Laplace problems have no dynamics, so there is little to compute. Another says any separated product is acceptable. A third says uniqueness is obvious because the boundary is fixed.

## On The Contrary

Laplace's equation is elliptic. Boundary conditions control the whole domain, and the maximum principle is the key reason Dirichlet solutions are unique.

## Main Answer

> [!def] Laplace equation {#def:partial-differential-equations-laplace-equation}
> A harmonic function on a domain $\Omega\subset\mathbb R^n$ satisfies
> $$
> \Delta u=0.
> $$
> A Dirichlet problem prescribes $u$ on $\partial\Omega$; a Neumann problem prescribes the normal derivative $\partial u/\partial n$ and needs a compatibility condition.

> [!def] Laplace boundary problems {#def:laplace-boundary-problems}
> Dirichlet data fix boundary values and usually give uniqueness. Neumann data fix flux:
> $$
> \frac{\partial u}{\partial n}=g\quad \hbox{on }\partial\Omega .
> $$
> For $\Delta u=0$, Neumann data must satisfy $\int_{\partial\Omega}g\,dS=0$, and the solution is unique only up to an additive constant.

> [!def] Polar separation {#def:laplace-polar-separation}
> In a disk, Laplace's equation is
> $$
> u_{rr}+\frac1r u_r+\frac1{r^2}u_{\theta\theta}=0.
> $$
> Regular separated solutions at $r=0$ use
> $$
> 1,\qquad r^n\cos(n\theta),\qquad r^n\sin(n\theta)\quad(n\ge1).
> $$
> Terms $r^{-n}$ and $\log r$ are excluded for bounded harmonic functions in the full disk.

> [!def] Green/potential bridge {#def:laplace-green-potential-bridge}
> Separation solves Laplace boundary problems when geometry gives eigenfunctions. Green and potential methods solve the same elliptic boundary-control problem by writing solutions as boundary or volume potentials, with kernels corrected to satisfy domain boundary conditions.

> [!thm] Laplace equation solution test {#thm:partial-differential-equations-laplace-equation-test}
> If $u$ is harmonic on a bounded connected domain and continuous on the closure, then its maximum and minimum occur on the boundary. Therefore a Dirichlet problem has at most one solution.
> [!proof]
> For the maximum principle, apply the standard perturbation $u_\epsilon=u+\epsilon |x|^2$ and let $\epsilon\downarrow0$. For uniqueness, if $u$ and $v$ solve the same Dirichlet problem, then $w=u-v$ is harmonic and has zero boundary values. The maximum principle gives $w\le0$ and $-w\le0$, so $w=0$.

> [!thm] Mean-value property {#thm:laplace-mean-value-property}
> If $u$ is harmonic in a disk centered at $a$, then for every smaller circle
> $$
> u(a)=\frac1{2\pi}\int_0^{2\pi}u(a+\rho(\cos\theta,\sin\theta))\,d\theta .
> $$
> [!proof]
> Expand the boundary trace on the circle into Fourier modes. The regular harmonic extension has constant term plus $r^n$ sine and cosine modes. Averaging around the circle kills all nonconstant modes, leaving the center value.

> [!example] Rectangle separation {#ex:laplace-rectangle}
> **Problem.** Solve $\Delta u=0$ on $0<x<a$, $0<y<b$ with $u(0,y)=u(a,y)=u(x,0)=0$ and $u(x,b)=f(x)$.
>
> **Setup.** The zero side and bottom data suggest sine modes in $x$ and hyperbolic sine in $y$.
>
> **Steps.**
>
> 1. Put $u=X(x)Y(y)$ and set $X''/X=-Y''/Y=-\lambda$.
> 2. The conditions $X(0)=X(a)=0$ give $X_n=\sin(n\pi x/a)$.
> 3. The condition $Y(0)=0$ gives $Y_n(y)=\sinh(n\pi y/a)$.
> 4. Match the top boundary by expanding $f(x)=\sum b_n\sin(n\pi x/a)$.
>
> **Answer.**
> $$
> u(x,y)=\sum_{n=1}^\infty b_n
> \frac{\sinh(n\pi y/a)}{\sinh(n\pi b/a)}
> \sin(n\pi x/a),
> $$
> where $b_n=\frac{2}{a}\int_0^a f(x)\sin(n\pi x/a)\,dx$.
>
> **Check.** Each term is harmonic, three sides vanish, and the top side recovers the sine series for $f$.

> [!example] Disk Poisson mode {#ex:laplace-disk-poisson-mode}
> **Problem.** Solve $\Delta u=0$ in the unit disk with boundary data $u(1,\theta)=2+\cos(3\theta)-4\sin(2\theta)$.
>
> **Setup.** Use regular polar modes. Boundary Fourier coefficients pass directly to powers of $r$.
>
> **Steps.**
>
> 1. The constant boundary mode stays constant.
> 2. The $\cos(3\theta)$ mode becomes $r^3\cos(3\theta)$.
> 3. The $\sin(2\theta)$ mode becomes $r^2\sin(2\theta)$.
>
> **Answer.**
> $$
> u(r,\theta)=2+r^3\cos(3\theta)-4r^2\sin(2\theta).
> $$
>
> **Check.** Each polar mode is harmonic, the solution is bounded at $r=0$, and setting $r=1$ recovers the boundary data.

> [!example] Neumann compatibility {#ex:laplace-neumann-compatibility}
> **Problem.** Decide whether a harmonic function on the unit disk can satisfy $\partial u/\partial n=1+\cos\theta$ on the boundary.
>
> **Setup.** A harmonic Neumann problem requires net flux zero.
>
> **Steps.**
>
> 1. Compute $\int_0^{2\pi}(1+\cos\theta)\,d\theta=2\pi$.
> 2. The integral is not zero.
>
> **Answer.** No solution exists.
>
> **Check.** By the divergence theorem, $\int_{\partial\Omega}\partial u/\partial n\,dS=\int_\Omega\Delta u\,dA=0$ for harmonic $u$.

> [!example] Maximum-principle uniqueness {#ex:laplace-maximum-principle}
> **Problem.** Explain why the rectangle solution is the only solution with those boundary values.
>
> **Setup.** Let $u$ and $v$ be two continuous-on-closure, harmonic-in-interior solutions.
>
> **Steps.**
>
> 1. Set $w=u-v$.
> 2. Then $\Delta w=0$ and $w=0$ on the boundary.
> 3. The maximum principle gives $\max w=0$ and $\min w=0$.
>
> **Answer.** $w=0$, so $u=v$.
>
> **Check.** This uses the Dirichlet boundary condition; for Neumann data, constants must be handled separately.

Boundary route map:

| Domain/data signal | Route | Uniqueness check |
| --- | --- | --- |
| rectangle with side data | sine/hyperbolic separation | maximum principle |
| disk with angular data | polar Fourier modes | maximum principle |
| Neumann flux | compatibility plus quotient by constants | energy or divergence theorem |
| awkward bounded domain | Green or potential representation | kernel boundary correction |

## Working Method

1. Identify Dirichlet, Neumann, or mixed boundary data.
2. Check compatibility if the data are Neumann.
3. Choose coordinates matching the domain.
4. Separate variables and let boundary conditions choose eigenfunctions.
5. Expand the nonzero boundary data in the chosen basis.
6. Verify harmonicity and boundary data, then use a uniqueness principle.

## Common Failure Mode

The common failure is solving the PDE but not all boundary sides. A harmonic expression that misses one side of the boundary is not a solution of the boundary-value problem.

## Replies

To the first objection: no time variable does not mean no structure; elliptic problems are boundary controlled. To the second: separated factors must satisfy the correct side conditions. To the third: uniqueness comes from the maximum principle or an energy argument, not from visual plausibility.

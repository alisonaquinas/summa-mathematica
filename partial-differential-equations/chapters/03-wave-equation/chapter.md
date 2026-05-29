---
title: Wave Equation
status: tested
sources:
  - partial-differential-equations-repo-derived §3
kg_deps:
  def:partial-differential-equations-wave-equation: []
  thm:partial-differential-equations-wave-equation-test:
    - def:partial-differential-equations-wave-equation
  ex:wave-dalembert:
    - thm:partial-differential-equations-wave-equation-test
  ex:wave-energy:
    - def:partial-differential-equations-wave-equation
  ex:wave-fixed-string-modes:
    - thm:partial-differential-equations-wave-equation-test
exports:
  - def:partial-differential-equations-wave-equation
  - thm:partial-differential-equations-wave-equation-test
  - ex:wave-dalembert
  - ex:wave-energy
  - ex:wave-fixed-string-modes
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does the wave equation encode finite-speed propagation and energy conservation?

## Objections

One objection says the wave equation is just the heat equation with a second time derivative. Another says d'Alembert's formula is unrelated to separated strings. A third says energy identities are optional after an explicit formula is known.

## On The Contrary

The wave equation is hyperbolic. Its information travels along characteristics, and its natural check is not decay but conserved energy when no boundary work is done.

## Main Answer

> [!def] Wave equation {#def:partial-differential-equations-wave-equation}
> The one-dimensional wave equation is
> $$
> u_{tt}=c^2u_{xx},
> $$
> with displacement $u$, wave speed $c>0$, initial displacement $u(x,0)=f(x)$, and initial velocity $u_t(x,0)=g(x)$.

> [!thm] Wave equation solution test {#thm:partial-differential-equations-wave-equation-test}
> On the whole line,
> $$
> u(x,t)=\frac{f(x-ct)+f(x+ct)}{2}
> +\frac{1}{2c}\int_{x-ct}^{x+ct}g(s)\,ds.
> $$
> On a fixed string $0<x<L$ with $u(0,t)=u(L,t)=0$, separated modes are $\sin(n\pi x/L)$ with oscillating factors $\cos(cn\pi t/L)$ and $\sin(cn\pi t/L)$.
> [!proof]
> In variables $\xi=x-ct$ and $\eta=x+ct$, the PDE becomes $u_{\xi\eta}=0$, so $u=F(\xi)+G(\eta)$. The initial data determine $F$ and $G$, giving d'Alembert's formula. For a fixed string, separation gives $X''+\lambda X=0$ and $T''+c^2\lambda T=0$.

> [!example] d'Alembert calculation {#ex:wave-dalembert}
> **Problem.** Solve $u_{tt}=9u_{xx}$ on the line with $u(x,0)=\cos x$ and $u_t(x,0)=0$.
>
> **Setup.** Here $c=3$, $f(x)=\cos x$, and $g=0$.
>
> **Steps.**
>
> 1. Use d'Alembert: $u=(f(x-3t)+f(x+3t))/2$.
> 2. Substitute $f$: $u=(\cos(x-3t)+\cos(x+3t))/2$.
> 3. Use the cosine identity.
>
> **Answer.** $u(x,t)=\cos x\cos(3t)$.
>
> **Check.** $u_{tt}=-9\cos x\cos(3t)$ and $9u_{xx}=-9\cos x\cos(3t)$. Also $u(x,0)=\cos x$ and $u_t(x,0)=0$.

> [!example] Energy identity {#ex:wave-energy}
> **Problem.** Show that a fixed string with zero endpoint displacement conserves
> $$
> E(t)=\frac12\int_0^L (u_t^2+c^2u_x^2)\,dx.
> $$
>
> **Setup.** Assume a smooth solution of $u_{tt}=c^2u_{xx}$ and $u(0,t)=u(L,t)=0$.
>
> **Steps.**
>
> 1. Differentiate under the integral.
> 2. Substitute $u_{tt}=c^2u_{xx}$.
> 3. Integrate $c^2\int u_tu_{xx}\,dx$ by parts.
> 4. Boundary terms vanish because $u_t(0,t)=u_t(L,t)=0$.
>
> **Answer.** $E'(t)=0$.
>
> **Check.** The argument identifies exactly where fixed endpoints are used.

> [!example] Fixed string modes with velocity {#ex:wave-fixed-string-modes}
> **Problem.** Solve $u_{tt}=4u_{xx}$ on $0<x<\pi$ with $u(0,t)=u(\pi,t)=0$, $u(x,0)=\sin x$, and $u_t(x,0)=6\sin(3x)$.
>
> **Setup.** Fixed endpoints select sine modes. With $c=2$, mode $n$ oscillates with frequency $2n$.
>
> **Steps.**
>
> 1. The displacement data contributes $\cos(2t)\sin x$.
> 2. A pure initial velocity $6\sin(3x)$ contributes $B_3\sin(6t)\sin(3x)$.
> 3. Match velocity: $u_t(x,0)=6B_3\sin(3x)=6\sin(3x)$, so $B_3=1$.
>
> **Answer.** $u(x,t)=\cos(2t)\sin x+\sin(6t)\sin(3x)$.
>
> **Check.** The first term supplies the initial displacement, and the second term supplies the initial velocity without changing $u(x,0)$.

## Working Method

1. Decide whether the problem is whole-line, half-line, or bounded interval.
2. For whole-line data, use characteristics and d'Alembert's formula.
3. For fixed/free strings, solve the corresponding Sturm-Liouville eigenproblem.
4. Match both initial displacement and initial velocity.
5. Use an energy identity to check signs and boundary assumptions.

## Common Failure Mode

The common failure is copying the heat-equation exponential factor into a wave problem. Wave modes oscillate; they do not decay unless damping is present.

## Replies

To the first objection: the second time derivative changes the type from parabolic to hyperbolic. To the second: both formulas express left- and right-moving waves through different bases. To the third: energy proves uniqueness and catches boundary mistakes.

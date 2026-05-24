---
title: Nonlinear Introduction
status: tested
sources:
  - partial-differential-equations-repo-derived §11
kg_deps:
  def:partial-differential-equations-nonlinear-introduction: []
  thm:partial-differential-equations-nonlinear-introduction-test:
    - def:partial-differential-equations-nonlinear-introduction
  ex:burgers-characteristics:
    - thm:partial-differential-equations-nonlinear-introduction-test
  ex:rankine-hugoniot:
    - def:partial-differential-equations-nonlinear-introduction
exports:
  - def:partial-differential-equations-nonlinear-introduction
  - thm:partial-differential-equations-nonlinear-introduction-test
  - ex:burgers-characteristics
  - ex:rankine-hugoniot
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

What changes when a PDE is nonlinear and characteristics can cross?

## Objections

One objection says nonlinear PDEs can be treated by the same superposition used for linear equations. Another says shocks are numerical artifacts. A third says Navier-Stokes should be introduced only as a formula list.

## On The Contrary

Nonlinear equations can create new behavior: characteristics depend on the solution, smooth solutions may break, and weak solutions require admissibility conditions.

## Main Answer

> [!def] Nonlinear introduction {#def:partial-differential-equations-nonlinear-introduction}
> A nonlinear PDE contains nonlinear dependence on the unknown or its derivatives. The model scalar conservation law is
> $$
> u_t+f(u)_x=0.
> $$
> For inviscid Burgers, $f(u)=u^2/2$, so $u_t+u u_x=0$.

> [!thm] Nonlinear introduction test {#thm:partial-differential-equations-nonlinear-introduction-test}
> For smooth inviscid Burgers solutions, $u$ is constant along curves satisfying $x'(t)=u$. If characteristics carrying larger left values catch slower right values, a shock forms and a weak entropy solution is needed.
> [!proof]
> Along a curve $x(t)$, $d(u(x(t),t))/dt=u_t+x'(t)u_x$. Choosing $x'=u$ makes this derivative $u_t+uu_x=0$. Since the speed equals the carried value, different initial heights move at different speeds and can intersect.

> [!example] Burgers characteristics {#ex:burgers-characteristics}
> **Problem.** Solve $u_t+u u_x=0$ before breaking for initial data $u(x,0)=1-x$.
>
> **Setup.** A particle starting at $\xi$ carries value $u=1-\xi$ and moves with speed $1-\xi$.
>
> **Steps.**
>
> 1. Characteristic: $x=\xi+(1-\xi)t=t+\xi(1-t)$.
> 2. Solve for $\xi=(x-t)/(1-t)$ while $t<1$.
> 3. Substitute into $u=1-\xi$.
>
> **Answer.** $u(x,t)=(1-x)/(1-t)$ for $t<1$.
>
> **Check.** The denominator shows characteristic crossing at $t=1$.

> [!example] Rankine-Hugoniot speed {#ex:rankine-hugoniot}
> **Problem.** Find the shock speed for Burgers data $u_L=2$, $u_R=0$.
>
> **Setup.** For $u_t+f(u)_x=0$, the jump speed is
> $$
> s=\frac{f(u_R)-f(u_L)}{u_R-u_L}.
> $$
>
> **Steps.**
>
> 1. Use $f(u)=u^2/2$.
> 2. Compute $f(2)=2$ and $f(0)=0$.
> 3. $s=(0-2)/(0-2)=1$.
>
> **Answer.** The shock moves with speed $1$.
>
> **Check.** The entropy condition for convex flux requires $u_L>u_R$, which holds.

## Working Method

1. Identify whether the equation is a nonlinear first-order equation, conservation law, viscous regularization, or system.
2. Use characteristics while the solution is smooth.
3. Detect crossing by differentiating the characteristic map.
4. After crossing, use weak conservation form and Rankine-Hugoniot.
5. Add entropy or viscosity criteria to select the physical weak solution.

## Common Failure Mode

The common failure is applying linear superposition. If $u$ and $v$ solve Burgers, $u+v$ usually does not solve it because the transport speed depends on the solution.

## Replies

To the first objection: nonlinear equations do not preserve sums in general. To the second: shocks are weak solutions forced by characteristic crossing. To the third: Navier-Stokes is best introduced as a coupled nonlinear conservation and diffusion system, with existence theory clearly beyond this introductory chapter.

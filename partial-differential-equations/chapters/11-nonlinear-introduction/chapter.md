---
title: Nonlinear Introduction
status: tested
sources:
  - partial-differential-equations-repo-derived §11
kg_deps:
  def:partial-differential-equations-nonlinear-introduction: []
  def:nonlinear-conservation-law:
    - def:partial-differential-equations-nonlinear-introduction
  def:entropy-condition:
    - def:nonlinear-conservation-law
  def:rarefaction-fan:
    - def:nonlinear-conservation-law
  def:viscous-burgers-boundary-route:
    - def:partial-differential-equations-nonlinear-introduction
  def:navier-stokes-survey-boundary:
    - def:partial-differential-equations-nonlinear-introduction
  thm:partial-differential-equations-nonlinear-introduction-test:
    - def:partial-differential-equations-nonlinear-introduction
  ex:burgers-characteristics:
    - thm:partial-differential-equations-nonlinear-introduction-test
  ex:rankine-hugoniot:
    - def:entropy-condition
  ex:burgers-rarefaction-fan:
    - def:rarefaction-fan
  ex:viscous-burgers-routing:
    - def:viscous-burgers-boundary-route
exports:
  - def:partial-differential-equations-nonlinear-introduction
  - def:nonlinear-conservation-law
  - def:entropy-condition
  - def:rarefaction-fan
  - def:viscous-burgers-boundary-route
  - def:navier-stokes-survey-boundary
  - thm:partial-differential-equations-nonlinear-introduction-test
  - ex:burgers-characteristics
  - ex:rankine-hugoniot
  - ex:burgers-rarefaction-fan
  - ex:viscous-burgers-routing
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

> [!def] Nonlinear conservation law {#def:nonlinear-conservation-law}
> A scalar conservation law has the form $u_t+f(u)_x=0$. Smooth solutions also satisfy $u_t+f'(u)u_x=0$, so characteristics travel with speed $f'(u)$.

> [!def] Entropy condition {#def:entropy-condition}
> A weak solution of a conservation law is not unique without an admissibility rule. For convex flux, a shock from $u_L$ to $u_R$ is entropy-admissible when characteristics enter the shock:
> $$
> f'(u_L)>s>f'(u_R),
> \qquad
> s=\frac{f(u_R)-f(u_L)}{u_R-u_L}.
> $$

> [!def] Rarefaction fan {#def:rarefaction-fan}
> For convex flux and Riemann data with $u_L<u_R$, characteristics spread apart instead of colliding. The entropy solution is a fan, and for Burgers it is
> $$
> u(x,t)=
> \begin{cases}
> u_L,&x/t<u_L,\\
> x/t,&u_L\le x/t\le u_R,\\
> u_R,&x/t>u_R.
> \end{cases}
> $$

> [!def] Viscous Burgers boundary route {#def:viscous-burgers-boundary-route}
> Viscous Burgers adds diffusion:
> $$
> u_t+u u_x=\nu u_{xx},\qquad \nu>0.
> $$
> It smooths shocks over a thin layer and can be transformed by the Cole-Hopf substitution into a heat-type equation. In this book it is a route marker, not a full replacement for the heat chapter.

> [!def] Navier-Stokes survey boundary {#def:navier-stokes-survey-boundary}
> Incompressible Navier-Stokes couples nonlinear transport, pressure, viscosity, and incompressibility:
> $$
> u_t+(u\cdot\nabla)u+\nabla p=\nu\Delta u,\qquad \nabla\cdot u=0.
> $$
> This chapter only identifies the PDE family and the role of nonlinearity; existence, uniqueness, and turbulence are outside its teaching scope.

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

> [!example] Burgers rarefaction fan {#ex:burgers-rarefaction-fan}
> **Problem.** Solve Burgers Riemann data $u_L=0$, $u_R=2$ in entropy form.
>
> **Setup.** Since $u_L<u_R$, characteristics spread apart. Use the self-similar variable $\xi=x/t$.
>
> **Steps.**
>
> 1. Left characteristics have speed $0$.
> 2. Right characteristics have speed $2$.
> 3. Between them, set $u=\xi=x/t$ so the characteristic speed matches position.
>
> **Answer.**
> $$
> u(x,t)=
> \begin{cases}
> 0,&x/t<0,\\
> x/t,&0\le x/t\le2,\\
> 2,&x/t>2.
> \end{cases}
> $$
>
> **Check.** The fan is continuous and characteristics leave the initial jump instead of entering a shock.

> [!example] Viscous Burgers routing {#ex:viscous-burgers-routing}
> **Problem.** Choose a method for $u_t+u u_x=\nu u_{xx}$ with small $\nu>0$.
>
> **Setup.** This is not solved by linear superposition and not by inviscid shocks alone.
>
> **Steps.**
>
> 1. Characteristics explain the steepening tendency from $u u_x$.
> 2. Diffusion $\nu u_{xx}$ smooths gradients and prevents a true jump for $\nu>0$.
> 3. For explicit analysis, route to the Cole-Hopf substitution and heat-equation tools.
> 4. For the inviscid limit $\nu\downarrow0$, compare with entropy solutions.
>
> **Answer.** Use viscous regularization/Cole-Hopf when $\nu>0$; use Rankine-Hugoniot plus entropy after taking the inviscid limit.
>
> **Check.** The selected route names both nonlinear transport and diffusion, so it does not confuse viscous and inviscid Burgers.

Nonlinear routing table:

| Signal | Behavior | Tool |
| --- | --- | --- |
| smooth Burgers before crossing | solution rides characteristics | characteristic map |
| $u_L>u_R$ for convex flux | compression | entropy shock |
| $u_L<u_R$ for convex flux | spreading | rarefaction fan |
| $\nu u_{xx}$ present | shocks smoothed | viscous/Cole-Hopf route |
| vector incompressible flow | coupled system | Navier-Stokes survey boundary |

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

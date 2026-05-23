---
title: First Order PDEs
status: tested
sources:
  - partial-differential-equations-repo-derived §1
kg_deps:
  def:characteristic-curve:
    - def:first-order-pde
  def:lagrange-auxiliary-equations:
    - def:characteristic-curve
  thm:lagrange-characteristic-solution-test:
    - def:lagrange-auxiliary-equations
  def:nonlinear-integrals:
    - def:first-order-pde
  thm:charpit-equations:
    - def:nonlinear-integrals
exports:
  - def:first-order-pde
  - def:characteristic-curve
  - def:lagrange-auxiliary-equations
  - thm:lagrange-characteristic-solution-test
  - def:nonlinear-integrals
  - thm:charpit-equations
  - ex:transport-characteristics
  - ex:lagrange-two-integrals
  - ex:clairaut-nonlinear-integral
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner solve first-order partial differential equations without
mistaking a visible derivative pattern for a justified method?

## Learning Targets

- Classify a first-order PDE by order, linearity, and dependence on the unknown
  function and its first derivatives.
- Explain characteristics as curves along which a PDE becomes an ordinary
  differential equation.
- Solve a linear first-order PDE in Lagrange form by finding two independent
  first integrals.
- Distinguish complete, general, singular, and particular integrals for
  nonlinear first-order PDEs.
- Choose a standard nonlinear method or Charpit's method and verify the
  resulting surface by substitution.

## Prerequisites

The chapter assumes partial derivatives, the chain rule for functions of two
variables, first-order ordinary differential equations, and the idea that a
surface may be described as a graph \(z=z(x,y)\). Write
\[
  p=z_x,\qquad q=z_y.
\]
The symbols \(p\) and \(q\) are not new independent variables until a method
temporarily treats them that way; they still mean derivatives of the unknown
surface.

## Objections

One objection says that first-order PDEs should be solved by matching each
equation to a memorized pattern, because the computations are short once the
pattern is known.

Another objection says that characteristics are only a geometric story and can
be skipped if one can manipulate \(p\) and \(q\) algebraically.

## On The Contrary

The derivative symbols do not determine the method. A first-order equation may
be linear, quasilinear, or fully nonlinear, and the correct verification depends
on that classification.

## Main Answer

> [!def] First-Order PDE {#def:first-order-pde}
> A first-order partial differential equation for an unknown graph
> \(z=z(x,y)\) is an equation
> \[
>   F(x,y,z,p,q)=0,\qquad p=z_x,\quad q=z_y,
> \]
> in which no derivative of order higher than one appears. It is linear in the
> unknown if it has the form \(a(x,y)z_x+b(x,y)z_y+c(x,y)z=d(x,y)\). It is
> quasilinear if it is linear in \(p\) and \(q\), possibly with coefficients
> depending on \(x,y,z\), as in \(P(x,y,z)p+Q(x,y,z)q=R(x,y,z)\). It is
> nonlinear when \(p,q\), or \(z\), occur in a way not covered by those forms.

Classification is the first step because "first order" only describes the
highest derivative. It does not say whether Lagrange's method, a standard
nonlinear form, Charpit's method, or a Cauchy characteristic construction is the
right tool.

| Form | Recognition test | Natural next method |
|------|------------------|---------------------|
| Linear | \(a(x,y)z_x+b(x,y)z_y+c(x,y)z=d(x,y)\) | characteristics plus a linear ODE along each curve |
| Quasilinear Lagrange form | \(P(x,y,z)p+Q(x,y,z)q=R(x,y,z)\) | Lagrange auxiliary equations |
| Fully nonlinear | \(F(x,y,z,p,q)=0\) with nonlinear dependence on \(p,q\) | standard forms or Charpit |

## Characteristics

> [!def] Characteristic Curve {#def:characteristic-curve}
> A characteristic curve for a quasilinear first-order PDE
> \[
>   P(x,y,z)z_x+Q(x,y,z)z_y=R(x,y,z)
> \]
> is a curve \(s\mapsto (x(s),y(s),z(s))\) on a solution surface whose tangent
> vector satisfies
> \[
>   \frac{dx}{ds}=P,\qquad \frac{dy}{ds}=Q,\qquad \frac{dz}{ds}=R.
> \]
> Along such a curve, the PDE becomes an ODE for the values of \(z\) on the
> surface.

The reason is the chain rule:
\[
  \frac{d}{ds}z(x(s),y(s))
  =z_x\frac{dx}{ds}+z_y\frac{dy}{ds}
  =Pp+Qq
  =R.
\]
Thus a characteristic is not decoration. It is the curve on which the PDE's
directional derivative is exactly the prescribed right-hand side.

For a Cauchy problem, data must be placed on a curve that is not itself a
characteristic direction. If the initial curve is characteristic, it may carry
only repeated information and fail to determine a surface uniquely.

> [!example] Transport Characteristics {#ex:transport-characteristics}
> **Problem.** Solve \(z_x+z_y=0\) with initial data \(z(x,0)=\sin x\).
> **Setup.** Here \(P=1\), \(Q=1\), and \(R=0\). The characteristic equations are
> \(dx/ds=1\), \(dy/ds=1\), \(dz/ds=0\).
> **Steps.**
> 1. From \(dx/ds=dy/ds\), get \(x-y=C\).
> 2. From \(dz/ds=0\), \(z\) is constant along each characteristic.
> 3. The characteristic through \((x,y)\) meets the initial line \(y=0\) at \((x-y,0)\).
> 4. Use the initial data there: \(z(x,y)=\sin(x-y)\).
> **Answer.** The solution is \(z(x,y)=\sin(x-y)\).
> **Check.** \(z_x=\cos(x-y)\) and \(z_y=-\cos(x-y)\), so
> \(z_x+z_y=0\). Also \(z(x,0)=\sin x\).

## Lagrange's Method

> [!def] Lagrange Auxiliary Equations {#def:lagrange-auxiliary-equations}
> For the quasilinear first-order equation
> \[
>   P(x,y,z)p+Q(x,y,z)q=R(x,y,z),
> \]
> Lagrange's auxiliary equations are
> \[
>   \frac{dx}{P}=\frac{dy}{Q}=\frac{dz}{R}.
> \]
> Two independent first integrals \(u(x,y,z)=a\) and \(v(x,y,z)=b\) of this
> characteristic system determine the general integral
> \[
>   \phi(u,v)=0,
> \]
> where \(\phi\) is an arbitrary differentiable function.

A first integral is a quantity constant along every characteristic. Two
independent first integrals are needed because a surface in three-dimensional
space is one relation among \(x,y,z\), while a characteristic curve is the
intersection of two such constants.

> [!thm] Lagrange Characteristic Solution Test {#thm:lagrange-characteristic-solution-test}
> Suppose \(u\) and \(v\) are independent first integrals of
> \(dx/P=dy/Q=dz/R\). Then every differentiable relation
> \(\phi(u,v)=0\), on a region where it defines a surface \(z=z(x,y)\), solves
> \(Pp+Qq=R\).
> [!proof]
> Since \(u\) and \(v\) are first integrals, the characteristic vector field
> \(V=(P,Q,R)\) satisfies \(V\cdot \nabla u=0\) and \(V\cdot \nabla v=0\). If
> \(w(x,y,z)=\phi(u,v)\), then \(V\cdot \nabla w=0\) by the chain rule. On the
> surface \(w=0\), implicit differentiation gives \(p=-w_x/w_z\) and
> \(q=-w_y/w_z\) when \(w_z\ne0\). The identity
> \(P w_x+Q w_y+R w_z=0\) becomes \(Pp+Qq=R\). The same argument applies on
> patches where another coordinate is used for the graph.

> [!example] Lagrange Equation with Two First Integrals {#ex:lagrange-two-integrals}
> **Problem.** Solve \(x p+y q=z\) by Lagrange's method.
> **Setup.** This is \(Pp+Qq=R\) with \(P=x\), \(Q=y\), and \(R=z\), so the
> auxiliary equations are \(dx/x=dy/y=dz/z\).
> **Steps.**
> 1. From \(dx/x=dy/y\), integrate \(d(\log x)=d(\log y)\) to get \(y/x=a\). Let \(u=y/x\).
> 2. From \(dx/x=dz/z\), integrate \(d(\log x)=d(\log z)\) to get \(z/x=b\). Let \(v=z/x\).
> 3. The two first integrals \(u=y/x\) and \(v=z/x\) are independent where \(x\ne0\), since they vary separately with \(y\) and \(z\).
> 4. Write the general solution as \(\phi(u,v)=0\), equivalently \(z=x f(y/x)\) for an arbitrary differentiable \(f\).
> **Answer.** On \(x\ne0\), the general integral is
> \[
>   \phi\!\left(\frac{y}{x},\frac{z}{x}\right)=0,
> \]
> or \(z=x f(y/x)\).
> **Check.** If \(r=y/x\) and \(z=x f(r)\), then
> \(p=f(r)-r f'(r)\) and \(q=f'(r)\). Hence
> \(xp+yq=x(f-rf')+xr f'=x f=z\), as required.

## Nonlinear First-Order PDEs

> [!def] Nonlinear Integrals {#def:nonlinear-integrals}
> For a nonlinear first-order PDE \(F(x,y,z,p,q)=0\), a complete integral is a
> two-parameter family \(G(x,y,z,a,b)=0\) whose derivative values satisfy the
> PDE. A general integral is obtained by allowing one parameter relation, often
> \(b=\psi(a)\), and taking the associated envelope. A singular integral is an
> envelope of the complete integral family obtained by eliminating the
> parameters using stationarity conditions. A particular integral is any one
> solution selected by data or by fixed parameter values.

The nonlinear workflow is not "use Charpit immediately." First screen for a
standard form:

- If the equation involves only \(p\) and \(q\), try constant derivative values
  constrained by that relation.
- If it has Clairaut form
  \[
    z=px+qy+f(p,q),
  \]
  use \(p=a\), \(q=b\) and form \(z=ax+by+f(a,b)\).
- If no standard form fits, use Charpit's characteristic system to seek a
  compatible relation among \(x,y,z,p,q\).

> [!thm] Charpit Equations {#thm:charpit-equations}
> For \(F(x,y,z,p,q)=0\), Charpit's method follows the characteristic system
> \[
> \frac{dx}{F_p}
> =\frac{dy}{F_q}
> =\frac{dz}{pF_p+qF_q}
> =\frac{dp}{-(F_x+pF_z)}
> =\frac{dq}{-(F_y+qF_z)}.
> \]
> A compatible first integral of this system, together with \(F=0\), can
> determine \(p\) and \(q\); then \(dz=p\,dx+q\,dy\) is integrated to recover a
> complete integral.

> [!example] Nonlinear Clairaut Integral with Verification {#ex:clairaut-nonlinear-integral}
> **Problem.** Find and verify a complete integral, and then find the singular
> integral, for \(z=xp+yq+p^2+q^2\).
> **Setup.** This is nonlinear because \(p^2\) and \(q^2\) appear. It has
> Clairaut form \(z=px+qy+f(p,q)\) with \(f(p,q)=p^2+q^2\), so the standard
> Clairaut method is more direct than Charpit.
> **Steps.**
> 1. Set \(p=a\) and \(q=b\), where \(a,b\) are constants.
> 2. Integrate \(z_x=a\), \(z_y=b\) to get \(z=ax+by+C(a,b)\).
> 3. Match the PDE's remaining term by taking \(C(a,b)=a^2+b^2\).
> 4. The complete integral is \(z=ax+by+a^2+b^2\).
> 5. For the singular integral, solve \(\partial z/\partial a=x+2a=0\) and \(\partial z/\partial b=y+2b=0\), so \(a=-x/2\), \(b=-y/2\).
> **Answer.** A complete integral is
> \[
>   z=ax+by+a^2+b^2.
> \]
> Its singular integral is
> \[
>   z=-\frac{x^2+y^2}{4}.
> \]
> **Check.** For the complete integral, \(p=a\) and \(q=b\), so the right side
> is \(xa+yb+a^2+b^2=z\). For the singular integral,
> \(p=-x/2\) and \(q=-y/2\), and
> \(xp+yq+p^2+q^2=-(x^2+y^2)/4=z\).

## Method Selection

Use this short decision path before calculating:

1. If \(p\) and \(q\) appear linearly and the coefficients depend only on
   \(x,y,z\), use characteristics and Lagrange's auxiliary equations.
2. If \(p\) or \(q\) appears nonlinearly, rewrite the equation as
   \(F(x,y,z,p,q)=0\) and look for standard nonlinear forms.
3. If a standard nonlinear form is visible, use it and verify by substitution.
4. If no standard form is visible, set up Charpit's equations and search for a
   compatible first integral before integrating \(dz=p\,dx+q\,dy\).
5. If initial data are supplied, check that the data curve is not characteristic
   before expecting uniqueness.

## Common Failure Modes

- Calling every first-order PDE "linear." The order is about derivative height;
  linearity is about how \(z,p,q\) occur.
- Writing only one first integral in Lagrange's method. One integral describes a
  family of characteristic surfaces, not the full general solution.
- Treating \(\phi(u,v)=0\) as a constant instead of an arbitrary relation.
- Using Charpit when a standard nonlinear form is already available.
- Accepting a complete or singular integral without substituting \(p=z_x\) and
  \(q=z_y\) back into the original PDE.

## Practice Directions

When solving a problem from this chapter, write the classification line first,
then the characteristic or nonlinear auxiliary equations, then the verification.
The verification is part of the solution, not an optional afterthought.

## Replies

To the first objection: pattern memory can shorten a computation only after the
equation has been classified. Without classification, the same symbols \(p\)
and \(q\) can send the learner to the wrong method.

To the second objection: characteristics are the mechanism behind Lagrange's
method and Cauchy data propagation. Algebraic manipulation of \(p\) and \(q\)
does not explain why the solution surface is determined by curves.

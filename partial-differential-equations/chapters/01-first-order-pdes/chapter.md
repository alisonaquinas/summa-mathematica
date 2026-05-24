---
title: First Order Pdes
status: tested
sources:
  - partial-differential-equations-repo-derived §1
kg_deps:
  def:first-order-pde: []
  def:characteristic-curve:
    - def:first-order-pde
  def:lagrange-auxiliary-equations:
    - def:first-order-pde
  def:nonlinear-integrals:
    - def:first-order-pde
  thm:lagrange-characteristic-solution-test:
    - def:lagrange-auxiliary-equations
  thm:charpit-equations:
    - def:nonlinear-integrals
  ex:lagrange-two-integrals:
    - thm:lagrange-characteristic-solution-test
  ex:clairaut-nonlinear-integral:
    - thm:charpit-equations
exports:
  - def:first-order-pde
  - def:characteristic-curve
  - def:lagrange-auxiliary-equations
  - thm:lagrange-characteristic-solution-test
  - def:nonlinear-integrals
  - thm:charpit-equations
  - ex:lagrange-two-integrals
  - ex:clairaut-nonlinear-integral
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do first-order PDE methods turn an equation with partial derivatives into curves that can actually be integrated?

## Objections

One objection says that a first-order PDE is just an ODE with more letters. Another says that Lagrange's auxiliary equations are a formula to memorize. A third says that nonlinear first-order equations can be handled by guessing a separated form.

## On The Contrary

For a surface $z=u(x,y)$, first derivatives $p=u_x$ and $q=u_y$ describe tangent-plane data. First-order methods work only when the PDE tells us how that tangent data propagates along characteristic curves.

## Main Answer

> [!def] First Order Pde {#def:first-order-pde}
> A first-order PDE for $u(x,y)$ is an equation involving $x,y,u,u_x,u_y$ and no higher partial derivatives. In the classical notation $z=u(x,y)$, write $p=z_x$ and $q=z_y$. A linear first-order equation has the Lagrange form
> $$
> P(x,y,z)p+Q(x,y,z)q=R(x,y,z).
> $$

> [!def] Characteristic Curve {#def:characteristic-curve}
> A characteristic curve is a curve $(x(s),y(s),z(s))$ on the integral surface whose tangent vector is forced by the PDE. For $Pp+Qq=R$, the characteristic system is
> $$
> \frac{dx}{ds}=P,\qquad \frac{dy}{ds}=Q,\qquad \frac{dz}{ds}=R.
> $$

> [!def] Lagrange Auxiliary Equations {#def:lagrange-auxiliary-equations}
> The Lagrange auxiliary equations are the equivalent ratio form
> $$
> \frac{dx}{P}=\frac{dy}{Q}=\frac{dz}{R}.
> $$
> Two independent first integrals $U(x,y,z)=c_1$ and $V(x,y,z)=c_2$ give the complete implicit solution
> $$
> \Phi(U,V)=0.
> $$

> [!def] Nonlinear Integrals {#def:nonlinear-integrals}
> For a nonlinear equation $F(x,y,z,p,q)=0$, a complete integral is a two-parameter family $z=\phi(x,y,a,b)$. A general integral relates the parameters, a particular integral fixes them, and a singular integral is an envelope obtained by eliminating the parameters with derivative conditions.

> [!thm] Lagrange Characteristic Solution Test {#thm:lagrange-characteristic-solution-test}
> If $U$ and $V$ are independent first integrals of $dx/P=dy/Q=dz/R$, then every differentiable relation $\Phi(U,V)=0$ solves $Pz_x+Qz_y=R$ where the implicit surface is regular.
> [!proof]
> Along a characteristic, $dU/ds=U_xP+U_yQ+U_zR=0$ and similarly $dV/ds=0$. Thus $\Phi(U,V)$ is constant on every characteristic. A regular integral surface built from those curves has tangent data satisfying $dz=p\,dx+q\,dy$ and the characteristic tangent condition gives $Pp+Qq=R$.

> [!thm] Charpit Equations {#thm:charpit-equations}
> For $F(x,y,z,p,q)=0$, Charpit's characteristic equations are
> $$
> \frac{dx}{F_p}=\frac{dy}{F_q}=\frac{dz}{pF_p+qF_q}
> =\frac{-dp}{F_x+pF_z}=\frac{-dq}{F_y+qF_z}.
> $$
> They extend the characteristic idea from linear equations to nonlinear tangent-plane constraints.
> [!proof]
> Differentiate $F=0$ along a curve on the solution surface and use $dz=p\,dx+q\,dy$. The displayed system is the compatibility condition that keeps the moving tangent plane on the hypersurface $F=0$ in $(x,y,z,p,q)$-space.

> [!example] Lagrange two integrals {#ex:lagrange-two-integrals}
> **Problem.** Solve $yz_x+xz_y=0$.
>
> **Setup.** Here $P=y$, $Q=x$, and $R=0$, so
> $$
> \frac{dx}{y}=\frac{dy}{x}=\frac{dz}{0}.
> $$
>
> **Steps.**
>
> 1. From $dz/0$, obtain $z=c_1$.
> 2. From $dx/y=dy/x$, get $x\,dx=y\,dy$, hence $x^2-y^2=c_2$.
> 3. The solution is $\Phi(z,x^2-y^2)=0$, equivalently $z=f(x^2-y^2)$.
>
> **Answer.** $z=f(x^2-y^2)$ for an arbitrary differentiable function $f$.
>
> **Check.** $z_x=2xf'(x^2-y^2)$ and $z_y=-2yf'(x^2-y^2)$, so $yz_x+xz_y=2xyf'-2xyf'=0$.

> [!example] Clairaut nonlinear integral {#ex:clairaut-nonlinear-integral}
> **Problem.** Solve the Clairaut-type equation $z=px+qy+p^2+q^2$.
>
> **Setup.** In the standard form $z=px+qy+f(p,q)$, take $p=a$ and $q=b$ constants.
>
> **Steps.**
>
> 1. Substitute $p=a$, $q=b$ to get $z=ax+by+a^2+b^2$.
> 2. Differentiate: $z_x=a$ and $z_y=b$, so the assumed $p,q$ match.
> 3. For the singular envelope, set $\partial z/\partial a=x+2a=0$ and $\partial z/\partial b=y+2b=0$.
> 4. Thus $a=-x/2$, $b=-y/2$, giving $z=-(x^2+y^2)/4$.
>
> **Answer.** Complete integral: $z=ax+by+a^2+b^2$. Singular integral: $z=-(x^2+y^2)/4$.
>
> **Check.** For the complete integral, $p=a$, $q=b$, so the equation is an identity. For the envelope, $p=-x/2$, $q=-y/2$, and $px+qy+p^2+q^2=-(x^2+y^2)/4=z$.

## Working Method

1. Classify the equation: linear Lagrange form, standard nonlinear form, or a general $F(x,y,z,p,q)=0$.
2. For $Pp+Qq=R$, write $dx/P=dy/Q=dz/R$ before integrating anything.
3. Find two independent first integrals and verify independence.
4. Build $\Phi(U,V)=0$ or an explicit $z=f(\cdot)$ form.
5. Differentiate the answer and substitute into the original PDE.

## Common Failure Mode

The common failure is finding only one first integral and calling it a solution. A first-order equation for a surface needs a one-parameter family of characteristic curves, so the implicit solution requires two independent invariants.

## Replies

To the first objection: the characteristic ODE system is derived from a surface condition, so the PDE data still matters. To the second: the auxiliary equations are not decoration; they encode the tangent direction. To the third: guessing may work for special examples, but Charpit or a standard nonlinear form is the reliable method.

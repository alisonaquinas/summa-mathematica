---
title: First Order Pdes
status: tested
sources:
  - partial-differential-equations-repo-derived §1
kg_deps:
  def:first-order-pde: []
  def:first-order-classification:
    - def:first-order-pde
  def:cauchy-data-curve:
    - def:first-order-pde
  def:characteristic-curve:
    - def:first-order-pde
  def:lagrange-auxiliary-equations:
    - def:first-order-pde
  def:nonlinear-integrals:
    - def:first-order-pde
  def:first-order-standard-forms:
    - def:nonlinear-integrals
  thm:lagrange-characteristic-solution-test:
    - def:lagrange-auxiliary-equations
  thm:charpit-equations:
    - def:nonlinear-integrals
  ex:lagrange-two-integrals:
    - thm:lagrange-characteristic-solution-test
  ex:clairaut-nonlinear-integral:
    - thm:charpit-equations
  ex:cauchy-curve-characteristics:
    - def:cauchy-data-curve
  ex:charpit-computation:
    - thm:charpit-equations
exports:
  - def:first-order-pde
  - def:first-order-classification
  - def:cauchy-data-curve
  - def:characteristic-curve
  - def:lagrange-auxiliary-equations
  - thm:lagrange-characteristic-solution-test
  - def:nonlinear-integrals
  - def:first-order-standard-forms
  - thm:charpit-equations
  - ex:lagrange-two-integrals
  - ex:clairaut-nonlinear-integral
  - ex:cauchy-curve-characteristics
  - ex:charpit-computation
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

> [!def] First-order classification {#def:first-order-classification}
> Classification starts before solving. The order is the highest derivative present. The degree is the power of the highest derivative only when the equation is polynomial in derivatives. A first-order equation is linear if $p,q,z$ appear linearly with coefficients depending only on $x,y$; it is quasilinear if it is linear in $p,q$ but the coefficients may depend on $z$; it is nonlinear if the derivative dependence itself is nonlinear.
>
> | Equation | Classification | First route |
> | --- | --- | --- |
> | $y p+x q=0$ | linear homogeneous | Lagrange characteristics |
> | $z p+x q=y$ | quasilinear | Lagrange characteristics in $(x,y,z)$ |
> | $p^2+q^2=1$ | nonlinear | complete integral or Charpit |
> | $z=px+qy+p^2+q^2$ | nonlinear Clairaut type | parameter complete integral |

> [!def] Cauchy data through a curve {#def:cauchy-data-curve}
> A first-order Cauchy problem prescribes an initial curve on the integral surface, for example
> $$
> x=x_0(r),\qquad y=y_0(r),\qquad z=z_0(r).
> $$
> The characteristic ODEs then propagate this curve in a second parameter $s$. The data are usable only where the initial curve is noncharacteristic, meaning the characteristic direction is not tangent to the data curve in the projection.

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

> [!def] Standard nonlinear first-order forms {#def:first-order-standard-forms}
> Before using full Charpit equations, check standard forms.
>
> | Form | Teaching move |
> | --- | --- |
> | $F(p,q)=0$ | seek planes $z=ax+by+c$ with $F(a,b)=0$ |
> | $z=px+qy+f(p,q)$ | Clairaut complete integral and envelope |
> | $F(x,p,q)=0$ or $F(y,p,q)=0$ | reduce by treating missing variables as parameters |
> | general $F(x,y,z,p,q)=0$ | use Charpit compatibility equations |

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

> [!example] Cauchy curve by characteristics {#ex:cauchy-curve-characteristics}
> **Problem.** Solve $z_x+z_y=0$ with Cauchy data $z(r,0)=r^2$.
>
> **Setup.** The initial curve is $(x,y,z)=(r,0,r^2)$. The characteristic system is
> $$
> \frac{dx}{ds}=1,\qquad \frac{dy}{ds}=1,\qquad \frac{dz}{ds}=0.
> $$
>
> **Steps.**
>
> 1. Propagate the data: $x=r+s$, $y=s$, and $z=r^2$.
> 2. Eliminate parameters: $s=y$ and $r=x-y$.
> 3. Substitute into $z=r^2$.
>
> **Answer.** $z=(x-y)^2$.
>
> **Check.** $z_x=2(x-y)$ and $z_y=-2(x-y)$, so $z_x+z_y=0$. Also $z(r,0)=r^2$.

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

> [!example] Charpit computation {#ex:charpit-computation}
> **Problem.** Find a complete integral for $F=pq-1=0$.
>
> **Setup.** Here $F_p=q$, $F_q=p$, and $F_x=F_y=F_z=0$. Charpit gives
> $$
> \frac{dx}{q}=\frac{dy}{p}=\frac{dz}{2pq}
> =\frac{-dp}{0}=\frac{-dq}{0}.
> $$
>
> **Steps.**
>
> 1. Since $dp=dq=0$, take $p=a$ and $q=b$ along a characteristic.
> 2. The constraint $pq=1$ gives $ab=1$, so $b=1/a$.
> 3. Integrate $z_x=a$ and $z_y=1/a$ to get $z=ax+y/a+c$.
>
> **Answer.** $z=ax+y/a+c$, with parameters $a\ne0$ and $c$.
>
> **Check.** $p=a$ and $q=1/a$, so $pq=1$. This is a complete integral because two independent parameters remain.

## Working Method

1. Classify the equation: linear, quasilinear, standard nonlinear form, or general $F(x,y,z,p,q)=0$.
2. If Cauchy data are given, parameterize the initial curve and check that it is not characteristic.
3. For $Pp+Qq=R$, write $dx/P=dy/Q=dz/R$ before integrating anything.
4. Find two independent first integrals or propagate the initial curve by the characteristic system.
5. For nonlinear equations, check standard forms before using full Charpit.
6. Differentiate the answer and substitute into the original PDE.

## Common Failure Mode

The common failure is finding only one first integral and calling it a solution. A first-order equation for a surface needs a one-parameter family of characteristic curves, so the implicit solution requires two independent invariants.

## Replies

To the first objection: the characteristic ODE system is derived from a surface condition, so the PDE data still matters. To the second: the auxiliary equations are not decoration; they encode the tangent direction. To the third: guessing may work for special examples, but Charpit or a standard nonlinear form is the reliable method.

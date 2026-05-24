---
title: Laplace Equation
status: tested
sources:
  - partial-differential-equations-repo-derived §4
kg_deps:
  def:partial-differential-equations-laplace-equation: []
  thm:partial-differential-equations-laplace-equation-test:
    - def:partial-differential-equations-laplace-equation
  ex:laplace-rectangle:
    - thm:partial-differential-equations-laplace-equation-test
  ex:laplace-maximum-principle:
    - def:partial-differential-equations-laplace-equation
exports:
  - def:partial-differential-equations-laplace-equation
  - thm:partial-differential-equations-laplace-equation-test
  - ex:laplace-rectangle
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

> [!thm] Laplace equation solution test {#thm:partial-differential-equations-laplace-equation-test}
> If $u$ is harmonic on a bounded connected domain and continuous on the closure, then its maximum and minimum occur on the boundary. Therefore a Dirichlet problem has at most one solution.
> [!proof]
> For the maximum principle, apply the standard perturbation $u_\epsilon=u+\epsilon |x|^2$ and let $\epsilon\downarrow0$. For uniqueness, if $u$ and $v$ solve the same Dirichlet problem, then $w=u-v$ is harmonic and has zero boundary values. The maximum principle gives $w\le0$ and $-w\le0$, so $w=0$.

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

## Working Method

1. Identify Dirichlet, Neumann, or mixed boundary data.
2. Choose coordinates matching the domain.
3. Separate variables and let boundary conditions choose eigenfunctions.
4. Expand the nonzero boundary data in the chosen basis.
5. Verify harmonicity and boundary data, then use a uniqueness principle.

## Common Failure Mode

The common failure is solving the PDE but not all boundary sides. A harmonic expression that misses one side of the boundary is not a solution of the boundary-value problem.

## Replies

To the first objection: no time variable does not mean no structure; elliptic problems are boundary controlled. To the second: separated factors must satisfy the correct side conditions. To the third: uniqueness comes from the maximum principle or an energy argument, not from visual plausibility.

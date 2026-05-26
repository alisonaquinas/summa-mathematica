---
title: Sobolev Methods
status: tested
sources:
  - partial-differential-equations-repo-derived §6
kg_deps:
  def:partial-differential-equations-sobolev-methods: []
  def:sobolev-trace-boundary-space:
    - def:partial-differential-equations-sobolev-methods
  def:sobolev-dual-functional:
    - def:partial-differential-equations-sobolev-methods
  thm:partial-differential-equations-sobolev-methods-test:
    - def:partial-differential-equations-sobolev-methods
    - def:sobolev-trace-boundary-space
  thm:sobolev-embedding-use-test:
    - def:partial-differential-equations-sobolev-methods
  ex:sobolev-weak-derivative:
    - def:partial-differential-equations-sobolev-methods
  ex:lax-milgram-poisson:
    - thm:partial-differential-equations-sobolev-methods-test
  ex:sobolev-trace-choice:
    - def:sobolev-trace-boundary-space
  ex:sobolev-dual-load:
    - def:sobolev-dual-functional
exports:
  - def:partial-differential-equations-sobolev-methods
  - def:sobolev-trace-boundary-space
  - def:sobolev-dual-functional
  - thm:partial-differential-equations-sobolev-methods-test
  - thm:sobolev-embedding-use-test
  - ex:sobolev-weak-derivative
  - ex:lax-milgram-poisson
  - ex:sobolev-trace-choice
  - ex:sobolev-dual-load
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

Why do Sobolev spaces provide the right setting for weak PDE methods?

## Objections

One objection says Sobolev spaces are just notation for differentiability. Another says traces and embeddings are technical extras. A third says Lax-Milgram can be invoked without checking estimates.

## On The Contrary

Weak formulations require spaces where derivatives, boundary values, and energy estimates all have precise meanings. Sobolev spaces provide those meanings.

## Main Answer

> [!def] Sobolev methods {#def:partial-differential-equations-sobolev-methods}
> The Sobolev space $W^{k,p}(\Omega)$ consists of functions whose weak derivatives up to order $k$ lie in $L^p(\Omega)$. The Hilbert case $H^k=W^{k,2}$ is central for energy methods, and $H_0^1(\Omega)$ is the closure of compactly supported smooth functions in the $H^1$ norm.

> [!def] Trace and boundary space {#def:sobolev-trace-boundary-space}
> On a sufficiently regular bounded domain, a trace operator assigns a boundary value to an $H^1(\Omega)$ function even when the function is not classically continuous up to the boundary. The space $H_0^1(\Omega)$ is the weak Dirichlet space: it is the subspace with zero trace, not the space of functions that happen to vanish pointwise in a classical sense.

> [!def] Dual load {#def:sobolev-dual-functional}
> A weak right-hand side for a second-order Dirichlet problem is naturally an element of $H^{-1}(\Omega)=(H_0^1(\Omega))^\ast$. An $L^2$ function gives one example by $F(v)=\int_\Omega fv\,dx$, but boundary fluxes, rough forces, and distributional terms may require the larger dual space.

> [!thm] Sobolev methods test {#thm:partial-differential-equations-sobolev-methods-test}
> For the bilinear form $a(u,v)=\int_\Omega \nabla u\cdot\nabla v\,dx$ on $H_0^1(\Omega)$, the Poincare inequality makes $a$ coercive. Thus Lax-Milgram gives a unique weak solution of $-\Delta u=f$ for every bounded linear functional $f$ on $H_0^1(\Omega)$.
> [!proof]
> Boundedness follows from Cauchy-Schwarz: $|a(u,v)|\le \|u\|_{H^1}\|v\|_{H^1}$. Poincare gives $\|u\|_{H^1}\le C\|\nabla u\|_{L^2}$ on $H_0^1$, so $a(u,u)=\|\nabla u\|_2^2\ge c\|u\|_{H^1}^2$. Lax-Milgram applies.

> [!thm] Sobolev estimate checklist {#thm:sobolev-embedding-use-test}
> A Sobolev argument is complete only after the needed estimate is named with its hypotheses: Poincare needs a boundary or mean-zero normalization, trace theorems need domain regularity, and embeddings depend on dimension, differentiability order, and exponent.
> [!proof]
> Each statement converts one kind of control into another. Poincare converts gradient control into full $H^1$ control on $H_0^1$. Trace converts an interior norm into a boundary norm on regular domains. Embedding converts weak derivative information into an integrability or continuity conclusion only in allowed exponent ranges. Without the estimate, the claimed operation is not justified in the weak space.

> [!example] Weak derivative {#ex:sobolev-weak-derivative}
> **Problem.** Show that $u(x)=|x|$ on $(-1,1)$ has weak derivative $\operatorname{sgn}(x)$.
>
> **Setup.** Test against $\varphi\in C_c^\infty(-1,1)$.
>
> **Steps.**
>
> 1. Split the integral at $0$: $\int |x|\varphi'(x)\,dx=\int_{-1}^0(-x)\varphi' dx+\int_0^1x\varphi' dx$.
> 2. Integrate each piece by parts.
> 3. Compact support removes endpoint terms, and the two terms at $0$ cancel.
>
> **Answer.** $-\int |x|\varphi' dx=\int \operatorname{sgn}(x)\varphi(x)\,dx$.
>
> **Check.** The derivative belongs to $L^2(-1,1)$, so $|x|\in H^1(-1,1)$ though it is not classically $C^1$.

> [!example] Lax-Milgram Poisson setup {#ex:lax-milgram-poisson}
> **Problem.** Set up existence for $-u''=f$ on $(0,1)$ with $u(0)=u(1)=0$ and $f\in L^2(0,1)$.
>
> **Setup.** Work in $V=H_0^1(0,1)$ with $a(u,v)=\int_0^1u'v'\,dx$ and $F(v)=\int_0^1fv\,dx$.
>
> **Steps.**
>
> 1. $a$ is bounded by Cauchy-Schwarz.
> 2. Poincare gives coercivity on $H_0^1$.
> 3. $F$ is bounded because $|F(v)|\le\|f\|_2\|v\|_2\le C\|f\|_2\|v\|_{H^1}$.
>
> **Answer.** Lax-Milgram gives a unique $u\in H_0^1(0,1)$ satisfying $\int u'v'=\int fv$ for all $v$.
>
> **Check.** The proof does not assume a classical second derivative.

> [!example] Trace decides the boundary space {#ex:sobolev-trace-choice}
> **Problem.** Decide whether $V=H^1(0,1)$ or $V=H_0^1(0,1)$ is the right test space for $-u''=f$, $u(0)=u(1)=0$.
>
> **Setup.** Zero Dirichlet data are boundary data, so ask which space encodes the boundary condition.
>
> **Steps.**
>
> 1. $H^1(0,1)$ allows constants and does not force endpoint values to vanish.
> 2. The trace map is meaningful in one dimension, so endpoint values are controlled weakly.
> 3. $H_0^1(0,1)$ is exactly the closure of compactly supported smooth functions and has zero trace.
>
> **Answer.** Use $V=H_0^1(0,1)$ for zero Dirichlet data.
>
> **Check.** If $V=H^1(0,1)$ were used, constants would make the gradient form noncoercive and the boundary condition would be absent.

> [!example] Dual load estimate {#ex:sobolev-dual-load}
> **Problem.** Show that $F(v)=\int_0^1 x v(x)\,dx$ is a bounded functional on $H_0^1(0,1)$.
>
> **Setup.** A Lax-Milgram right-hand side must lie in the dual of the chosen test space.
>
> **Steps.**
>
> 1. Use Cauchy-Schwarz: $|F(v)|\le \|x\|_{L^2(0,1)}\|v\|_{L^2(0,1)}$.
> 2. Use Poincare: $\|v\|_{L^2}\le C\|v'\|_{L^2}$ on $H_0^1$.
> 3. Bound $\|v'\|_{L^2}$ by $\|v\|_{H^1}$.
>
> **Answer.** $|F(v)|\le C\|x\|_2\|v\|_{H^1}$, so $F\in H^{-1}(0,1)$.
>
> **Check.** The estimate uses the same boundary-space fact that made the bilinear form coercive.

## Working Method

1. Identify the energy norm forced by the PDE.
2. Choose the boundary space: trace-zero $H_0^1$ for homogeneous Dirichlet data, an affine trace class for nonzero Dirichlet data, or $H^1$ with natural boundary terms for Neumann data.
3. State the domain assumptions that allow the trace, Poincare, or embedding theorem being used.
4. Check boundedness of the bilinear form.
5. Check coercivity, often by Poincare, ellipticity, or adding a positive zero-order term.
6. Check that the right-hand side is a bounded functional on the same test space.

## Common Failure Mode

The common failure is writing $W^{k,p}$ as a label without proving that the needed trace, embedding, or coercivity estimate applies. The space is useful only with the estimate attached.

## Replies

To the first objection: weak derivatives are defined by testing, not by pointwise differentiability. To the second: traces carry boundary data into the weak setting. To the third: Lax-Milgram is an estimate checklist, not an incantation.

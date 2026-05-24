---
title: Sobolev Methods
status: tested
sources:
  - partial-differential-equations-repo-derived §6
kg_deps:
  def:partial-differential-equations-sobolev-methods: []
  thm:partial-differential-equations-sobolev-methods-test:
    - def:partial-differential-equations-sobolev-methods
  ex:sobolev-weak-derivative:
    - def:partial-differential-equations-sobolev-methods
  ex:lax-milgram-poisson:
    - thm:partial-differential-equations-sobolev-methods-test
exports:
  - def:partial-differential-equations-sobolev-methods
  - thm:partial-differential-equations-sobolev-methods-test
  - ex:sobolev-weak-derivative
  - ex:lax-milgram-poisson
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

> [!thm] Sobolev methods test {#thm:partial-differential-equations-sobolev-methods-test}
> For the bilinear form $a(u,v)=\int_\Omega \nabla u\cdot\nabla v\,dx$ on $H_0^1(\Omega)$, the Poincare inequality makes $a$ coercive. Thus Lax-Milgram gives a unique weak solution of $-\Delta u=f$ for every bounded linear functional $f$ on $H_0^1(\Omega)$.
> [!proof]
> Boundedness follows from Cauchy-Schwarz: $|a(u,v)|\le \|u\|_{H^1}\|v\|_{H^1}$. Poincare gives $\|u\|_{H^1}\le C\|\nabla u\|_{L^2}$ on $H_0^1$, so $a(u,u)=\|\nabla u\|_2^2\ge c\|u\|_{H^1}^2$. Lax-Milgram applies.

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

## Working Method

1. Identify the energy norm forced by the PDE.
2. Choose the boundary space, usually $H_0^1$ for zero Dirichlet data.
3. Check boundedness of the bilinear form.
4. Check coercivity, often by Poincare or ellipticity.
5. Check that the right-hand side is a bounded functional.

## Common Failure Mode

The common failure is writing $W^{k,p}$ as a label without proving that the needed trace, embedding, or coercivity estimate applies. The space is useful only with the estimate attached.

## Replies

To the first objection: weak derivatives are defined by testing, not by pointwise differentiability. To the second: traces carry boundary data into the weak setting. To the third: Lax-Milgram is an estimate checklist, not an incantation.

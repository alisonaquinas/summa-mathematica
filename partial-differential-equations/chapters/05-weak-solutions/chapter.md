---
title: Weak Solutions
status: tested
sources:
  - partial-differential-equations-repo-derived §5
kg_deps:
  def:partial-differential-equations-weak-solutions: []
  thm:partial-differential-equations-weak-solutions-test:
    - def:partial-differential-equations-weak-solutions
  ex:weak-poisson:
    - thm:partial-differential-equations-weak-solutions-test
  ex:weak-transport-jump:
    - def:partial-differential-equations-weak-solutions
  ex:weak-natural-boundary:
    - thm:partial-differential-equations-weak-solutions-test
exports:
  - def:partial-differential-equations-weak-solutions
  - thm:partial-differential-equations-weak-solutions-test
  - ex:weak-poisson
  - ex:weak-transport-jump
  - ex:weak-natural-boundary
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

What does it mean to solve a PDE when the classical derivatives may not exist?

## Objections

One objection says a weak solution is only an approximate solution. Another says integration by parts is a trick that hides boundary conditions. A third says every discontinuous formula should count once test functions are introduced.

## On The Contrary

A weak solution satisfies an exact identity against all test functions. The derivatives are moved onto smooth test functions, but the original PDE still controls the solution.

## Main Answer

> [!def] Weak solution {#def:partial-differential-equations-weak-solutions}
> A weak solution is a function that satisfies the integrated form of a PDE against every allowed test function. For the Dirichlet Poisson problem
> $$
> -\Delta u=f\quad\text{in }\Omega,\qquad u=0\quad\text{on }\partial\Omega,
> $$
> the weak form is: find $u\in H_0^1(\Omega)$ such that
> $$
> \int_\Omega \nabla u\cdot\nabla v\,dx=\int_\Omega f v\,dx
> \quad\text{for every }v\in H_0^1(\Omega).
> $$
> The motivation is not to weaken the equation's truth. It is to move derivatives from a possibly rough unknown onto smooth tests, expose boundary work, and obtain an identity stable under limits of approximate solutions.

> [!thm] Weak solution test {#thm:partial-differential-equations-weak-solutions-test}
> Every smooth classical solution of the Dirichlet Poisson problem is a weak solution, and every sufficiently smooth weak solution with continuous boundary trace is classical.
> [!proof]
> Multiply $-\Delta u=f$ by a test function $v$ and integrate over $\Omega$. Green's identity gives
> $$
> \int_\Omega -(\Delta u)v\,dx
> =\int_\Omega \nabla u\cdot\nabla v\,dx-\int_{\partial\Omega}v\,\partial_nu\,dS.
> $$
> Since $v=0$ on the boundary for $H_0^1$ tests, the boundary term vanishes. The reverse direction follows by undoing the distributional identity when the derivatives are classical.

> [!example] Weak Poisson derivation {#ex:weak-poisson}
> **Problem.** Derive the weak form of $-u''=f$ on $(0,1)$ with $u(0)=u(1)=0$.
>
> **Setup.** Test against $v\in H_0^1(0,1)$.
>
> **Steps.**
>
> 1. Multiply by $v$ and integrate: $\int_0^1 -u''v\,dx=\int_0^1 fv\,dx$.
> 2. Integrate by parts once: $\int_0^1 u'v'\,dx- [u'v]_0^1=\int_0^1 fv\,dx$.
> 3. Since $v(0)=v(1)=0$, the boundary term is zero.
>
> **Answer.** Find $u\in H_0^1(0,1)$ with $\int_0^1 u'v'\,dx=\int_0^1 fv\,dx$ for all $v\in H_0^1(0,1)$.
>
> **Check.** The formula only requires first weak derivatives of $u$.

> [!example] Weak transport jump {#ex:weak-transport-jump}
> **Problem.** For $u_t+a u_x=0$, explain why a jump moving with speed $a$ is distributionally valid.
>
> **Setup.** Let $u(x,t)=H(x-at)$, where $H$ is the Heaviside step.
>
> **Steps.**
>
> 1. In distributions, $u_x=\delta(x-at)$.
> 2. Also $u_t=-a\delta(x-at)$.
> 3. Therefore $u_t+a u_x=0$.
>
> **Answer.** The jump is a weak solution because the delta terms cancel.
>
> **Check.** If the jump moved with any speed other than $a$, the cancellation would fail.

> [!example] Natural boundary term {#ex:weak-natural-boundary}
> **Problem.** Derive the weak form of $-u''=f$ on $(0,1)$ with $u(0)=0$ and $u'(1)=h$.
>
> **Setup.** Use test functions with $v(0)=0$ but do not force $v(1)=0$.
>
> **Steps.**
>
> 1. Multiply and integrate: $\int_0^1 -u''v\,dx=\int_0^1 fv\,dx$.
> 2. Integrate by parts: $\int_0^1 u'v'\,dx-[u'v]_0^1=\int_0^1 fv\,dx$.
> 3. Since $v(0)=0$, the left boundary term vanishes. At $x=1$, $-[u'v]_0^1=-h v(1)$.
>
> **Answer.** Find $u$ with $u(0)=0$ such that
> $$
> \int_0^1 u'v'\,dx=\int_0^1 fv\,dx+h v(1)
> $$
> for every test $v$ with $v(0)=0$.
>
> **Check.** The Neumann value appears naturally because the test space does not kill the endpoint $x=1$.

## Working Method

1. Choose the test-function class and encode boundary conditions.
2. Multiply the PDE by a test function.
3. Integrate by parts until derivatives fall on the test function.
4. Keep boundary terms when the test space does not kill them.
5. State the function space in which the identity must hold.

## Common Failure Mode

The common failure is dropping boundary terms without explaining why. Dirichlet test functions, natural Neumann conditions, and compact support remove different boundary terms for different reasons.

## Replies

To the first objection: weak does not mean approximate; it means exact in an integrated or distributional sense. To the second: integration by parts is where boundary conditions enter. To the third: discontinuities still have to satisfy the tested identity.

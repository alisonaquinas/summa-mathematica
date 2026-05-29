---
title: Distributions
status: tested
sources:
  - partial-differential-equations-repo-derived §8
kg_deps:
  def:partial-differential-equations-distributions: []
  thm:partial-differential-equations-distributions-test:
    - def:partial-differential-equations-distributions
  ex:distribution-heaviside:
    - thm:partial-differential-equations-distributions-test
  ex:distribution-delta-source:
    - def:partial-differential-equations-distributions
  ex:distribution-test-function-practice:
    - thm:partial-differential-equations-distributions-test
exports:
  - def:partial-differential-equations-distributions
  - thm:partial-differential-equations-distributions-test
  - ex:distribution-heaviside
  - ex:distribution-delta-source
  - ex:distribution-test-function-practice
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do distributions make point sources, jumps, and weak derivatives mathematically precise?

## Objections

One objection says the delta function is an ordinary function with an infinite spike. Another says distributional derivatives are formal symbols. A third says distributions remove the need to verify PDE identities.

## On The Contrary

Distributions are linear functionals on test functions. Their derivative rule is exact and is defined by integration by parts.

## Main Answer

> [!def] Distribution {#def:partial-differential-equations-distributions}
> A distribution $T$ on an open set $\Omega$ is a continuous linear functional on $C_c^\infty(\Omega)$. Its action on a test function is written $\langle T,\varphi\rangle$. A locally integrable function $f$ defines the distribution $\langle f,\varphi\rangle=\int_\Omega f\varphi$.

> [!thm] Distribution derivative test {#thm:partial-differential-equations-distributions-test}
> The derivative of a distribution is defined by
> $$
> \langle \partial_iT,\varphi\rangle=-\langle T,\partial_i\varphi\rangle.
> $$
> This agrees with classical derivatives when the function is smooth and also defines derivatives of nonsmooth objects.
> [!proof]
> If $T=f$ and $f$ is smooth, integration by parts gives $\int(\partial_if)\varphi=-\int f\partial_i\varphi$ because $\varphi$ has compact support. The right side still makes sense for every distribution, so it becomes the definition.

> [!example] Heaviside derivative {#ex:distribution-heaviside}
> **Problem.** Show that $H'=\delta_0$ in distributions on $\mathbb R$.
>
> **Setup.** Let $H(x)=0$ for $x<0$ and $H(x)=1$ for $x>0$.
>
> **Steps.**
>
> 1. For a test function $\varphi$, $\langle H',\varphi\rangle=-\langle H,\varphi'\rangle$.
> 2. Compute $-\int_0^\infty \varphi'(x)\,dx$.
> 3. Compact support gives $\varphi(\infty)=0$.
>
> **Answer.** $\langle H',\varphi\rangle=\varphi(0)=\langle\delta_0,\varphi\rangle$.
>
> **Check.** The equality is an equality of actions on all test functions.

> [!example] Delta source for Poisson {#ex:distribution-delta-source}
> **Problem.** Interpret $-\Delta \Gamma=\delta_0$ for $\Gamma(x)=1/(4\pi|x|)$ in $\mathbb R^3$.
>
> **Setup.** $\Gamma$ is harmonic away from $0$, so the source is concentrated at the origin.
>
> **Steps.**
>
> 1. Test against $\varphi\in C_c^\infty(\mathbb R^3)$.
> 2. Integrate over $\mathbb R^3\setminus B_\epsilon(0)$.
> 3. The bulk term vanishes away from $0$ and the small-sphere flux tends to $\varphi(0)$.
>
> **Answer.** $-\Delta\Gamma$ acts as $\varphi\mapsto\varphi(0)$, hence is $\delta_0$.
>
> **Check.** The singularity is not ignored; it is exactly the source.

> [!example] Test-function derivative practice {#ex:distribution-test-function-practice}
> **Problem.** Compute the distributional derivative of $u(x)=x_+=\max(x,0)$.
>
> **Setup.** Test against $\varphi\in C_c^\infty(\mathbb R)$.
>
> **Steps.**
>
> 1. Use $\langle u',\varphi\rangle=-\int_0^\infty x\varphi'(x)\,dx$.
> 2. Integrate by parts on $(0,\infty)$.
> 3. Compact support removes the endpoint at infinity, and the factor $x$ removes the endpoint at $0$.
>
> **Answer.** $\langle u',\varphi\rangle=\int_0^\infty\varphi(x)\,dx$, so $u'=H$ as a distribution.
>
> **Check.** Differentiating once more gives $u''=\delta_0$, because $H'=\delta_0$.

## Working Method

1. Replace pointwise claims by actions on test functions.
2. Use the derivative rule to move derivatives onto tests.
3. Track compact support and boundary terms.
4. Identify deltas by evaluation of test functions.
5. Convert the distributional identity back to a weak PDE statement when needed.

## Common Failure Mode

The common failure is treating $\delta$ like an ordinary function. It is not evaluated pointwise; it acts by $\langle\delta_a,\varphi\rangle=\varphi(a)$.

## Replies

To the first objection: the delta is a distribution, not a function. To the second: the derivative rule is integration by parts made into a definition. To the third: every distributional PDE still has to hold against all test functions.

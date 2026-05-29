---
title: Multiplicative Functions
status: tested
sources:
  - number-theory-repo-derived §1
kg_deps:
  def:number-theory-multiplicative-functions: []
  def:number-theory-dirichlet-convolution:
    - def:number-theory-multiplicative-functions
  thm:number-theory-multiplicative-functions-test:
    - def:number-theory-multiplicative-functions
  thm:number-theory-euler-product-route:
    - def:number-theory-dirichlet-convolution
exports:
  - def:number-theory-multiplicative-functions
  - def:number-theory-dirichlet-convolution
  - thm:number-theory-multiplicative-functions-test
  - thm:number-theory-euler-product-route
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do arithmetic functions reduce divisor sums to prime-power data?

## Objections

One objection says computation is enough and definitions can wait. Another says examples can replace theorem statements. A third says edge cases belong outside the first pass.

## On The Contrary

Multiplicativity applies to coprime inputs; it is not the same as complete multiplicativity.

## Main Answer

> [!def] Number Theory Multiplicative Functions {#def:number-theory-multiplicative-functions}
> An arithmetic function is a function on positive integers. It is multiplicative if `f(1)=1` and `f(mn)=f(m)f(n)` whenever `gcd(m,n)=1`. Dirichlet convolution is `(f*g)(n)=sum_{d|n} f(d)g(n/d)`.

> [!def] Dirichlet Convolution Identity {#def:number-theory-dirichlet-convolution}
> The convolution identity is `epsilon(1)=1` and `epsilon(n)=0` for `n>1`. The constant-one function is written `1(n)=1`; the Mobius function satisfies `mu*1=epsilon`.

> [!thm] Number Theory Multiplicative Functions Test {#thm:number-theory-multiplicative-functions-test}
> Convolution preserves multiplicativity. If `F(n)=sum_{d|n} f(d)`, then `f(n)=sum_{d|n} mu(d)F(n/d)`.
> [!proof]
> For coprime `m,n`, every divisor of `mn` splits uniquely as a divisor of `m` times a divisor of `n`, so the convolution sum factors. Mobius inversion follows from `mu*1=epsilon`.

> [!thm] Euler Product Route {#thm:number-theory-euler-product-route}
> If `f` is multiplicative and the Dirichlet series `sum f(n)n^{-s}` is absolutely convergent, then it factors as `product_p sum_{a>=0} f(p^a)p^{-as}`.
> [!proof]
> Absolute convergence permits rearrangement. Unique factorization gives exactly one choice of prime-power exponent for each integer `n`, so multiplying the local prime-power sums recreates the original series.

Core examples: `phi(n)` counts units modulo `n`; `mu(n)` is zero when a square prime divides `n`, otherwise `(-1)^r`; `tau(n)` counts divisors; `sigma(n)` sums divisors. For `n=product p^a`, use `tau(n)=product(a+1)`, `sigma(n)=product(1+p+...+p^a)`, and `phi(n)=n product_{p|n}(1-1/p)`.

> [!example] Routine computation {#ex:04-multiplicative-functions-routine}
> **Problem.** Compute `phi`, `mu`, `tau`, and `sigma` for `72`.
>
> **Setup.** Factor first: `72=2^3*3^2`.
>
> **Steps.**
>
> 1. `phi(72)=72*(1/2)*(2/3)=24`.
> 2. `mu(72)=0` because `2^2 | 72`.
> 3. `tau(72)=(3+1)(2+1)=12`.
> 4. `sigma(72)=(1+2+4+8)(1+3+9)=195`.
>
> **Answer.** `phi=24`, `mu=0`, `tau=12`, `sigma=195`.
>
> **Check.** All formulas use prime powers.

> [!example] Diagnostic check {#ex:04-multiplicative-functions-diagnostic}
> **Problem.** Recover `phi(12)` from `sum_{d|n} phi(d)=n`.
>
> **Setup.** Use Mobius inversion.
>
> **Steps.**
>
> 1. `phi(12)=sum_{d|12} mu(d)*(12/d)`.
> 2. Squarefree `d` are `1,2,3,6`.
> 3. `12-6-4+2=4`.
>
> **Answer.** `phi(12)=4`.
>
> **Check.** The units mod `12` are `1,5,7,11`.

> [!example] Convolution table {#ex:04-multiplicative-functions-convolution-table}
> **Problem.** Compute `(mu*1)(18)`.
>
> **Setup.** Sum only over divisors of `18`.
>
> **Steps.**
>
> 1. Divisors are `1,2,3,6,9,18`.
> 2. Since `1(18/d)=1`, the sum is `mu(1)+mu(2)+mu(3)+mu(6)+mu(9)+mu(18)`.
> 3. The values are `1,-1,-1,1,0,0`.
>
> **Answer.** `(mu*1)(18)=0=epsilon(18)`.
>
> **Check.** The square factor in `9` and `18` forces those Mobius terms to vanish.

> [!example] Euler product local factor {#ex:04-multiplicative-functions-euler-product}
> **Problem.** Find the local Euler factor for `sum tau(n)n^{-s}` at a prime `p`.
>
> **Setup.** Use `tau(p^a)=a+1` and write `x=p^{-s}`.
>
> **Steps.**
>
> 1. The local factor is `sum_{a>=0} tau(p^a)x^a`.
> 2. This is `1+2x+3x^2+4x^3+...`.
> 3. Since `1+2x+3x^2+...=(1-x)^{-2}` for `|x|<1`, the local factor is `(1-p^{-s})^{-2}`.
>
> **Answer.** `sum tau(n)n^{-s}` routes to `product_p (1-p^{-s})^{-2}` in the absolutely convergent region.
>
> **Check.** This is a convergence-governed Euler-product route, not a formal license to rearrange divergent sums.

## Working Method

1. Factor `n` and reduce multiplicative functions to prime powers.
2. For convolution, list divisors `d | n` and pair each with `n/d`.
3. For inversion, identify the outer summatory function `F=f*1`, then convolve with `mu`.
4. For Euler products, state the convergence domain before rearranging prime-power factors.

## Common Failure Mode

The common failure is moving a tool to a setting where its hypotheses are false. The repair is to write the object and invariant before computing.

## Replies

To the first objection: computation without definitions hides the legal moves. To the second: examples teach only when tied to a theorem or algorithm. To the third: edge cases are often exactly where the number-theory condition lives.

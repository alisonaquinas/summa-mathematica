---
title: Multiplicative Functions
status: tested
sources:
  - number-theory-repo-derived §1
kg_deps:
  def:number-theory-multiplicative-functions: []
  thm:number-theory-multiplicative-functions-test:
    - def:number-theory-multiplicative-functions
exports:
  - def:number-theory-multiplicative-functions
  - thm:number-theory-multiplicative-functions-test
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

> [!thm] Number Theory Multiplicative Functions Test {#thm:number-theory-multiplicative-functions-test}
> Convolution preserves multiplicativity. If `F(n)=sum_{d|n} f(d)`, then `f(n)=sum_{d|n} mu(d)F(n/d)`.
> [!proof]
> For coprime `m,n`, every divisor of `mn` splits uniquely as a divisor of `m` times a divisor of `n`, so the convolution sum factors. Mobius inversion follows from `mu*1=epsilon`.

Core examples: `phi(n)` counts units modulo `n`; `mu(n)` is zero when a square prime divides `n`, otherwise `(-1)^r`; `tau(n)` counts divisors; `sigma(n)` sums divisors. For `n=product p^a`, use `tau(n)=product(a+1)`, `sigma(n)=product(1+p+...+p^a)`, and `phi(n)=n product_{p|n}(1-1/p)`.

> [!example] Routine computation {ex:04-multiplicative-functions-routine}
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

> [!example] Diagnostic check {ex:04-multiplicative-functions-diagnostic}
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

## Working Method

1. Name the object: integer, residue class, arithmetic function, field, curve, algorithm, protocol, or asymptotic function.
2. State the invariant: divisibility, gcd, prime exponent, valuation, norm, group law, runtime, hardness assumption, or convergence domain.
3. Apply the theorem or algorithm with its hypotheses visible.
4. Verify by substitution, congruence check, norm or valuation check, point membership, runtime bound, or domain check.

## Common Failure Mode

The common failure is moving a tool to a setting where its hypotheses are false. The repair is to write the object and invariant before computing.

## Replies

To the first objection: computation without definitions hides the legal moves. To the second: examples teach only when tied to a theorem or algorithm. To the third: edge cases are often exactly where the number-theory condition lives.

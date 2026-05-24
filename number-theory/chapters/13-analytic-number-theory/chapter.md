---
title: Analytic Number Theory
status: tested
sources:
  - number-theory-repo-derived §1
kg_deps:
  def:number-theory-analytic-number-theory: []
  thm:number-theory-analytic-number-theory-test:
    - def:number-theory-analytic-number-theory
exports:
  - def:number-theory-analytic-number-theory
  - thm:number-theory-analytic-number-theory-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do infinite sums and products reveal prime distribution?

## Objections

One objection says computation is enough and definitions can wait. Another says examples can replace theorem statements. A third says edge cases belong outside the first pass.

## On The Contrary

Analytic number theory must state convergence domains and distinguish theorems from heuristics.

## Main Answer

> [!def] Number Theory Analytic Number Theory {#def:number-theory-analytic-number-theory}
> Analytic number theory studies arithmetic functions using asymptotics, summatory functions, Dirichlet series, zeta functions, Euler products, and L-functions. `A(x) ~ B(x)` means `A(x)/B(x) -> 1`.

> [!thm] Number Theory Analytic Number Theory Test {#thm:number-theory-analytic-number-theory-test}
> For `Re(s)>1`, `zeta(s)=sum_{n>=1} n^{-s}=product_p (1-p^{-s})^{-1}`. The prime number theorem states `pi(x) ~ x/log x`.
> [!proof]
> Absolute convergence permits expansion and rearrangement of the Euler product; unique factorization matches one term to each integer. The prime number theorem requires deeper zero-free information for zeta near `Re(s)=1`.

For a summatory function `S_f(x)=sum_{n<=x} f(n)`, record main term, error term, and proof status.

> [!example] Routine computation {ex:13-analytic-number-theory-routine}
> **Problem.** Compare `pi(100)` with `100/log 100`.
>
> **Setup.** Use the prime-counting function and a rough estimate.
>
> **Steps.**
>
> 1. `pi(100)=25`.
> 2. `100/log 100` is about `21.7`.
>
> **Answer.** The estimate has the right scale but is rough at `100`.
>
> **Check.** PNT is asymptotic.

> [!example] Diagnostic check {ex:13-analytic-number-theory-diagnostic}
> **Problem.** Approximate `zeta(2)` with Euler factors for `2,3,5`.
>
> **Setup.** Use first prime factors.
>
> **Steps.**
>
> 1. Factors are `4/3`, `9/8`, `25/24`.
> 2. Product is `1.5625`.
>
> **Answer.** Partial product is below `zeta(2)`, about `1.645`.
>
> **Check.** Omitted factors are greater than `1`.

## Working Method

1. Name the object: integer, residue class, arithmetic function, field, curve, algorithm, protocol, or asymptotic function.
2. State the invariant: divisibility, gcd, prime exponent, valuation, norm, group law, runtime, hardness assumption, or convergence domain.
3. Apply the theorem or algorithm with its hypotheses visible.
4. Verify by substitution, congruence check, norm or valuation check, point membership, runtime bound, or domain check.

## Common Failure Mode

The common failure is moving a tool to a setting where its hypotheses are false. The repair is to write the object and invariant before computing.

## Replies

To the first objection: computation without definitions hides the legal moves. To the second: examples teach only when tied to a theorem or algorithm. To the third: edge cases are often exactly where the number-theory condition lives.

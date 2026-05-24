---
title: Primes
status: tested
sources:
  - number-theory-repo-derived §1
kg_deps:
  def:number-theory-prime: []
  def:number-theory-composite: []
  def:number-theory-prime-factorization: []
  def:number-theory-prime-counting-function: []
  thm:number-theory-prime-divisor-exists:
    - def:number-theory-prime
  thm:number-theory-infinitely-many-primes:
    - def:number-theory-prime
  thm:number-theory-fundamental-theorem-arithmetic:
    - def:number-theory-prime
  thm:number-theory-gcd-lcm-prime-exponents:
    - def:number-theory-prime
  thm:number-theory-primes-test:
    - def:number-theory-prime
exports:
  - def:number-theory-prime
  - def:number-theory-composite
  - def:number-theory-prime-factorization
  - def:number-theory-prime-counting-function
  - thm:number-theory-prime-divisor-exists
  - thm:number-theory-infinitely-many-primes
  - thm:number-theory-fundamental-theorem-arithmetic
  - thm:number-theory-gcd-lcm-prime-exponents
  - thm:number-theory-primes-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do primes control integer factorization and counting?

## Objections

One objection says computation is enough and definitions can wait. Another says examples can replace theorem statements. A third says edge cases belong outside the first pass.

## On The Contrary

A prime is an integer `p>1` with only positive divisors `1` and `p`; its main teaching job is unique factorization.

## Main Answer

> [!def] Number Theory Prime {#def:number-theory-prime}
> A prime is an integer `p>1` whose only positive divisors are `1` and `p`.

> [!def] Number Theory Composite {#def:number-theory-composite}
> A composite integer is an integer `n>1` that can be written `n=ab` with `1<a<n` and `1<b<n`.

> [!def] Number Theory Prime Factorization {#def:number-theory-prime-factorization}
> A prime factorization writes `n>1` as `n=product p_i^e_i`, with prime `p_i` and positive exponent `e_i`.

> [!def] Number Theory Prime Counting Function {#def:number-theory-prime-counting-function}
> `pi(x)` counts the primes `p <= x`.

> [!thm] Number Theory Prime Divisor Exists {#thm:number-theory-prime-divisor-exists}
> Every integer `n>1` has a prime divisor.
> [!proof]
> If `n` is prime, stop. If `n=ab` is composite, replace `n` by a proper factor greater than `1`. Strict descent stops at a prime.

> [!thm] Number Theory Infinitely Many Primes {#thm:number-theory-infinitely-many-primes}
> There are infinitely many primes.
> [!proof]
> From listed primes `p_1,...,p_k`, form `N=p_1...p_k+1`. No listed prime divides `N`, but `N>1` has a prime divisor.

> [!thm] Number Theory Fundamental Theorem Arithmetic {#thm:number-theory-fundamental-theorem-arithmetic}
> Every integer `n>1` has a prime factorization, unique up to order.
> [!proof]
> Existence follows by splitting composites. For uniqueness, Euclid's lemma matches one prime at a time between two factorizations, then induction finishes.

> [!thm] Number Theory Gcd Lcm Prime Exponents {#thm:number-theory-gcd-lcm-prime-exponents}
> If `a=product p^alpha_p` and `b=product p^beta_p`, then `gcd(a,b)=product p^min(alpha_p,beta_p)` and `lcm(a,b)=product p^max(alpha_p,beta_p)`.
> [!proof]
> Common divisors use exponents no larger than both inputs; common multiples use exponents at least as large as both inputs.

> [!thm] Number Theory Primes Test {#thm:number-theory-primes-test}
> To test `n>1` by trial division, it is enough to test prime divisors `p <= sqrt(n)`.
> [!proof]
> If `n=ab` with `1<a<=b`, then `a^2 <= n`, so `a <= sqrt(n)`.

> [!example] Routine computation {ex:03-primes-routine}
> **Problem.** Factor `1260` and compute gcd/lcm with `882`.
>
> **Setup.** Use prime exponents.
>
> **Steps.**
>
> 1. `1260=2^2*3^2*5*7`.
> 2. `882=2*3^2*7^2`.
> 3. Gcd uses minima: `2*3^2*7=126`.
> 4. Lcm uses maxima: `2^2*3^2*5*7^2=8820`.
>
> **Answer.** `gcd=126`, `lcm=8820`.
>
> **Check.** The product matches `1260*882`.

> [!example] Diagnostic check {ex:03-primes-diagnostic}
> **Problem.** Compute `pi(30)`.
>
> **Setup.** List primes up to `30`; do not count `1`.
>
> **Steps.**
>
> 1. The primes are `2,3,5,7,11,13,17,19,23,29`.
> 2. There are ten.
>
> **Answer.** `pi(30)=10`.
>
> **Check.** `1` is not prime.

## Working Method

1. Name the object: integer, residue class, arithmetic function, field, curve, algorithm, protocol, or asymptotic function.
2. State the invariant: divisibility, gcd, prime exponent, valuation, norm, group law, runtime, hardness assumption, or convergence domain.
3. Apply the theorem or algorithm with its hypotheses visible.
4. Verify by substitution, congruence check, norm or valuation check, point membership, runtime bound, or domain check.

## Common Failure Mode

The common failure is moving a tool to a setting where its hypotheses are false. The repair is to write the object and invariant before computing.

## Replies

To the first objection: computation without definitions hides the legal moves. To the second: examples teach only when tied to a theorem or algorithm. To the third: edge cases are often exactly where the number-theory condition lives.

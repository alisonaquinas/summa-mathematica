---
title: Divisibility
status: tested
sources:
  - number-theory-repo-derived §1
kg_deps:
  def:number-theory-divisibility: []
  def:number-theory-gcd: []
  def:number-theory-lcm: []
  thm:number-theory-divisibility-test:
    - def:number-theory-divisibility
  thm:number-theory-euclidean-algorithm:
    - def:number-theory-divisibility
  thm:number-theory-bezout:
    - def:number-theory-divisibility
  thm:number-theory-euclid-lemma:
    - def:number-theory-divisibility
exports:
  - def:number-theory-divisibility
  - def:number-theory-gcd
  - def:number-theory-lcm
  - thm:number-theory-divisibility-test
  - thm:number-theory-euclidean-algorithm
  - thm:number-theory-bezout
  - thm:number-theory-euclid-lemma
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should divisibility turn an integer question into a controlled computation?

## Objections

One objection says computation is enough and definitions can wait. Another says examples can replace theorem statements. A third says edge cases belong outside the first pass.

## On The Contrary

Divisibility is the relation `a | b`, meaning `b = ak` for an integer `k`; gcd, lcm, and Bezout coefficients are witnesses, not slogans.

## Main Answer

> [!def] Number Theory Divisibility {#def:number-theory-divisibility}
> For integers `a` and `b`, `a | b` means that `b = ak` for some integer `k`. Every nonzero integer divides `0`; only `1` and `-1` are units in `Z`; gcds and lcms are taken positive.

> [!def] Number Theory Gcd {#def:number-theory-gcd}
> For integers `a,b`, not both zero, `gcd(a,b)` is the positive common divisor `d` such that every common divisor of `a` and `b` divides `d`.

> [!def] Number Theory Lcm {#def:number-theory-lcm}
> For nonzero integers `a,b`, `lcm(a,b)` is the positive common multiple `m` such that every common multiple of `a` and `b` is divisible by `m`.

> [!thm] Number Theory Divisibility Test {#thm:number-theory-divisibility-test}
> To prove `a | b`, produce an integer quotient `k` with `b = ak`; to disprove it, show no integer quotient exists.
> [!proof]
> This is exactly the definition. Division with nonzero remainder proves that no integer quotient exists.

> [!thm] Number Theory Euclidean Algorithm {#thm:number-theory-euclidean-algorithm}
> If `a = bq + r`, then `gcd(a,b)=gcd(b,r)`. Iteration gives the gcd as the last nonzero remainder.
> [!proof]
> A common divisor of `a,b` divides `r=a-bq`; a common divisor of `b,r` divides `a=bq+r`. The common divisors are the same.

> [!thm] Number Theory Bezout {#thm:number-theory-bezout}
> For integers `a,b`, not both zero, there are integers `x,y` with `ax+by=gcd(a,b)`.
> [!proof]
> Run Euclid, then substitute remainders backward. Each remainder is an integer linear combination of `a` and `b`.

> [!thm] Number Theory Euclid Lemma {#thm:number-theory-euclid-lemma}
> If `p` is prime, `p | ab`, and `p` does not divide `a`, then `p | b`.
> [!proof]
> Since `gcd(p,a)=1`, Bezout gives `up+va=1`. Multiply by `b`: `ubp+vab=b`. Both terms on the left are divisible by `p`.

For `252` and `198`, Euclid gives `252=1*198+54`, `198=3*54+36`, `54=1*36+18`, `36=2*18`. Thus `gcd(252,198)=18`; back-substitution gives `18=4*252-5*198`, and `lcm(252,198)=252*198/18=2772`.

> [!example] Routine computation {ex:01-divisibility-routine}
> **Problem.** Compute `gcd(391,299)` and Bezout coefficients.
>
> **Setup.** Run Euclid and substitute backward.
>
> **Steps.**
>
> 1. `391=1*299+92`.
> 2. `299=3*92+23`.
> 3. `92=4*23`, so the gcd is `23`.
> 4. `23=299-3*(391-299)=4*299-3*391`.
>
> **Answer.** `gcd(391,299)=23`, with `23=-3*391+4*299`.
>
> **Check.** The linear combination equals the last nonzero remainder.

> [!example] Diagnostic check {ex:01-divisibility-diagnostic}
> **Problem.** Why is `gcd(-18,30)=-6` wrong?
>
> **Setup.** Separate common divisor from positive gcd convention.
>
> **Steps.**
>
> 1. `-6` divides both numbers.
> 2. The gcd is defined as positive.
> 3. The positive associate is `6`.
>
> **Answer.** The gcd is `6`.
>
> **Check.** The sign convention removes unit ambiguity.

## Working Method

1. Name the object: integer, residue class, arithmetic function, field, curve, algorithm, protocol, or asymptotic function.
2. State the invariant: divisibility, gcd, prime exponent, valuation, norm, group law, runtime, hardness assumption, or convergence domain.
3. Apply the theorem or algorithm with its hypotheses visible.
4. Verify by substitution, congruence check, norm or valuation check, point membership, runtime bound, or domain check.

## Common Failure Mode

The common failure is moving a tool to a setting where its hypotheses are false. The repair is to write the object and invariant before computing.

## Replies

To the first objection: computation without definitions hides the legal moves. To the second: examples teach only when tied to a theorem or algorithm. To the third: edge cases are often exactly where the number-theory condition lives.

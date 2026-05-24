---
title: Modular Arithmetic Algorithms
status: tested
sources:
  - number-theory-repo-derived §1
kg_deps:
  def:number-theory-modular-arithmetic-algorithms: []
  thm:number-theory-modular-arithmetic-algorithms-test:
    - def:number-theory-modular-arithmetic-algorithms
exports:
  - def:number-theory-modular-arithmetic-algorithms
  - thm:number-theory-modular-arithmetic-algorithms-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

Which algorithms make modular arithmetic computable at scale?

## Objections

One objection says computation is enough and definitions can wait. Another says examples can replace theorem statements. A third says edge cases belong outside the first pass.

## On The Contrary

Efficient modular arithmetic preserves invariants: gcd, residue, exponent, and runtime.

## Main Answer

> [!def] Number Theory Modular Arithmetic Algorithms {#def:number-theory-modular-arithmetic-algorithms}
> Core algorithms include extended Euclid, modular inverse computation, repeated squaring, constructive CRT, primality testing, factoring methods, and discrete-log algorithms.

> [!thm] Number Theory Modular Arithmetic Algorithms Test {#thm:number-theory-modular-arithmetic-algorithms-test}
> Extended Euclid computes gcd and Bezout coefficients in logarithmic division count; repeated squaring computes `a^e mod n` with `O(log e)` modular multiplications; CRT combines coprime moduli with inverses.
> [!proof]
> Euclid strictly reduces remainders. Binary exponentiation follows exponent bits. CRT basis terms are built to be `1` modulo one modulus and `0` modulo the others.

Modular exponentiation invariant: during square-and-multiply, `result * base^e` remains congruent to the original power.

> [!example] Routine computation {ex:11-modular-arithmetic-algorithms-routine}
> **Problem.** Find `37^{-1} mod 101`.
>
> **Setup.** Use extended Euclid.
>
> **Steps.**
>
> 1. Euclid yields `1=11*101-30*37`.
> 2. Thus `37*(-30) == 1 (mod 101)`.
>
> **Answer.** The inverse is `71`.
>
> **Check.** `37*71 == 1 (mod 101)`.

> [!example] Diagnostic check {ex:11-modular-arithmetic-algorithms-diagnostic}
> **Problem.** Compute `5^117 mod 19` efficiently.
>
> **Setup.** Use repeated squaring and reduce exponent.
>
> **Steps.**
>
> 1. `5^2 == 6`, `5^4 == 17`, `5^8 == 4`.
> 2. `117 == 9 (mod 18)`, so `5^117 == 5^9 == 4*5 == 1`.
>
> **Answer.** `1`.
>
> **Check.** Few multiplications are needed.

## Working Method

1. Name the object: integer, residue class, arithmetic function, field, curve, algorithm, protocol, or asymptotic function.
2. State the invariant: divisibility, gcd, prime exponent, valuation, norm, group law, runtime, hardness assumption, or convergence domain.
3. Apply the theorem or algorithm with its hypotheses visible.
4. Verify by substitution, congruence check, norm or valuation check, point membership, runtime bound, or domain check.

## Common Failure Mode

The common failure is moving a tool to a setting where its hypotheses are false. The repair is to write the object and invariant before computing.

## Replies

To the first objection: computation without definitions hides the legal moves. To the second: examples teach only when tied to a theorem or algorithm. To the third: edge cases are often exactly where the number-theory condition lives.

---
title: Quadratic Reciprocity
status: tested
sources:
  - number-theory-repo-derived §1
kg_deps:
  def:number-theory-quadratic-reciprocity: []
  thm:number-theory-quadratic-reciprocity-test:
    - def:number-theory-quadratic-reciprocity
exports:
  - def:number-theory-quadratic-reciprocity
  - thm:number-theory-quadratic-reciprocity-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How can one decide whether a square root exists modulo an odd prime?

## Objections

One objection says computation is enough and definitions can wait. Another says examples can replace theorem statements. A third says edge cases belong outside the first pass.

## On The Contrary

Quadratic reciprocity is a computation theorem for Legendre symbols, backed by Euler's criterion and supplement laws.

## Main Answer

> [!def] Number Theory Quadratic Reciprocity {#def:number-theory-quadratic-reciprocity}
> For an odd prime `p`, the Legendre symbol `(a|p)` is `0` if `p | a`, `1` if `a` is a nonzero square modulo `p`, and `-1` otherwise. The Jacobi symbol `(a|n)` for odd composite `n` multiplies the Legendre symbols over prime factors.

> [!thm] Number Theory Quadratic Reciprocity Test {#thm:number-theory-quadratic-reciprocity-test}
> For odd primes `p != q`, `(p|q)(q|p)=(-1)^(((p-1)/2)((q-1)/2))`. Also `(-1|p)=(-1)^((p-1)/2)`, `(2|p)=(-1)^((p^2-1)/8)`, and Euler's criterion gives `(a|p) == a^((p-1)/2) (mod p)`.
> [!proof]
> Euler's criterion follows from the cyclic group of nonzero residues modulo `p`. Gauss's lemma proves reciprocity by counting sign changes among least residues of multiples of one prime modulo the other.

A Jacobi value `1` is only a necessary test for composite modulus; it does not guarantee a square root.

> [!example] Routine computation {ex:05-quadratic-reciprocity-routine}
> **Problem.** Decide whether `10` is a square modulo `13`.
>
> **Setup.** List nonzero squares.
>
> **Steps.**
>
> 1. Squares from `1^2` through `6^2` modulo `13` are `1,4,9,3,12,10`.
> 2. `10` appears.
>
> **Answer.** `(10|13)=1`; roots include `6` and `7`.
>
> **Check.** `6^2 == 10 (mod 13)`.

> [!example] Diagnostic check {ex:05-quadratic-reciprocity-diagnostic}
> **Problem.** Compute `(14|29)`.
>
> **Setup.** Split as `(2|29)(7|29)`.
>
> **Steps.**
>
> 1. `29 == 5 (mod 8)`, so `(2|29)=-1`.
> 2. Since `29 == 1 (mod 4)`, `(7|29)=(29|7)=(1|7)=1`.
> 3. Multiply.
>
> **Answer.** `(14|29)=-1`.
>
> **Check.** So `14` has no square root modulo `29`.

## Working Method

1. Name the object: integer, residue class, arithmetic function, field, curve, algorithm, protocol, or asymptotic function.
2. State the invariant: divisibility, gcd, prime exponent, valuation, norm, group law, runtime, hardness assumption, or convergence domain.
3. Apply the theorem or algorithm with its hypotheses visible.
4. Verify by substitution, congruence check, norm or valuation check, point membership, runtime bound, or domain check.

## Common Failure Mode

The common failure is moving a tool to a setting where its hypotheses are false. The repair is to write the object and invariant before computing.

## Replies

To the first objection: computation without definitions hides the legal moves. To the second: examples teach only when tied to a theorem or algorithm. To the third: edge cases are often exactly where the number-theory condition lives.

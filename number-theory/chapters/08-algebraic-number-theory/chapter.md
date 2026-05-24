---
title: Algebraic Number Theory
status: tested
sources:
  - number-theory-repo-derived §1
kg_deps:
  def:number-theory-algebraic-number-theory: []
  thm:number-theory-algebraic-number-theory-test:
    - def:number-theory-algebraic-number-theory
exports:
  - def:number-theory-algebraic-number-theory
  - thm:number-theory-algebraic-number-theory-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do ideals repair factorization when elements stop factoring uniquely?

## Objections

One objection says computation is enough and definitions can wait. Another says examples can replace theorem statements. A third says edge cases belong outside the first pass.

## On The Contrary

Algebraic number theory studies algebraic integers in number fields; ideals are the stable factorization objects.

## Main Answer

> [!def] Number Theory Algebraic Number Theory {#def:number-theory-algebraic-number-theory}
> A number field is a finite extension of `Q`. An algebraic integer is a root of a monic polynomial in `Z[x]`. The ring of integers `O_K` collects all algebraic integers in `K`. Norm and trace come from multiplication as a `Q`-linear map.

> [!thm] Number Theory Algebraic Number Theory Test {#thm:number-theory-algebraic-number-theory-test}
> In quadratic fields, norms give concrete divisibility tests; in rings of integers, nonzero ideals factor uniquely into prime ideals even when elements do not.
> [!proof]
> Quadratic conjugation gives a multiplicative norm. Dedekind-domain localization gives valuations at prime ideals; these valuations determine ideal factorization uniquely.

For squarefree `d`, the ring of integers of `Q(sqrt(d))` is `Z[sqrt(d)]` when `d == 2 or 3 (mod 4)`, and `Z[(1+sqrt(d))/2]` when `d == 1 (mod 4)`.

> [!example] Routine computation {ex:08-algebraic-number-theory-routine}
> **Problem.** Compute `N(3+2sqrt(-5))`.
>
> **Setup.** Multiply by the conjugate.
>
> **Steps.**
>
> 1. `(3+2sqrt(-5))(3-2sqrt(-5))`.
> 2. Cross terms cancel.
> 3. The result is `9+20=29`.
>
> **Answer.** The norm is `29`.
>
> **Check.** Norm is multiplicative.

> [!example] Diagnostic check {ex:08-algebraic-number-theory-diagnostic}
> **Problem.** Explain the factorization failure of `6` in `Z[sqrt(-5)]`.
>
> **Setup.** Compare `6=2*3` and `6=(1+sqrt(-5))(1-sqrt(-5))`.
>
> **Steps.**
>
> 1. The factors have norms `4`, `9`, `6`, and `6`.
> 2. These decompositions cannot be matched by units.
> 3. Element factorization is not unique.
>
> **Answer.** `Z[sqrt(-5)]` is not a UFD.
>
> **Check.** Ideal factorization is the replacement.

## Working Method

1. Name the object: integer, residue class, arithmetic function, field, curve, algorithm, protocol, or asymptotic function.
2. State the invariant: divisibility, gcd, prime exponent, valuation, norm, group law, runtime, hardness assumption, or convergence domain.
3. Apply the theorem or algorithm with its hypotheses visible.
4. Verify by substitution, congruence check, norm or valuation check, point membership, runtime bound, or domain check.

## Common Failure Mode

The common failure is moving a tool to a setting where its hypotheses are false. The repair is to write the object and invariant before computing.

## Replies

To the first objection: computation without definitions hides the legal moves. To the second: examples teach only when tied to a theorem or algorithm. To the third: edge cases are often exactly where the number-theory condition lives.

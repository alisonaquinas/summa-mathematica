---
title: Congruences
status: tested
sources:
  - number-theory-repo-derived §1
kg_deps:
  def:number-theory-congruences: []
  thm:number-theory-congruences-test:
    - def:number-theory-congruences
exports:
  - def:number-theory-congruences
  - thm:number-theory-congruences-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do congruences turn divisibility into arithmetic modulo `n`?

## Objections

One objection says computation is enough and definitions can wait. Another says examples can replace theorem statements. A third says edge cases belong outside the first pass.

## On The Contrary

`a == b (mod n)` means `n | (a-b)`. Every modular operation must preserve that divisibility statement.

## Main Answer

> [!def] Number Theory Congruences {#def:number-theory-congruences}
> For `n>0`, `a == b (mod n)` means `n | (a-b)`. The residue class of `a` modulo `n` is the set of all integers congruent to `a`.

> [!thm] Number Theory Congruences Test {#thm:number-theory-congruences-test}
> Congruence respects addition and multiplication. The congruence `ax == b (mod n)` is solvable exactly when `gcd(a,n) | b`; if `d=gcd(a,n)`, it has `d` solutions modulo `n`.
> [!proof]
> Differences add and multiply as `ac-bd=a(c-d)+d(a-b)`. The linear congruence is the Diophantine equation `ax-ny=b`, so Bezout's solvability criterion gives `gcd(a,n) | b`.

For coprime `m,n`, CRT gives a unique class modulo `mn` satisfying `x == a (mod m)` and `x == b (mod n)`. Compute it with modular inverses.

> [!example] Routine computation {ex:02-congruences-routine}
> **Problem.** Solve `35x == 10 (mod 50)`.
>
> **Setup.** Check the gcd before cancelling.
>
> **Steps.**
>
> 1. `gcd(35,50)=5`, and `5 | 10`.
> 2. Reduce to `7x == 2 (mod 10)`.
> 3. `7^{-1} == 3 (mod 10)`, so `x == 6 (mod 10)`.
> 4. Modulo `50`, the classes are `6,16,26,36,46`.
>
> **Answer.** The five solutions modulo `50` are `6,16,26,36,46`.
>
> **Check.** Substitution verifies each class.

> [!example] Diagnostic check {ex:02-congruences-diagnostic}
> **Problem.** Solve `x == 2 (mod 5)`, `x == 3 (mod 7)`.
>
> **Setup.** Use CRT because the moduli are coprime.
>
> **Steps.**
>
> 1. Numbers `2 mod 5` are `2,7,12,17,...`.
> 2. `17 == 3 (mod 7)`.
> 3. The solution is unique modulo `35`.
>
> **Answer.** `x == 17 (mod 35)`.
>
> **Check.** Both congruences check directly.

## Working Method

1. Name the object: integer, residue class, arithmetic function, field, curve, algorithm, protocol, or asymptotic function.
2. State the invariant: divisibility, gcd, prime exponent, valuation, norm, group law, runtime, hardness assumption, or convergence domain.
3. Apply the theorem or algorithm with its hypotheses visible.
4. Verify by substitution, congruence check, norm or valuation check, point membership, runtime bound, or domain check.

## Common Failure Mode

The common failure is moving a tool to a setting where its hypotheses are false. The repair is to write the object and invariant before computing.

## Replies

To the first objection: computation without definitions hides the legal moves. To the second: examples teach only when tied to a theorem or algorithm. To the third: edge cases are often exactly where the number-theory condition lives.

---
title: Elliptic Curves
status: tested
sources:
  - number-theory-repo-derived §1
kg_deps:
  def:number-theory-elliptic-curves: []
  thm:number-theory-elliptic-curves-test:
    - def:number-theory-elliptic-curves
exports:
  - def:number-theory-elliptic-curves
  - thm:number-theory-elliptic-curves-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does a nonsingular cubic become an arithmetic group?

## Objections

One objection says computation is enough and definitions can wait. Another says examples can replace theorem statements. A third says edge cases belong outside the first pass.

## On The Contrary

An elliptic curve is a nonsingular cubic with a chosen point at infinity and a group law.

## Main Answer

> [!def] Number Theory Elliptic Curves {#def:number-theory-elliptic-curves}
> Over characteristic not `2` or `3`, a short Weierstrass curve is `E: y^2=x^3+ax+b` with `Delta=-16(4a^3+27b^2)` nonzero. Its field-valued points plus `O` form an abelian group.

> [!thm] Number Theory Elliptic Curves Test {#thm:number-theory-elliptic-curves-test}
> For `P=(x_1,y_1)`, `Q=(x_2,y_2)`, slope `m=(y_2-y_1)/(x_2-x_1)` gives `x_3=m^2-x_1-x_2`, `y_3=m(x_1-x_3)-y_1`, and `P+Q=(x_3,y_3)`. For doubling, use `m=(3x_1^2+a)/(2y_1)`.
> [!proof]
> The line through the points meets the cubic in a third point; Vieta's relation gives the `x` formula, and reflection gives the group sum.

Over finite fields, division means multiplying by inverses. Over `Q`, rank and torsion are central; over finite fields, group order and discrete logarithms are central.

> [!example] Routine computation {ex:10-elliptic-curves-routine}
> **Problem.** On `y^2=x^3+2x+2` over `F_17`, add `P=(5,1)`, `Q=(6,3)`.
>
> **Setup.** Use finite-field slope arithmetic.
>
> **Steps.**
>
> 1. `m=(3-1)/(6-5)=2`.
> 2. `x_3=2^2-5-6 == 10`.
> 3. `y_3=2*(5-10)-1 == 6`.
>
> **Answer.** `P+Q=(10,6)`.
>
> **Check.** The point satisfies the curve equation.

> [!example] Diagnostic check {ex:10-elliptic-curves-diagnostic}
> **Problem.** Count points on `y^2=x^3+x+1` over `F_5`.
>
> **Setup.** Squares are `0,1,4`.
>
> **Steps.**
>
> 1. For `x=0,2,3,4`, the right side is a nonzero square: two points each.
> 2. For `x=1`, there are no points.
> 3. Add `O`.
>
> **Answer.** `#E(F_5)=9`.
>
> **Check.** Hasse gives `|9-6| <= 2sqrt(5)`.

## Working Method

1. Name the object: integer, residue class, arithmetic function, field, curve, algorithm, protocol, or asymptotic function.
2. State the invariant: divisibility, gcd, prime exponent, valuation, norm, group law, runtime, hardness assumption, or convergence domain.
3. Apply the theorem or algorithm with its hypotheses visible.
4. Verify by substitution, congruence check, norm or valuation check, point membership, runtime bound, or domain check.

## Common Failure Mode

The common failure is moving a tool to a setting where its hypotheses are false. The repair is to write the object and invariant before computing.

## Replies

To the first objection: computation without definitions hides the legal moves. To the second: examples teach only when tied to a theorem or algorithm. To the third: edge cases are often exactly where the number-theory condition lives.

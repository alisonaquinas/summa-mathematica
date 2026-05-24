---
title: Diophantine Equations
status: tested
sources:
  - number-theory-repo-derived §1
kg_deps:
  def:number-theory-diophantine-equations: []
  thm:number-theory-diophantine-equations-test:
    - def:number-theory-diophantine-equations
exports:
  - def:number-theory-diophantine-equations
  - thm:number-theory-diophantine-equations-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do divisibility, congruences, and descent constrain integer solutions?

## Objections

One objection says computation is enough and definitions can wait. Another says examples can replace theorem statements. A third says edge cases belong outside the first pass.

## On The Contrary

Diophantine work is complete only when existence, parametrization, and obstruction checks are explicit.

## Main Answer

> [!def] Number Theory Diophantine Equations {#def:number-theory-diophantine-equations}
> A Diophantine equation asks for integer or rational solutions to a polynomial equation. First tools include gcd criteria, modular obstructions, parametrization, continued fractions, and descent.

> [!thm] Number Theory Diophantine Equations Test {#thm:number-theory-diophantine-equations-test}
> `ax+by=c` has integer solutions exactly when `gcd(a,b) | c`. If `(x_0,y_0)` is one solution and `d=gcd(a,b)`, all solutions are `x=x_0+(b/d)t`, `y=y_0-(a/d)t`.
> [!proof]
> Necessity is divisibility by `d`. Bezout gives one solution when `d | c`; the homogeneous equation gives the displayed parameter.

Primitive Pythagorean triples are `m^2-n^2`, `2mn`, `m^2+n^2` with coprime `m,n` of opposite parity. Pell equations `x^2-Dy^2=1` are routed through continued fractions for `sqrt(D)`.

> [!example] Routine computation {ex:06-diophantine-equations-routine}
> **Problem.** Solve `84x+30y=18`.
>
> **Setup.** Use gcd and Bezout.
>
> **Steps.**
>
> 1. `gcd(84,30)=6`, and `6 | 18`.
> 2. `6=-84+3*30`.
> 3. Multiply by `3`: `18=-3*84+9*30`.
> 4. All solutions: `x=-3+5t`, `y=9-14t`.
>
> **Answer.** `(x,y)=(-3+5t,9-14t)`.
>
> **Check.** Substitution gives `18`.

> [!example] Diagnostic check {ex:06-diophantine-equations-diagnostic}
> **Problem.** Show `x^2+y^2=3` has no integer solution.
>
> **Setup.** Use squares modulo `4`.
>
> **Steps.**
>
> 1. Squares are `0` or `1` modulo `4`.
> 2. A sum of two squares is never `3` modulo `4`.
>
> **Answer.** No integer solution exists.
>
> **Check.** The obstruction covers all integers.

## Working Method

1. Name the object: integer, residue class, arithmetic function, field, curve, algorithm, protocol, or asymptotic function.
2. State the invariant: divisibility, gcd, prime exponent, valuation, norm, group law, runtime, hardness assumption, or convergence domain.
3. Apply the theorem or algorithm with its hypotheses visible.
4. Verify by substitution, congruence check, norm or valuation check, point membership, runtime bound, or domain check.

## Common Failure Mode

The common failure is moving a tool to a setting where its hypotheses are false. The repair is to write the object and invariant before computing.

## Replies

To the first objection: computation without definitions hides the legal moves. To the second: examples teach only when tied to a theorem or algorithm. To the third: edge cases are often exactly where the number-theory condition lives.

---
title: Congruences
status: tested
sources:
  - number-theory-repo-derived §1
kg_deps:
  def:number-theory-congruences: []
  def:number-theory-unit-modulo-n:
    - def:number-theory-congruences
  thm:number-theory-congruences-test:
    - def:number-theory-congruences
  thm:number-theory-crt-compatibility:
    - def:number-theory-congruences
exports:
  - def:number-theory-congruences
  - def:number-theory-unit-modulo-n
  - thm:number-theory-congruences-test
  - thm:number-theory-crt-compatibility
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

> [!def] Unit Modulo n {#def:number-theory-unit-modulo-n}
> A residue class `u mod n` is a unit when `gcd(u,n)=1`. Equivalently, there is a residue `v` with `uv == 1 (mod n)`.

> [!thm] Number Theory Congruences Test {#thm:number-theory-congruences-test}
> Congruence respects addition and multiplication. The congruence `ax == b (mod n)` is solvable exactly when `gcd(a,n) | b`; if `d=gcd(a,n)`, it has `d` solutions modulo `n`.
> [!proof]
> Differences add and multiply as `ac-bd=a(c-d)+d(a-b)`. The linear congruence is the Diophantine equation `ax-ny=b`, so Bezout's solvability criterion gives `gcd(a,n) | b`.

> [!thm] CRT Compatibility Test {#thm:number-theory-crt-compatibility}
> The system `x == a (mod m)`, `x == b (mod n)` is solvable exactly when `a == b (mod gcd(m,n))`. When it is solvable, the solution is unique modulo `lcm(m,n)`.
> [!proof]
> Any common solution makes `a-b` divisible by every common divisor of `m` and `n`. Conversely, the compatibility condition reduces the two congruences to a Bezout construction after dividing by the common gcd. For coprime `m,n`, this gives the usual unique class modulo `mn`.

For coprime `m,n`, a constructive CRT formula is
`x=a*n*(n^{-1} mod m)+b*m*(m^{-1} mod n) mod mn`.
The inverses exist because each modulus is a unit modulo the other.

> [!example] Routine computation {#ex:02-congruences-routine}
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

> [!example] Diagnostic check {#ex:02-congruences-diagnostic}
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

> [!example] Inverse route {#ex:02-congruences-inverse-route}
> **Problem.** Find `17^{-1} (mod 43)` and use it to solve `17x == 5 (mod 43)`.
>
> **Setup.** Use extended Euclid before multiplying.
>
> **Steps.**
>
> 1. `43=2*17+9`, `17=1*9+8`, and `9=1*8+1`.
> 2. Back substitute: `1=9-8=9-(17-9)=2*9-17=2*(43-2*17)-17`.
> 3. Thus `1=2*43-5*17`, so `17^{-1} == -5 == 38 (mod 43)`.
> 4. Multiply `17x == 5` by `38`: `x == 190 == 18 (mod 43)`.
>
> **Answer.** `17^{-1} == 38 (mod 43)` and `x == 18 (mod 43)`.
>
> **Check.** `17*18=306 == 5 (mod 43)`.

> [!example] Non-coprime CRT route {#ex:02-congruences-noncoprime-crt}
> **Problem.** Solve `x == 4 (mod 6)`, `x == 10 (mod 14)`.
>
> **Setup.** Check compatibility before applying CRT.
>
> **Steps.**
>
> 1. `gcd(6,14)=2`.
> 2. `4 == 10 (mod 2)`, so the system is compatible.
> 3. Write `x=4+6t`. Then `4+6t == 10 (mod 14)`, so `6t == 6 (mod 14)`.
> 4. Divide by `2`: `3t == 3 (mod 7)`, hence `t == 1 (mod 7)`.
>
> **Answer.** `x == 10 (mod 42)`.
>
> **Check.** The modulus is `lcm(6,14)=42`, and `10` satisfies both congruences.

## Working Method

1. Translate each congruence into divisibility of a difference.
2. For cancellation or inverses, check `gcd(u,n)=1`; otherwise reduce the modulus with the gcd rule.
3. For CRT, check compatibility modulo `gcd(m,n)` before constructing a class.
4. Verify by substituting into every original congruence, not only the simplified one.

## Common Failure Mode

The common failure is moving a tool to a setting where its hypotheses are false. The repair is to write the object and invariant before computing.

## Replies

To the first objection: computation without definitions hides the legal moves. To the second: examples teach only when tied to a theorem or algorithm. To the third: edge cases are often exactly where the number-theory condition lives.

---
title: Divisibility
status: tested
sources:
  - number-theory-repo-derived §1
kg_deps: []
exports:
  - def:number-theory-divisibility
  - def:number-theory-divides
  - def:number-theory-gcd
  - def:number-theory-lcm
  - thm:number-theory-divisibility-test
  - thm:number-theory-euclidean-algorithm
  - thm:number-theory-bezout
  - thm:number-theory-euclid-lemma
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should divisibility organize the first calculations and proofs of number
theory?

## Learning Targets

- State divisibility with its quantifier and handle signs by using a positive
  chosen divisor when appropriate.
- Compute greatest common divisors with the Euclidean algorithm and recover
  Bezout coefficients by back substitution.
- Use coprimality, prime divisibility, and least common multiples without
  hiding an unproved cancellation.
- Check every numerical answer against the original divisibility statement.

## Prerequisites

The chapter uses only integer arithmetic, equality, and elementary proof
patterns from the prerequisite proof-and-sets volume. The source spine is the
repository-owned Number Theory scope note [cite: number-theory-repo-derived].

## Objections

One objection says that divisibility is too elementary for much structure: one
should simply divide and see whether a remainder is left.

Another objection says that greatest common divisors are computational devices,
so Bezout identities and prime-divisibility proofs can wait until congruences
or unique factorization appear.

## On The Contrary

The smallest relation in the subject already controls algorithms, certificates,
and proof by contradiction. If this relation is handled casually, later modular
arguments inherit the same ambiguity.

## Main Answer

> [!def] Divisibility Anchor {#def:number-theory-divisibility}
> For integers `a` and `b`, with `a != 0`, one says that `a` divides `b`,
> written `a | b`, when there exists an integer `q` such that `b = aq`.
> The integer `q` is a quotient or witness for the divisibility claim.

> [!def] Divides Relation {#def:number-theory-divides}
> The relation `|` is a relation on integer pairs with nonzero first entry:
> it records exact multiplehood, not approximate size and not division in the
> rational numbers.

The definition is short, but it has three built-in tests. First, the divisor is
not zero. Second, the witness must be an integer, not merely a rational number.
Third, the statement is about exact equality `b = aq`; a small remainder means
the divisibility claim is false.

The sign of a divisor usually carries no new information. Since
`b = aq` if and only if `b = (-a)(-q)`, the statements `a | b` and `-a | b`
are equivalent. Thus common divisors and greatest common divisors are normally
chosen positive. The units of the integer ring are `1` and `-1`; multiplying a
divisor by a unit changes its sign but not the divisibility relation it detects.

### Basic Laws

The following laws are the first useful consequences of the definition.

1. If `a | b` and `b | c`, then `a | c`.
2. If `a | b` and `a | c`, then `a | (mb + nc)` for all integers `m` and `n`.
3. If `a | b` and `b != 0`, then `|a| <= |b|`.

The second law is the most important habit-former. Divisibility is preserved
by integer linear combinations. This is why subtracting multiples in the
Euclidean algorithm does not change the set of common divisors.

> [!proof]
> Suppose `a | b` and `a | c`. Then `b = ar` and `c = as` for some integers
> `r` and `s`. For integers `m` and `n`,
> `mb + nc = m(ar) + n(as) = a(mr + ns)`. Since `mr + ns` is an integer,
> `a | (mb + nc)`.

### Greatest Common Divisors

> [!def] Greatest Common Divisor {#def:number-theory-gcd}
> A greatest common divisor of integers `a` and `b`, not both zero, is the
> positive integer `d` such that `d | a`, `d | b`, and every common divisor of
> `a` and `b` also divides `d`. It is written `gcd(a,b)`.

The word "greatest" is justified by divisibility, not merely by size. Among
positive common divisors the same `d` is also largest in ordinary order, but
the stronger property is that all common divisors flow into `d`. For example,
`gcd(84, 30) = 6`; the common divisors are `1, 2, 3, 6`, and each divides `6`.

> [!def] Coprime Integers {#def:number-theory-coprime}
> Integers `a` and `b` are coprime when `gcd(a,b) = 1`.

Coprimality is not a claim that neither number has prime factors. It is a claim
that the two numbers have no nonunit factor in common. Thus `35` and `18` are
coprime, even though neither is prime.

### The Euclidean Algorithm

> [!thm] Euclidean Algorithm {#thm:number-theory-euclidean-algorithm}
> Let `a` and `b` be integers with `b != 0`. Write
> `a = bq + r` with integers `q` and `r` satisfying `0 <= r < |b|`.
> Then `gcd(a,b) = gcd(b,r)`. Repeating this step ends with a zero remainder,
> and the last nonzero remainder is `gcd(a,b)`.

> [!proof]
> A common divisor of `a` and `b` divides `a - bq = r`. Conversely, a common
> divisor of `b` and `r` divides `bq + r = a`. Therefore the pairs `(a,b)` and
> `(b,r)` have exactly the same common divisors, so they have the same greatest
> common divisor. The nonnegative remainders strictly decrease until zero,
> so the process terminates.

The algorithm is not a trick for producing a number. It is a controlled
replacement of one pair by another pair with the same common divisors.

> [!example] Computing a gcd {#ex:euclidean-gcd}
> **Problem.** Compute `gcd(252, 198)`.
>
> **Work.**
>
> `252 = 198(1) + 54`
>
> `198 = 54(3) + 36`
>
> `54 = 36(1) + 18`
>
> `36 = 18(2) + 0`
>
> **Answer.** The last nonzero remainder is `18`, so `gcd(252,198) = 18`.
>
> **Check.** `18 | 252` and `18 | 198`. Also the displayed equations show that
> each remainder replacement preserved the common divisors.

### Bezout Identity

> [!thm] Bezout Identity {#thm:number-theory-bezout}
> If `a` and `b` are integers, not both zero, and `d = gcd(a,b)`, then there
> exist integers `x` and `y` such that `ax + by = d`.

> [!proof]
> Run the Euclidean algorithm until the last nonzero remainder `d` appears.
> Each remainder is obtained from the previous two entries by subtracting an
> integer multiple. Working backward, each remainder is an integer linear
> combination of `a` and `b`. In particular, the last nonzero remainder `d`
> has the form `ax + by`.

A Bezout identity is a certificate. It proves both that `d` is made from `a`
and `b`, and that every common divisor of `a` and `b` must divide `d`.

> [!example] Recovering Bezout coefficients {#ex:bezout-back-substitution}
> **Problem.** Find integers `x` and `y` such that
> `252x + 198y = gcd(252,198)`.
>
> **Work.** From the previous Euclidean calculation,
>
> `18 = 54 - 36`
>
> `36 = 198 - 54(3)`, so
>
> `18 = 54 - (198 - 54(3)) = 4(54) - 198`
>
> `54 = 252 - 198`, so
>
> `18 = 4(252 - 198) - 198 = 4(252) - 5(198)`.
>
> **Answer.** One Bezout identity is
> `252(4) + 198(-5) = 18`.
>
> **Check.** The right side is the gcd found by Euclid, and direct arithmetic
> gives `1008 - 990 = 18`.

The coefficients are not unique. Adding `b/d` to one coefficient and subtracting
`a/d` from the other gives another identity:

`a(x + b/d) + b(y - a/d) = ax + by`.

### Prime Divisibility

> [!def] Prime Integer {#def:number-theory-prime}
> A prime is an integer `p > 1` whose positive divisors are only `1` and `p`.

> [!thm] Euclid's Lemma {#thm:number-theory-euclid-lemma}
> If `p` is prime and `p | ab`, then `p | a` or `p | b`.

> [!proof]
> If `p | a`, the conclusion is already true. If `p` does not divide `a`, then
> the only positive common divisor of `p` and `a` is `1`, so `gcd(p,a) = 1`.
> By Bezout, there are integers `x` and `y` such that `px + ay = 1`. Multiplying
> by `b` gives `pbx + aby = b`. Since `p | pbx` and `p | ab`, the linear
> combination law gives `p | b`.

This proof shows why cancellation needs a coprimality hypothesis. From
`ca | cb`, one cannot automatically cancel `c`. For example, `6 | 12`, but
from `6 = 3(2)` and `12 = 3(4)` it does not follow that `2 | 4` because of a
formal cancellation rule; it happens to be true here for another reason.
A safer statement is: if `c | ab` and `gcd(c,a) = 1`, then `c | b`. Bezout
proves it in the same way.

### Least Common Multiples

> [!def] Least Common Multiple {#def:number-theory-lcm}
> For nonzero integers `a` and `b`, the least common multiple `lcm(a,b)` is the
> positive integer `m` such that `a | m`, `b | m`, and every common multiple of
> `a` and `b` is divisible by `m`.

For nonzero `a` and `b`,

`gcd(a,b) lcm(a,b) = |ab|`.

This formula should be used only after the gcd is known. If
`a = da_1` and `b = db_1`, where `d = gcd(a,b)` and `gcd(a_1,b_1) = 1`, then
`|d a_1 b_1|` is a common multiple. Any common multiple must contain the factor
`d`, enough of `a_1`, and enough of `b_1`; because `a_1` and `b_1` are coprime,
these two leftover parts do not duplicate one another.

> [!example] Gcd and lcm together {#ex:gcd-lcm}
> **Problem.** Find `gcd(72, 120)` and `lcm(72, 120)`.
>
> **Work.**
>
> `120 = 72(1) + 48`
>
> `72 = 48(1) + 24`
>
> `48 = 24(2) + 0`
>
> Thus `gcd(72,120) = 24`. Then
>
> `lcm(72,120) = |72 * 120| / 24 = 360`.
>
> **Check.** `360/72 = 5` and `360/120 = 3`, so it is a common multiple.
> Any common multiple must be divisible by the least one because the formula
> used the gcd certificate.

### Working Method

To solve a divisibility problem, use this order.

1. Translate the claim into `a | b`, `gcd(a,b) = d`, or a common multiple
   statement.
2. Choose signs so gcd and lcm values are positive.
3. Use Euclidean replacements only because they preserve common divisors.
4. When a cancellation appears, stop and look for a Bezout or coprimality
   hypothesis.
5. Verify the answer by returning to the original equality `b = aq`.

> [!thm] Divisibility Test {#thm:number-theory-divisibility-test}
> A divisibility argument is complete when it gives an integer witness, a
> gcd/lcm certificate, or a chain of divisibility-preserving replacements that
> returns to the original claim.

> [!proof]
> The definition of `a | b` requires an integer witness. The definition of a
> gcd or lcm requires divisibility in both directions: the candidate must have
> the required common-divisor or common-multiple property, and it must be
> universal among all such objects. The Euclidean algorithm and Bezout identity
> supply these certificates. Therefore a correct argument must exhibit one of
> them rather than only a plausible numerical answer.

## Common Failure Modes

The first failure is treating ordinary division as divisibility. The equation
`20/6 = 10/3` is true in the rationals, but it does not prove `6 | 20` because
`10/3` is not an integer.

The second failure is hiding signs. Since gcd and lcm are chosen positive,
`gcd(-84,30)` is `6`, not `-6`.

The third failure is cancelling without coprimality. A Bezout identity is often
the missing line that makes cancellation legitimate.

## Practice Directions

The exercise sidecar includes routine calculations, proof tasks, synthesis
tasks, and error diagnosis. In every solution, the final line should verify the
divisibility condition rather than merely naming a familiar theorem.

## Replies

To the first objection: checking a remainder is a useful test, but the proof
comes from the witness and from laws preserved by integer linear combinations.

To the second objection: the Euclidean algorithm is already a proof engine.
Bezout identities and prime divisibility are not later ornaments; they explain
why the first computations are valid.

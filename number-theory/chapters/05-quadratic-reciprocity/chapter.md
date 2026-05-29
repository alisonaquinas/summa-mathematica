---
title: Quadratic Reciprocity
status: tested
sources:
  - number-theory-repo-derived §1
kg_deps:
  def:number-theory-quadratic-reciprocity: []
  thm:number-theory-quadratic-reciprocity-test:
    - def:number-theory-quadratic-reciprocity
  thm:number-theory-gauss-lemma:
    - def:number-theory-quadratic-reciprocity
exports:
  - def:number-theory-quadratic-reciprocity
  - thm:number-theory-quadratic-reciprocity-test
  - thm:number-theory-gauss-lemma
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

> [!thm] Gauss Lemma Route {#thm:number-theory-gauss-lemma}
> Let `p` be an odd prime and `gcd(a,p)=1`. Form `a,2a,...,((p-1)/2)a`, reduce each modulo `p` to its least absolute residue in `[-(p-1)/2,(p-1)/2]`, and let `N` be the number of negative residues. Then `(a|p)=(-1)^N`.
> [!proof]
> The unreduced multiples represent one element from each pair `{r,-r}` among nonzero residues modulo `p`. Replacing a residue by its negative changes the product sign, so comparison of the two products gives the Legendre symbol.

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

> [!example] Gauss lemma sign count {ex:05-quadratic-reciprocity-gauss-lemma}
> **Problem.** Use Gauss's lemma to compute `(3|11)`.
>
> **Setup.** Since `(11-1)/2=5`, reduce `3,6,9,12,15` to least absolute residues modulo `11`.
>
> **Steps.**
>
> 1. The least absolute residues are `3,-5,-2,1,4`.
> 2. There are two negative residues.
> 3. Gauss's lemma gives `(3|11)=(-1)^2`.
>
> **Answer.** `(3|11)=1`.
>
> **Check.** `5^2 == 3 (mod 11)`.

> [!example] Jacobi false positive {ex:05-quadratic-reciprocity-jacobi-false-positive}
> **Problem.** Explain why `(2|15)=1` does not prove `x^2 == 2 (mod 15)` is solvable.
>
> **Setup.** Factor the composite modulus.
>
> **Steps.**
>
> 1. `(2|15)=(2|3)(2|5)`.
> 2. The supplement law gives `(2|3)=-1` and `(2|5)=-1`.
> 3. Their product is `1`, but solvability modulo `15` would require solvability modulo `3` and modulo `5`.
>
> **Answer.** The Jacobi symbol is `1`, yet `2` is not a square modulo `3`; no square root modulo `15` exists.
>
> **Check.** Squares modulo `3` are only `0` and `1`.

## Visible Practice Flow

1. `exr:05-quadratic-reciprocity-routine`: compute one Legendre symbol directly.
2. `exr:05-quadratic-reciprocity-conceptual`: separate Jacobi symbol tests from root existence.
3. `exr:05-quadratic-reciprocity-derivation`: use reciprocity and supplements.
4. `exr:05-quadratic-reciprocity-synthesis`: classify primes for a supplement law.
5. `exr:05-quadratic-reciprocity-error-diagnosis`: reject reciprocity when the input is not prime.

## Working Method

1. Name the object: integer, residue class, arithmetic function, field, curve, algorithm, protocol, or asymptotic function.
2. State the invariant: divisibility, gcd, prime exponent, valuation, norm, group law, runtime, hardness assumption, or convergence domain.
3. Apply the theorem or algorithm with its hypotheses visible.
4. Verify by substitution, congruence check, norm or valuation check, point membership, runtime bound, or domain check.

## Common Failure Mode

The common failure is moving a tool to a setting where its hypotheses are false. The repair is to write the object and invariant before computing.

## Replies

To the first objection: computation without definitions hides the legal moves. To the second: examples teach only when tied to a theorem or algorithm. To the third: edge cases are often exactly where the number-theory condition lives.

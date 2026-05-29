---
title: Continued Fractions
status: tested
sources:
  - number-theory-repo-derived §1
kg_deps:
  def:number-theory-continued-fractions: []
  thm:number-theory-continued-fractions-test:
    - def:number-theory-continued-fractions
  thm:number-theory-best-approximation:
    - thm:number-theory-continued-fractions-test
exports:
  - def:number-theory-continued-fractions
  - thm:number-theory-continued-fractions-test
  - thm:number-theory-best-approximation
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do continued fractions encode Euclid's algorithm and best rational approximations?

## Objections

One objection says computation is enough and definitions can wait. Another says examples can replace theorem statements. A third says edge cases belong outside the first pass.

## On The Contrary

Continued fractions are algorithms: quotients come from Euclid, and convergents come from recurrences.

## Main Answer

> [!def] Number Theory Continued Fractions {#def:number-theory-continued-fractions}
> `[a_0; a_1,...,a_r]` means `a_0 + 1/(a_1 + 1/(...+1/a_r))`, with positive `a_i` for `i>=1`.

> [!thm] Number Theory Continued Fractions Test {#thm:number-theory-continued-fractions-test}
> Set `p_-2=0`, `p_-1=1`, `q_-2=1`, and `q_-1=0`. Convergents `p_k/q_k` satisfy `p_k=a_kp_{k-1}+p_{k-2}` and `q_k=a_kq_{k-1}+q_{k-2}`. They obey `p_kq_{k-1}-p_{k-1}q_k=(-1)^(k-1)`.
> [!proof]
> Expanding the last partial quotient gives the recurrence; the determinant identity follows by induction.

> [!thm] Best Approximation Route {#thm:number-theory-best-approximation}
> For an irrational real `alpha` with convergents `p_k/q_k`, the convergent `p_k/q_k` is a best approximation of the second kind: if `0 < q < q_{k+1}` and `p/q != p_k/q_k`, then `|q_k alpha-p_k| <= |q alpha-p|`. Also `|alpha-p_k/q_k| < 1/(q_k q_{k+1})`.
> [!proof]
> The determinant identity forces nearby rationals with small denominator to sit on the continued-fraction lattice. Consecutive convergents bracket `alpha`, and their determinant has absolute value `1`, giving the stated denominator barrier.

Rationals have finite continued fractions because Euclid stops. Quadratic irrationals have eventually periodic continued fractions; for `sqrt(D)`, this controls Pell equations.

> [!example] Routine computation {ex:07-continued-fractions-routine}
> **Problem.** Expand `415/93`.
>
> **Setup.** Run Euclid.
>
> **Steps.**
>
> 1. `415=4*93+43`.
> 2. `93=2*43+7`.
> 3. `43=6*7+1`.
> 4. `7=7*1`.
>
> **Answer.** `415/93=[4;2,6,7]`.
>
> **Check.** Re-expansion gives `415/93`.

> [!example] Diagnostic check {ex:07-continued-fractions-diagnostic}
> **Problem.** Use `sqrt(2)=[1; overline 2]` for Pell.
>
> **Setup.** Check early convergents.
>
> **Steps.**
>
> 1. The convergents include `1/1`, `3/2`, `7/5`.
> 2. `3^2-2*2^2=1`.
>
> **Answer.** `(3,2)` solves `x^2-2y^2=1`.
>
> **Check.** This is the first nontrivial positive solution.

> [!example] Error-bound comparison {ex:07-continued-fractions-error-bound}
> **Problem.** Use the convergent `7/5` of `sqrt(2)=[1;2,2,2,...]` to bound the approximation error.
>
> **Setup.** The next convergent after `7/5` is `17/12`.
>
> **Steps.**
>
> 1. The error bound gives `|sqrt(2)-7/5| < 1/(5*12)=1/60`.
> 2. Numerically, `sqrt(2)-7/5` is about `0.0142`.
> 3. `1/60` is about `0.0167`, so the theorem gives a valid visible bound.
>
> **Answer.** `7/5` approximates `sqrt(2)` within `1/60`.
>
> **Check.** Among rational approximations with denominator below `12`, convergents are the candidates certified by the theorem.

## Visible Practice Flow

1. `exr:07-continued-fractions-routine`: convert a rational by Euclid.
2. `exr:07-continued-fractions-conceptual`: explain why Euclidean quotients become partial quotients.
3. `exr:07-continued-fractions-derivation`: initialize and run the recurrence.
4. `exr:07-continued-fractions-synthesis`: use a convergent and error bound.
5. `exr:07-continued-fractions-error-diagnosis`: reject non-nested parsing.

## Working Method

1. Name the object: integer, residue class, arithmetic function, field, curve, algorithm, protocol, or asymptotic function.
2. State the invariant: divisibility, gcd, prime exponent, valuation, norm, group law, runtime, hardness assumption, or convergence domain.
3. Apply the theorem or algorithm with its hypotheses visible.
4. Verify by substitution, congruence check, norm or valuation check, point membership, runtime bound, or domain check.

## Common Failure Mode

The common failure is moving a tool to a setting where its hypotheses are false. The repair is to write the object and invariant before computing.

## Replies

To the first objection: computation without definitions hides the legal moves. To the second: examples teach only when tied to a theorem or algorithm. To the third: edge cases are often exactly where the number-theory condition lives.

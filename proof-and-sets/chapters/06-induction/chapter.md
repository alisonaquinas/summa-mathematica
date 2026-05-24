---
title: Induction
status: tested
sources:
  - proof-and-sets-repo-derived ch.6
kg_deps:
  def:induction:
    - def:direct-proof
  def:induction-statement:
    - def:induction
  def:strong-induction:
    - def:induction
  thm:induction-test:
    - def:induction-statement
    - def:strong-induction
exports:
  - def:induction
  - def:induction-statement
  - def:strong-induction
  - thm:induction-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does proving one step prove infinitely many cases?

## Objections

One objection says that checking several initial cases is induction. Another
says that the induction hypothesis may assume the whole theorem. A third says
that strong induction is a different theorem rather than a different way to
organize the same principle.

## On The Contrary

Induction works only when a verified starting case and a verified successor
step create an unbroken chain of cases.

## Main Answer

> [!def] Induction {#def:induction}
> Mathematical induction proves a statement `P(n)` for all integers `n >= n0`
> by proving a base case `P(n0)` and a step from `P(k)` to `P(k+1)`.

The proof has two different jobs. The base case starts the chain. The induction
step shows that no link breaks after the chain has started. Checking `P(1)`,
`P(2)`, and `P(3)` may suggest a pattern, but it does not prove `P(n)` for all
`n`.

> [!def] Induction statement {#def:induction-statement}
> The induction statement `P(n)` is the exact claim to be proved at the
> integer index `n`.

Before writing the proof, name the starting index and write `P(n)` precisely.
For a sum formula, `P(n)` includes the whole sum through `n`; for a divisibility
claim, `P(n)` includes the expression and the divisor.

> [!def] Strong induction {#def:strong-induction}
> Strong induction proves `P(k+1)` by assuming all earlier cases
> `P(n0), P(n0+1), ..., P(k)`.

Strong induction is useful when the next case depends on more than the
immediately previous case. The conclusion is the same: every case from the
starting index onward holds.

> [!thm] Induction test {#thm:induction-test}
> An induction proof is complete when it states `P(n)`, proves the correct base
> case, states the induction hypothesis with the correct scope, proves the
> next case using that hypothesis, and closes for all allowed indices.
> [!proof]
> The base case proves the first statement in the indexed family. The induction
> step proves that whenever a case has been reached, the next case follows.
> Therefore the base case reaches the second case, then the third, and so on.
> In strong induction, the step may use all earlier reached cases, but the same
> chain principle closes the proof.

> [!example] Sum formula by induction {#ex:induction-sum}
> **Problem.** Prove that `1 + 2 + ... + n = n(n+1)/2` for every integer
> `n >= 1`.
> **Setup.** Let `P(n)` be the displayed sum formula.
> **Steps.**
> 1. Base case: for `n=1`, the left side is `1` and the right side is `1(2)/2 = 1`.
> 2. Induction hypothesis: assume `1 + ... + k = k(k+1)/2`.
> 3. Add `k+1` to both sides to get `1 + ... + k + (k+1) = k(k+1)/2 + (k+1)`.
> 4. Factor the right side as `(k+1)(k+2)/2`.
> **Answer.** This is exactly `P(k+1)`, so the formula holds for all `n >= 1`.
> **Check.** The step uses `P(k)` to prove `P(k+1)`, not to restate `P(k)`.

> [!example] Strong induction setup {#ex:strong-induction-setup}
> **Problem.** Explain the setup for proving that every integer `n >= 2` can
> be factored into primes.
> **Setup.** The next case may need a factor smaller than `k+1`, not just `k`.
> **Steps.**
> 1. Base case: `2` is prime.
> 2. Strong hypothesis: assume every integer from `2` through `k` has a prime factorization.
> 3. For `k+1`, either it is prime or it is `ab` with `2 <= a,b <= k`.
> **Answer.** The strong hypothesis can be applied to both `a` and `b`.
> **Check.** This is why strong induction is the natural organization.

## Practice

1. Identify `P(n)` and the starting index for a proposed induction proof.
2. Prove a sum formula by ordinary induction.
3. Decide whether ordinary or strong induction is better for a recurrence-like
   claim.
4. Diagnose an induction proof with a missing base case or an overstrong
   induction hypothesis.

## Replies

To the first objection: initial cases do not prove the successor step. To the
second: the induction hypothesis assumes only the current indexed case, or the
declared earlier cases in strong induction, not the whole theorem at once. To
the third: strong induction is the same chain principle with a wider legal
hypothesis in the step.

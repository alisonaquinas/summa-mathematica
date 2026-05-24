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
  def:recursive-definition:
    - def:induction
  def:induction-invariant:
    - def:induction
  thm:induction-test:
    - def:induction-statement
    - def:strong-induction
exports:
  - def:induction
  - def:induction-statement
  - def:strong-induction
  - def:recursive-definition
  - def:induction-invariant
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

> [!def] Recursive definition {#def:recursive-definition}
> A recursive definition gives starting values and a rule for constructing later
> values from earlier values.

Induction proves facts about recursively defined objects because both have the
same chain shape: base information first, then a rule for moving forward.

> [!def] Induction invariant {#def:induction-invariant}
> An induction invariant is a property that remains true at every stage of a
> recursive or step-by-step construction.

Invariant proofs must state the property before the step begins. The step then
shows that one legal move preserves the property.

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

> [!example] Strong induction prime factorization {#ex:strong-induction-setup}
> **Problem.** Prove that every integer `n >= 2` can be factored into primes.
> **Setup.** The next case may need a factor smaller than `k+1`, not just `k`.
> **Steps.**
> 1. Base case: `2` is prime.
> 2. Strong hypothesis: assume every integer from `2` through `k` has a prime factorization.
> 3. For `k+1`, either it is prime or it is `ab` with `2 <= a,b <= k`.
> 4. If `k+1` is prime, it already has a prime factorization.
> 5. If `k+1=ab`, apply the strong hypothesis to `a` and `b`, then multiply
> their prime factorizations.
> **Answer.** Every integer `n >= 2` has a prime factorization.
> **Check.** Strong induction is needed because the factors may be much smaller
> than `k`.

> [!example] Recursive sequence by induction {#ex:recursive-sequence-induction}
> **Problem.** Define `a_1=3` and `a_{n+1}=a_n+2`. Prove that `a_n` is odd for
> every `n >= 1`.
> **Setup.** Use the recursive rule as the induction step.
> **Steps.**
> 1. Base case: `a_1=3`, which is odd.
> 2. Induction hypothesis: assume `a_k` is odd, so `a_k=2m+1`.
> 3. Then `a_{k+1}=a_k+2=2m+3=2(m+1)+1`, which is odd.
> **Answer.** Every term of the recursive sequence is odd.
> **Check.** The proof uses the recurrence to move from term `k` to term
> `k+1`.

> [!example] Invariant tracking {#ex:induction-invariant-parity}
> **Problem.** A counter starts at `0`. Each move adds `2` or subtracts `2`.
> Prove that after any number of moves, the counter is even.
> **Setup.** The invariant is "the counter value is even."
> **Steps.**
> 1. Base case: before any move, the counter is `0`, which is even.
> 2. Induction hypothesis: after `k` moves, the counter is even.
> 3. The next move adds or subtracts `2`, and an even number plus or minus `2`
> is even.
> **Answer.** The counter is even after every number of moves.
> **Check.** The proof tracks a property preserved by every legal move.

> [!example] Broken induction diagnosis {#ex:broken-induction-diagnosis}
> **Problem.** A proof claims: "Assume `P(k+1)`. Therefore `P(k+1)` holds."
> What is wrong?
> **Setup.** Compare the claim with the legal induction hypothesis.
> **Steps.**
> 1. Ordinary induction may assume `P(k)` in order to prove `P(k+1)`.
> 2. It may not assume the target case `P(k+1)`.
> 3. The proof has assumed exactly what it needed to prove.
> **Answer.** The induction step is circular.
> **Check.** A valid step must move from earlier case to next case.

## Practice

1. Identify `P(n)` and the starting index for a proposed induction proof.
2. Prove a sum formula by ordinary induction.
3. Decide whether ordinary or strong induction is better for a recurrence-like
   claim.
4. Diagnose an induction proof with a missing base case or an overstrong
   induction hypothesis.
5. Prove a property of a recursively defined sequence.
6. State and prove an invariant for a simple step-by-step process.
7. Repair a broken induction step that assumes the target case.

## Replies

To the first objection: initial cases do not prove the successor step. To the
second: the induction hypothesis assumes only the current indexed case, or the
declared earlier cases in strong induction, not the whole theorem at once. To
the third: strong induction is the same chain principle with a wider legal
hypothesis in the step.

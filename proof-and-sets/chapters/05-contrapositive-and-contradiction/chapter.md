---
title: Contrapositive And Contradiction
status: tested
sources:
  - proof-and-sets-repo-derived ch.5
kg_deps:
  def:contrapositive-and-contradiction:
    - def:direct-proof
  def:contrapositive:
    - def:contrapositive-and-contradiction
  def:contradiction-proof:
    - def:contrapositive-and-contradiction
  def:quantified-negation:
    - def:contradiction-proof
  thm:contrapositive-and-contradiction-test:
    - def:contrapositive
    - def:contradiction-proof
exports:
  - def:contrapositive-and-contradiction
  - def:contrapositive
  - def:contradiction-proof
  - def:quantified-negation
  - thm:contrapositive-and-contradiction-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

When should a proof change direction instead of proving the statement directly?

## Objections

One objection says that contraposition, contradiction, converse, and inverse
are basically the same trick. Another says that contradiction is always the
strongest proof method. A third says that it is enough to say "impossible"
without naming the incompatible statements.

## On The Contrary

Changing direction is legitimate only when the transformed statement has the
right logical relation to the original claim.

## Main Answer

> [!def] Indirect proof forms {#def:contrapositive-and-contradiction}
> Contrapositive and contradiction proofs are indirect proof forms: they prove
> a target statement by working with a logically controlled negation or
> equivalent conditional form.

Indirect does not mean vague. It means the proof has a different starting
point from a direct proof, and that starting point must be justified by logic.

> [!def] Contrapositive {#def:contrapositive}
> The contrapositive of `if P, then Q` is `if not Q, then not P`.

An implication and its contrapositive are logically equivalent. The converse
`if Q, then P` and the inverse `if not P, then not Q` are not equivalent to the
original implication in general. This distinction is the main safety rail for
contrapositive proofs.

> [!def] Contradiction proof {#def:contradiction-proof}
> A contradiction proof proves a statement by assuming its negation and deriving
> an explicit impossible pair, such as both `R` and `not R`.

The contradiction must be named. It may be a parity clash, membership and
nonmembership in the same set, an integer forced between two consecutive
integers, or direct conflict with a theorem already proved.

> [!def] Quantified negation {#def:quantified-negation}
> A quantified negation is the exact negation of a quantified target, with
> quantifiers switched and the final predicate negated.

For contradiction, the first line must assume the true negation of the target.
The negation of "for every `x in A`, `P(x)`" is "there exists `x in A` such
that not `P(x)`." The negation of "there exists `x in A` such that `P(x)`" is
"for every `x in A`, not `P(x)`." Nested statements are negated one quantifier
at a time.

> [!thm] Indirect proof test {#thm:contrapositive-and-contradiction-test}
> A contrapositive proof is valid when it proves `not Q -> not P` for the
> original implication `P -> Q`. A contradiction proof is valid when it assumes
> the actual negation of the target and derives an explicit contradiction.
> [!proof]
> The implication `P -> Q` and `not Q -> not P` have the same truth value, so
> proving the contrapositive proves the original implication. For
> contradiction, if assuming `not S` forces both a statement and its negation,
> then `not S` cannot hold. Therefore `S` must hold.

> [!example] Contrapositive parity proof {#ex:contrapositive-parity}
> **Problem.** Prove: if `n^2` is even, then `n` is even.
> **Setup.** The direct route is awkward. Prove the contrapositive: if `n` is
> not even, then `n^2` is not even.
> **Steps.**
> 1. Let `n` be an odd integer, so `n = 2k + 1` for some integer `k`.
> 2. Then `n^2 = (2k+1)^2 = 4k^2 + 4k + 1`.
> 3. Since `4k^2 + 4k + 1 = 2(2k^2+2k) + 1`, the square is odd.
> **Answer.** The contrapositive is true, so if `n^2` is even, then `n` is
> even.
> **Check.** The proof reaches `not P`, not the converse.

> [!example] Contradiction by incompatible membership {#ex:contradiction-membership}
> **Problem.** Prove that no set `A` has an element `x` with both `x in A` and
> `x notin A`.
> **Setup.** Assume the negation: some set and element have both properties.
> **Steps.**
> 1. Suppose there are `A` and `x` such that `x in A` and `x notin A`.
> 2. The statement `x notin A` is the negation of `x in A`.
> 3. Thus the assumption gives both a statement and its negation.
> **Answer.** The assumed situation is impossible, so no such `A` and `x`
> exist.
> **Check.** The contradiction is explicit: `x in A` and `x notin A`.

> [!example] Quantified negation for a contradiction proof {#ex:quantified-negation-setup}
> **Problem.** Write the negation of "for every integer `n`, if `n` is even,
> then `n^2` is even."
> **Setup.** A universal implication fails when one object satisfies the
> hypothesis and fails the conclusion.
> **Steps.**
> 1. Change "for every integer `n`" to "there exists an integer `n`."
> 2. Negate the implication by keeping the hypothesis true and making the
> conclusion false.
> 3. The negation is: there exists an integer `n` such that `n` is even and
> `n^2` is not even.
> **Answer.** The contradiction proof would assume one even integer whose
> square is not even.
> **Check.** The negation is not "every odd integer has odd square."

> [!example] Contradiction from parity {#ex:contradiction-parity-square}
> **Problem.** Prove by contradiction that no integer is both even and odd.
> **Setup.** Assume one integer has both forms and force an impossible equation.
> **Steps.**
> 1. Suppose `n=2a` and `n=2b+1` for integers `a` and `b`.
> 2. Then `2a=2b+1`, so `2(a-b)=1`.
> 3. The left side is even, but `1` is odd.
> **Answer.** No integer is both even and odd.
> **Check.** The contradiction is a parity clash in the same integer equation.

> [!example] Contradiction from irrationality {#ex:contradiction-irrational-square-root-two}
> **Problem.** Prove by contradiction that there is no rational number whose
> square is `2`.
> **Setup.** Assume a reduced fraction exists, then force both numerator and
> denominator to be even.
> **Steps.**
> 1. Suppose `(a/b)^2=2` with integers `a,b`, `b != 0`, and the fraction
> `a/b` reduced.
> 2. Then `a^2=2b^2`, so `a^2` is even, hence `a` is even. Write `a=2k`.
> 3. Substituting gives `4k^2=2b^2`, so `b^2=2k^2`; hence `b` is even.
> 4. Both `a` and `b` are even, contradicting that `a/b` was reduced.
> **Answer.** No rational number squares to `2`.
> **Check.** The contradiction is not just "impossible"; it is the clash
> between reduced form and a common factor `2`.

> [!example] Choosing direct, contrapositive, or contradiction {#ex:indirect-method-choice}
> **Problem.** For "if `n^2` is even, then `n` is even," choose a proof method.
> **Setup.** Compare the first legal move for each method.
> **Steps.**
> 1. Direct proof starts with `n^2=2k`, which does not immediately reveal the
> parity of `n`.
> 2. Contrapositive starts with `n` odd, which expands cleanly as `n=2k+1`.
> 3. Contradiction would assume `n^2` even and `n` odd, then use the odd-square
> computation to clash with evenness.
> **Answer.** Contrapositive is the cleanest route; contradiction also works if
> the incompatible pair is named.
> **Check.** The method choice is based on what the hypothesis expands into.

## Practice

1. Write the contrapositive of a conditional statement and identify the
   converse and inverse as different statements.
2. Prove a parity implication by contrapositive.
3. Set up a contradiction proof by writing the exact negation of the target.
4. Diagnose a proof that claims contradiction without naming the incompatible
   pair.
5. Negate a nested quantified statement before starting an indirect proof.
6. Prove an irrationality or divisibility impossibility by contradiction while
   naming the exact incompatible pair.
7. Choose among direct, contrapositive, and contradiction for a parity claim,
   and justify the first legal move.

## Replies

To the first objection: contrapositive is equivalent to the original
conditional, while converse and inverse are different claims. To the second:
contradiction is useful, but a direct proof is clearer when the hypothesis
already points to the conclusion. To the third: "impossible" is not enough; a
contradiction proof must display the incompatible statements.

---
title: Relations And Equivalence
status: tested
sources:
  - proof-and-sets-repo-derived ch.8
kg_deps:
  def:relations-and-equivalence:
    - def:relation
  def:equivalence-relation:
    - def:relations-and-equivalence
  def:equivalence-class:
    - def:equivalence-relation
  def:partition:
    - def:equivalence-class
  def:well-defined-on-classes:
    - def:equivalence-class
  thm:relations-and-equivalence-test:
    - def:equivalence-relation
    - def:equivalence-class
exports:
  - def:relations-and-equivalence
  - def:equivalence-relation
  - def:equivalence-class
  - def:partition
  - def:well-defined-on-classes
  - thm:relations-and-equivalence-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

When does a relation behave like equality for a chosen purpose?

## Objections

One objection says that a relation is just a table of pairs and has no proof
content. Another says that checking a few related pairs is enough to prove
equivalence. A third says that equivalence classes are only new notation for
the same old elements.

## On The Contrary

An equivalence relation acts like equality only after reflexive, symmetric, and
transitive behavior have all been proved.

## Main Answer

> [!def] Relations and equivalence {#def:relations-and-equivalence}
> A relation on a set `A` is a set of ordered pairs from `A x A`; equivalence
> theory studies when such a relation groups elements that should be treated as
> the same for a chosen purpose.

Write `a ~ b` when `(a,b)` belongs to the relation. This notation is compact,
but it is still a membership statement about ordered pairs.

> [!def] Equivalence relation {#def:equivalence-relation}
> A relation `~` on `A` is an equivalence relation when it is reflexive,
> symmetric, and transitive.

Reflexive means `a ~ a` for every `a in A`. Symmetric means that `a ~ b`
implies `b ~ a`. Transitive means that `a ~ b` and `b ~ c` imply `a ~ c`.
All three are universal claims and need arbitrary-element proofs.

> [!def] Equivalence class {#def:equivalence-class}
> The equivalence class of `a`, written `[a]`, is the set of all elements of
> `A` related to `a`.

The class `[a]` is a set, not a single element. If `b in [a]`, then `b ~ a`.
For an equivalence relation, related representatives determine the same class.

> [!def] Partition {#def:partition}
> A partition of `A` is a collection of nonempty subsets of `A` that cover `A`
> and do not overlap except by being equal.

Equivalence relations and partitions carry the same information: a relation
tells which elements belong together, and the partition records the resulting
blocks.

> [!def] Well-defined on classes {#def:well-defined-on-classes}
> A rule on equivalence classes is well-defined when its output does not depend
> on which representative of a class is chosen.

This is the main bookkeeping issue in quotient-style arguments. If `[a]=[a']`,
then any class-level rule must give the same result from `a` as from `a'`.

> [!thm] Equivalence relation test {#thm:relations-and-equivalence-test}
> To prove that `~` is an equivalence relation, prove reflexivity, symmetry,
> and transitivity separately. To use equivalence classes, show that class
> membership is controlled by the relation.
> [!proof]
> The three properties are independent obligations in the definition, so a
> proof must establish each one. Once they hold, if `b in [a]`, then `b ~ a`;
> symmetry and transitivity let any element related to one representative be
> related to another related representative. Thus related representatives have
> the same class, and unrelated classes do not overlap.

> [!example] Congruence modulo three {#ex:equivalence-mod-three}
> **Problem.** On the integers, define `a ~ b` when `a-b` is divisible by `3`.
> Prove that this is an equivalence relation.
> **Setup.** Check reflexive, symmetric, and transitive separately.
> **Steps.**
> 1. Reflexive: `a-a = 0`, and `0` is divisible by `3`.
> 2. Symmetric: if `a-b = 3k`, then `b-a = -3k = 3(-k)`.
> 3. Transitive: if `a-b = 3k` and `b-c = 3j`, then `a-c = 3(k+j)`.
> **Answer.** The relation is reflexive, symmetric, and transitive.
> **Check.** Each property uses arbitrary integers, not sample pairs.

> [!example] Class equality {#ex:equivalence-class-equality}
> **Problem.** For an equivalence relation, explain why `a ~ b` implies
> `[a] = [b]`.
> **Setup.** Prove double containment of the two classes.
> **Steps.**
> 1. Let `x in [a]`, so `x ~ a`.
> 2. Since `a ~ b`, transitivity gives `x ~ b`, so `x in [b]`.
> 3. For the reverse containment, let `y in [b]`, so `y ~ b`. Symmetry turns
> `a ~ b` into `b ~ a`, and transitivity gives `y ~ a`, so `y in [a]`.
> **Answer.** The two classes are equal.
> **Check.** The forward containment uses transitivity; the reverse containment
> explicitly uses symmetry before transitivity.

> [!example] A relation that fails equivalence {#ex:failed-equivalence-relation}
> **Problem.** On `{1,2,3}`, define `a ~ b` when `a < b`. Is this an
> equivalence relation?
> **Setup.** Check reflexive, symmetric, and transitive.
> **Steps.**
> 1. Reflexive fails because `1 < 1` is false.
> 2. Symmetric fails because `1 < 2` but not `2 < 1`.
> 3. Transitivity happens to hold for `<`, but all three properties are needed.
> **Answer.** The relation is not an equivalence relation.
> **Check.** One missing required property is enough to fail equivalence.

> [!example] Partition from an equivalence relation {#ex:partition-from-equivalence}
> **Problem.** On `{1,2,3,4,5}`, let `a ~ b` mean `a` and `b` have the same
> parity. Build the partition.
> **Setup.** Collect elements into equivalence classes.
> **Steps.**
> 1. `[1]={1,3,5}` because these elements are odd.
> 2. `[2]={2,4}` because these elements are even.
> 3. These two classes are nonempty, disjoint, and cover the set.
> **Answer.** The partition is `{{1,3,5},{2,4}}`.
> **Check.** Every element appears in exactly one block.

> [!example] Representative independence {#ex:representative-independence}
> **Problem.** On integers modulo `3`, define `F([a])` to be the remainder of
> `a` after division by `3`. Explain why this is well-defined.
> **Setup.** Show related representatives give the same output.
> **Steps.**
> 1. If `[a]=[b]`, then `a ~ b`, so `a-b` is divisible by `3`.
> 2. Divisibility of `a-b` by `3` means `a` and `b` have the same remainder
> modulo `3`.
> 3. Therefore choosing `a` or `b` gives the same value of `F`.
> **Answer.** `F` is well-defined on congruence classes modulo `3`.
> **Check.** The proof checks independence from the representative.

## Practice

1. Check whether a relation is reflexive, symmetric, and transitive.
2. Give a counterexample showing that one missing property breaks equivalence.
3. Prove that related representatives have equal equivalence classes.
4. Build the partition associated to a small equivalence relation.
5. Prove a simple rule on equivalence classes is well-defined.
6. Give a non-equivalence relation and name exactly which property fails.

## Replies

To the first objection: a relation is a set, but its properties are proof
obligations. To the second: examples cannot prove universal relation
properties. To the third: an equivalence class is a set of related elements,
and changing representatives is a theorem, not a notational accident.

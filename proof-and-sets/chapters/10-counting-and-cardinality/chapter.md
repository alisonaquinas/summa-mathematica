---
title: Counting And Cardinality
status: tested
sources:
  - proof-and-sets-repo-derived ch.10
kg_deps:
  def:counting-and-cardinality:
    - def:function
  def:bijection:
    - def:counting-and-cardinality
  def:injection:
    - def:function
  def:surjection:
    - def:function
  def:countable-set:
    - def:bijection
  thm:counting-and-cardinality-test:
    - def:bijection
    - def:injection
    - def:surjection
    - def:countable-set
exports:
  - def:counting-and-cardinality
  - def:bijection
  - def:injection
  - def:surjection
  - def:countable-set
  - thm:counting-and-cardinality-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How can two sets be the same size when their elements look different?

## Objections

One objection says that cardinality is just counting one by one. Another says
that an infinite proper subset must always be smaller than the whole set. A
third says that a diagonal argument is only a clever example, not a proof
against every possible list.

## On The Contrary

Cardinality comparisons are proved by maps: bijections show equal size,
injections show no larger than, and diagonal arguments show that no list can
capture a set.

## Main Answer

> [!def] Counting and cardinality {#def:counting-and-cardinality}
> Cardinality is the size of a set as measured by the existence of maps between
> sets, especially bijections, injections, and surjections.

Finite counting often assigns one number to a set. Cardinality keeps the same
idea but makes the comparison method explicit enough to handle infinite sets.

> [!def] Bijection {#def:bijection}
> A bijection from `A` to `B` is a function that pairs every element of `A`
> with exactly one element of `B` and every element of `B` with exactly one
> element of `A`.

To prove two sets have the same cardinality, define a candidate function, prove
it is well-defined, prove it is one-to-one, and prove it is onto.

> [!def] Injection {#def:injection}
> An injection from `A` to `B` is a function that never sends two different
> elements of `A` to the same element of `B`.

An injection is evidence that `A` is no larger than `B`.

> [!def] Surjection {#def:surjection}
> A surjection from `A` to `B` is a function whose image is all of `B`.

Surjections are useful when each target object can be named by at least one
input object.

> [!def] Countable set {#def:countable-set}
> A set is countable when its elements can be listed by the natural numbers,
> possibly with a finite list or an infinite sequence.

The positive even integers are countable because `n -> 2n` is a bijection from
positive integers to positive even integers. An infinite set can therefore have
the same cardinality as a proper subset.

> [!thm] Cardinality proof test {#thm:counting-and-cardinality-test}
> A cardinality proof is complete when it states the comparison goal, chooses
> the correct map or listing strategy, proves the needed function properties,
> and checks that no element is missed or counted twice.
> [!proof]
> A bijection gives exact pairing, so it proves equal cardinality. An injection
> prevents collisions, so it proves the domain has no more elements than the
> codomain. A surjection covers every target element, so it proves the codomain
> is no larger than the domain. For uncountability, a diagonal proof assumes an
> arbitrary list and constructs an element different from every listed entry.

> [!example] Even integers are countable {#ex:even-integers-countable}
> **Problem.** Prove that the positive even integers are countable.
> **Setup.** Build a bijection from positive integers to positive even
> integers.
> **Steps.**
> 1. Define `f(n)=2n`.
> 2. If `f(a)=f(b)`, then `2a=2b`, so `a=b`; the function is injective.
> 3. If `m` is a positive even integer, then `m=2n` for some positive integer
> `n`, so `m=f(n)`; the function is surjective.
> **Answer.** The positive even integers are countable.
> **Check.** The proof supplies the map and both function properties.

> [!example] Diagonal proof template {#ex:diagonal-template}
> **Problem.** Explain why all infinite binary sequences cannot be listed in a
> sequence `s1, s2, s3, ...`.
> **Setup.** Assume a list exists and build a sequence that escapes it.
> **Steps.**
> 1. Look at the nth digit of the nth listed sequence.
> 2. Define a new sequence whose nth digit is the opposite of that digit.
> 3. The new sequence differs from the nth listed sequence in position `n`.
> **Answer.** The new sequence is not anywhere on the list, contradicting that
> the list was complete.
> **Check.** The construction defeats every row, not just the first few rows.

## Practice

1. Classify a counting problem by whether order matters and whether repetition
   is allowed.
2. Prove two finite sets have the same size by building a bijection.
3. Prove a countably infinite set is countable by giving a listing or explicit
   bijection.
4. Outline a diagonal argument and identify why the constructed object escapes
   every listed entry.

## Replies

To the first objection: finite counting is one part of cardinality, but maps
are the proof mechanism. To the second: infinite sets can be equinumerous with
proper subsets. To the third: diagonalization is universal because it builds an
object that differs from the nth listed object at the nth test position.

---
title: Set Operations
status: tested
sources:
  - proof-and-sets-repo-derived ch.7
kg_deps:
  def:set-operations:
    - def:set
    - def:element
  def:union:
    - def:set-operations
  def:intersection:
    - def:set-operations
  def:set-difference:
    - def:set-operations
  def:complement:
    - def:set-operations
  def:indexed-family:
    - def:set-operations
  thm:set-operations-test:
    - def:union
    - def:intersection
    - def:set-difference
    - def:complement
exports:
  - def:set-operations
  - def:union
  - def:intersection
  - def:set-difference
  - def:complement
  - def:indexed-family
  - thm:set-operations-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do set operations become proof rules rather than just symbols?

## Objections

One objection says that union, intersection, complement, and difference are
best understood by pictures alone. Another says that set identities can be
proved by checking a few sample elements. A third says that De Morgan's laws
are formulas to memorize rather than membership statements to prove.

## On The Contrary

Every set operation is governed by the membership test for the set it produces.

## Main Answer

> [!def] Set operations {#def:set-operations}
> Set operations build new sets from old sets by giving a membership rule for
> the new set.

Pictures can suggest the rule, but proofs use the rule. When proving an
identity between two sets, the reliable method is still double containment:
start with an arbitrary element of one side and translate membership until the
other side is reached.

> [!def] Union {#def:union}
> The union `A union B` is the set of objects that belong to `A` or belong to
> `B`.

> [!def] Intersection {#def:intersection}
> The intersection `A intersect B` is the set of objects that belong to both
> `A` and `B`.

> [!def] Set difference {#def:set-difference}
> The difference `A \ B` is the set of objects that belong to `A` and do not
> belong to `B`.

> [!def] Complement {#def:complement}
> Relative to a declared universal set `U`, the complement of `A` is the set of
> objects in `U` that do not belong to `A`.

The universal set matters. Without it, the phrase "not in `A`" has no declared
range of possible objects.

> [!def] Indexed family {#def:indexed-family}
> An indexed family of sets is a collection `{A_i : i in I}` whose sets are
> named by indices from an index set `I`.

The indexed union `union_{i in I} A_i` contains `x` when `x in A_i` for at least
one index `i`. The indexed intersection `intersect_{i in I} A_i` contains `x`
when `x in A_i` for every index `i`. These are quantifier statements about
membership.

> [!thm] Set operations test {#thm:set-operations-test}
> A proof involving set operations is complete when it translates membership in
> each operation into and, or, and not statements, then proves the required
> containment or equality from those translated statements.
> [!proof]
> The definitions of union, intersection, difference, and complement are all
> membership definitions. Therefore any element proof may replace membership in
> an operated set by the corresponding logical condition. If the translated
> condition proves membership in the target set, the containment follows. If
> this works in both directions, the set equality follows.

> [!example] Distributive law by membership {#ex:set-distributive-law}
> **Problem.** Prove `A intersect (B union C) = (A intersect B) union (A intersect C)`.
> **Setup.** Prove both containments by translating membership.
> **Steps.**
> 1. If `x in A intersect (B union C)`, then `x in A` and `x in B union C`.
> 2. Thus `x in A` and either `x in B` or `x in C`.
> 3. Hence either `x in A intersect B` or `x in A intersect C`.
> 4. Conversely, if `x in (A intersect B) union (A intersect C)`, then either
> `x in A intersect B` or `x in A intersect C`.
> 5. In the first case, `x in A` and `x in B`; in the second, `x in A` and
> `x in C`.
> 6. Therefore `x in A` and `x in B union C`, so `x in A intersect (B union C)`.
> **Answer.** The two sides have exactly the same elements.
> **Check.** The proof uses membership logic, not a diagram alone.

> [!example] De Morgan membership proof {#ex:de-morgan-complement}
> **Problem.** Relative to `U`, prove `(A union B)^c = A^c intersect B^c`.
> **Setup.** Translate complement and union.
> **Steps.**
> 1. `x in (A union B)^c` means `x in U` and `x notin A union B`.
> 2. That means `x in U`, `x notin A`, and `x notin B`.
> 3. Therefore `x in A^c` and `x in B^c`.
> 4. Conversely, if `x in A^c intersect B^c`, then `x in U`, `x notin A`, and
> `x notin B`.
> 5. Hence `x notin A union B`, so `x in (A union B)^c`.
> **Answer.** The two sets have the same elements.
> **Check.** The universal set is kept visible in the complement statement.

> [!example] Difference containment {#ex:difference-containment}
> **Problem.** Prove `A \ (B union C) subseteq A \ B`.
> **Setup.** Start with an arbitrary element of the left side.
> **Steps.**
> 1. Let `x in A \ (B union C)`.
> 2. Then `x in A` and `x notin B union C`.
> 3. Since `x notin B union C`, in particular `x notin B`.
> **Answer.** `x in A \ B`, so `A \ (B union C) subseteq A \ B`.
> **Check.** The proof uses the difference membership rule directly.

> [!example] Indexed union and intersection {#ex:indexed-family-membership}
> **Problem.** Let `A_n={n,n+1}` for positive integers `n`. Decide whether `3`
> lies in `union_n A_n` and in `intersect_n A_n`.
> **Setup.** Union asks for some index. Intersection asks for every index.
> **Steps.**
> 1. Since `3 in A_2={2,3}`, `3 in union_n A_n`.
> 2. But `3 notin A_4={4,5}`.
> 3. Therefore `3 notin intersect_n A_n`.
> **Answer.** `3` is in the indexed union but not in the indexed intersection.
> **Check.** The union witness is one index; the intersection failure is one
> counterindex.

## Practice

1. Translate membership in a union, intersection, difference, and complement.
2. Prove a set containment involving difference.
3. Prove one De Morgan law by double containment.
4. Diagnose a proposed proof that relies only on a Venn diagram.
5. Translate membership in an indexed union and indexed intersection.
6. Prove a containment involving set difference.

## Replies

To the first objection: pictures are useful guides, but membership statements
carry the proof. To the second: examples do not prove set identities because an
identity claims equality for all elements. To the third: De Morgan's laws are
not isolated slogans; they are consequences of negating "or" and "and" inside
membership tests.

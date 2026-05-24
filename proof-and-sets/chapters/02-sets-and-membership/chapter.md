---
title: Sets and Membership
status: tested
sources:
  - proof-and-sets-repo-derived ch.2
kg_deps:
  def:set:
    - def:statement
  def:element:
    - def:set
  def:set-builder-notation:
    - def:set
    - def:element
  def:subset:
    - def:set
    - def:element
  def:empty-set:
    - def:set
  def:power-set:
    - def:set
  def:cartesian-product:
    - def:set
  thm:set-equality-test:
    - def:subset
exports:
  - def:set
  - def:element
  - def:set-builder-notation
  - def:subset
  - def:empty-set
  - def:power-set
  - def:cartesian-product
  - thm:set-equality-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

What does it mean to know a set?

## Objections

One objection says that a set is known only when all its elements are listed.
Another says that set notation is merely decorative language for ordinary
collections. A third says that subset proofs should be checked by drawing a
picture or trying a few examples.

## On The Contrary

Many useful sets are too large to list, but their membership test can still be
clear enough to support a proof.

## Main Answer

> [!def] Set {#def:set}
> A set is an object whose elements are determined by a membership test.

The word "test" is doing real work. A description such as "nice numbers" is not
a usable set description until the reader can decide, for each candidate object,
whether it belongs. A finite set can be given by a list, as in `{2,4,6}`. A
larger set is usually given by a property, as in
`{n in Z : n is divisible by 3}`.

> [!def] Element {#def:element}
> An element of a set is an object that passes the set's membership test.

The notation `x in A` means that `x` is an element of `A`. The notation
`x notin A` means that `x` fails the membership test for `A`. These are
statements, so they can be true or false and can appear inside proofs.

> [!def] Set-builder notation {#def:set-builder-notation}
> Set-builder notation describes a set by naming a universe of possible
> objects and a condition those objects must satisfy.

For example,

`A = {n in Z : n = 4k + 1 for some k in Z}`

means that an object belongs to `A` exactly when it is an integer and it has the
form `4k + 1`. A proof may use either direction: if `n in A`, then
`n = 4k + 1` for some integer `k`; if `n = 4k + 1` for some integer `k`, then
`n in A`.

> [!def] Subset {#def:subset}
> A set `A` is a subset of a set `B`, written `A subseteq B`, when every
> element of `A` is also an element of `B`.

The standard proof of `A subseteq B` starts: "Let `x in A` be arbitrary." The
word arbitrary prevents the proof from checking only a favorite example. The
proof must then use the membership rule for `A` to show that the same `x`
passes the membership rule for `B`.

> [!def] Empty set {#def:empty-set}
> The empty set is the set with no elements.

The empty set is written `emptyset` or `{}`. A statement of the form
`emptyset subseteq A` is true for every set `A`, because there is no element of
`emptyset` that could fail to belong to `A`.

Extensionality is the background rule for all set equality: a set is determined
by its elements. The order of listing and repeated listing do not matter, so
`{1,2,2,3} = {3,2,1}`. What matters is exactly which membership tests are true.

> [!def] Power set {#def:power-set}
> The power set of `A`, written `P(A)`, is the set of all subsets of `A`.

If `A = {1,2}`, then `P(A) = {emptyset, {1}, {2}, {1,2}}`. Notice the change in
level: elements of `P(A)` are themselves sets. Thus `{1} in P(A)`, while
`1 notin P(A)`.

> [!def] Cartesian product {#def:cartesian-product}
> The Cartesian product `A x B` is the set of all ordered pairs `(a,b)` with
> `a in A` and `b in B`.

Ordered pairs remember order. If `1 != 2`, then `(1,2) != (2,1)`. Cartesian
products supply the language for relations and functions.

### Boundary: Membership Tests Are Not Unrestricted Comprehension

The phrase "membership test" is a teaching tool, not permission to form every
collection described by any sentence. Russell's paradox comes from asking for
the collection of all sets that do not contain themselves. If that collection
contains itself, it should not; if it does not contain itself, it should. This
book stays in ordinary proof-level set language, but the warning matters:
declare a universe or build sets from accepted operations such as subsets,
power sets, unions, and Cartesian products.

> [!thm] Set equality test {#thm:set-equality-test}
> Sets `A` and `B` are equal if and only if `A subseteq B` and `B subseteq A`.
> [!proof]
> If `A = B`, then the two set names have the same elements, so every element
> of either set lies in the other. Conversely, suppose `A subseteq B` and
> `B subseteq A`. If `x in A`, then the first inclusion gives `x in B`. If
> `x in B`, then the second inclusion gives `x in A`. Thus the two membership
> tests accept exactly the same objects, so the sets are equal.

> [!example] Membership from a rule {#ex:set-membership-test}
> **Problem.** Let `A = {n in Z : n = 4k + 1 for some k in Z}`. Decide whether
> `9`, `10`, and `13` belong to `A`.
> **Setup.** Check each candidate against the same membership rule.
> **Steps.**
> 1. `9 = 4 * 2 + 1`, so `9 in A`.
> 2. `10` cannot be written as `4k + 1` with integer `k`, so `10 notin A`.
> 3. `13 = 4 * 3 + 1`, so `13 in A`.
> **Answer.** `9` and `13` belong to `A`; `10` does not.
> **Check.** Each decision uses the declared rule, not a visual pattern.

> [!example] Subset proof by an arbitrary element {#ex:subset-proof}
> **Problem.** Prove `{n in Z : n = 6k for some k in Z} subseteq {n in Z : n = 3j for some j in Z}`.
> **Setup.** Start with an arbitrary element of the first set and show it has
> the form required by the second set.
> **Steps.**
> 1. Let `x` belong to the first set.
> 2. Then `x = 6k` for some `k in Z`.
> 3. Since `6k = 3(2k)` and `2k in Z`, `x` has the form `3j`.
> **Answer.** Every element of the first set belongs to the second, so the
> first set is a subset of the second.
> **Check.** The proof did not choose a special multiple of `6`; it used an
> arbitrary element.

> [!example] Power set and Cartesian product {#ex:power-set-cartesian-product}
> **Problem.** Let `A={0,1}` and `B={x,y}`. List `P(A)` and `A x B`.
> **Setup.** For `P(A)`, list subsets of `A`. For `A x B`, pair each element of
> `A` with each element of `B`.
> **Steps.**
> 1. The subsets of `A` are `emptyset`, `{0}`, `{1}`, and `{0,1}`.
> 2. The ordered pairs in `A x B` are `(0,x)`, `(0,y)`, `(1,x)`, and `(1,y)`.
> 3. `{0} in P(A)`, but `{0}` is not an ordered pair in `A x B`.
> **Answer.** `P(A)={emptyset,{0},{1},{0,1}}` and `A x B={(0,x),(0,y),(1,x),(1,y)}`.
> **Check.** The two constructions have four elements here, but their elements
> are different kinds of objects.

## Practice

1. Decide membership in a set-builder description, and state the exact test
   used for each candidate.
2. Prove a subset relation by starting with an arbitrary element.
3. Prove a set equality by proving both containments separately.
4. Find the error in a proposed subset proof that checks only two examples.
5. List a small power set and explain which objects are elements of it.
6. List a small Cartesian product and identify why order matters.
7. Rewrite an unrestricted set-builder description with a declared universe,
   or explain why it is unsafe.

## Replies

To the first objection: listing is only one way to give a membership test. To
the second: notation is not decoration; it records the membership decisions
that make proofs possible. To the third: examples can suggest a subset claim,
but only an arbitrary-element proof establishes it.

---
title: Orders
status: tested
sources:
  - proof-and-sets-repo-derived ch.9
kg_deps:
  def:orders:
    - def:relation
  def:partial-order:
    - def:orders
  def:total-order:
    - def:partial-order
  def:extremal-elements:
    - def:partial-order
  def:bounds:
    - def:partial-order
  def:chain:
    - def:partial-order
  def:hasse-diagram:
    - def:partial-order
  def:well-order:
    - def:total-order
  thm:orders-test:
    - def:partial-order
    - def:total-order
    - def:extremal-elements
exports:
  - def:orders
  - def:partial-order
  - def:total-order
  - def:extremal-elements
  - def:bounds
  - def:chain
  - def:hasse-diagram
  - def:well-order
  - thm:orders-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does an order relation organize a set?

## Objections

One objection says that every order must look like the usual order on numbers.
Another says that a Hasse diagram proves the order properties by itself. A
third says that "minimal" and "least" mean the same thing.

## On The Contrary

An order is a relation with specific proof obligations, and partial orders need
not compare every pair of elements.

## Main Answer

> [!def] Orders {#def:orders}
> Order theory studies relations that compare elements by a rule such as
> `<=`, divisibility, or subset containment.

The same set can carry several orders. On subsets of `{1,2,3}`, containment is
an order. On positive integers, divisibility is an order. These orders do not
behave exactly like the number line.

> [!def] Partial order {#def:partial-order}
> A partial order on a set `A` is a relation that is reflexive,
> antisymmetric, and transitive.

Reflexive means `a <= a`. Antisymmetric means that if `a <= b` and `b <= a`,
then `a = b`. Transitive means that if `a <= b` and `b <= c`, then `a <= c`.
The word partial allows some elements to be incomparable.

> [!def] Total order {#def:total-order}
> A total order is a partial order in which every pair of elements is
> comparable.

For any `a` and `b`, a total order has `a <= b` or `b <= a`. Containment among
subsets is usually not total: `{1}` and `{2}` are incomparable.

> [!def] Extremal elements {#def:extremal-elements}
> In a partially ordered set, a least element is below every element, while a
> minimal element has no strictly smaller element below it. Greatest and
> maximal are dual notions.

A least element is automatically minimal, but a minimal element need not be
least. A poset can have several minimal elements.

> [!def] Bounds {#def:bounds}
> For a subset `S` of a poset, an upper bound is an element above every element
> of `S`, and a lower bound is an element below every element of `S`.

A least upper bound is an upper bound that is below every other upper bound.
It need not belong to the subset being bounded.

> [!def] Chain {#def:chain}
> A chain in a poset is a subset whose elements are pairwise comparable.

Chains are the parts of a partial order that behave like a line. A whole poset
can contain many chains without being total.

> [!def] Hasse diagram {#def:hasse-diagram}
> A Hasse diagram draws a finite partial order by showing cover relations and
> omitting reflexive and transitive edges.

An element `y` covers `x` when `x < y` and no element sits strictly between
them. The diagram is a compact record of the relation after the order has been
verified.

> [!def] Well order {#def:well-order}
> A well order is a total order in which every nonempty subset has a least
> element.

Every finite total order is a well order. The usual order on the integers is
not a well order because the nonempty subset of all negative integers has no
least element.

> [!thm] Order verification test {#thm:orders-test}
> To prove that a relation is a partial order, prove reflexivity,
> antisymmetry, and transitivity. To prove it is total, add comparability for
> every pair. To analyze extremal elements, distinguish global comparison from
> absence of smaller or larger neighbors.
> [!proof]
> The first sentence is exactly the definition of partial order. A total order
> adds the universal comparability condition. For extremal elements, "least"
> and "greatest" quantify over all elements, while "minimal" and "maximal"
> rule out strict improvement. These are different logical tests, so they must
> be checked separately.

> [!example] Divisibility as a partial order {#ex:divisibility-order}
> **Problem.** On positive integers, define `a <= b` to mean `a` divides `b`.
> Show that this is a partial order.
> **Setup.** Check reflexive, antisymmetric, and transitive.
> **Steps.**
> 1. Reflexive: `a` divides `a` because `a = a * 1`.
> 2. Antisymmetric: if `a` divides `b` and `b` divides `a`, then positive
> integers force `a = b`.
> 3. Transitive: if `b = ak` and `c = bj`, then `c = a(kj)`.
> **Answer.** Divisibility is a partial order on positive integers.
> **Check.** It is not total, since neither `2` divides `3` nor `3` divides `2`.

> [!example] Minimal is not least {#ex:minimal-not-least}
> **Problem.** In the containment order on `{{1},{2},{1,2}}`, identify minimal
> and least elements.
> **Setup.** Compare sets by subset containment.
> **Steps.**
> 1. `{1}` has no listed proper subset below it, so it is minimal.
> 2. `{2}` also has no listed proper subset below it, so it is minimal.
> 3. No one listed set is contained in both `{1}` and `{2}`.
> **Answer.** There are two minimal elements and no least element.
> **Check.** Minimal means no smaller neighbor; least means below all elements.

> [!example] Bounds in a subset order {#ex:bounds-subset-order}
> **Problem.** In `P({1,2,3})` ordered by subset, find upper bounds and the
> least upper bound of `S={{1},{2}}`.
> **Setup.** An upper bound must contain every set in `S`.
> **Steps.**
> 1. Any upper bound must contain `1` and `2`.
> 2. `{1,2}` and `{1,2,3}` are upper bounds.
> 3. `{1,2}` is contained in every upper bound of `S`.
> **Answer.** The least upper bound is `{1,2}`.
> **Check.** It is an upper bound, and it is below the other upper bounds.

> [!example] Reading a Hasse diagram {#ex:hasse-diagram-covers}
> **Problem.** For divisibility on `{1,2,3,6}`, list the cover relations and
> identify least and greatest elements.
> **Setup.** A cover has no listed element strictly between the two endpoints.
>
> ```text
>     6
>    / \
>   2   3
>    \ /
>     1
> ```
>
> **Steps.**
> 1. `1` is covered by `2` and by `3`.
> 2. `2` and `3` are each covered by `6`.
> 3. `1` divides every listed element, and every listed element divides `6`.
> **Answer.** Covers are `1<2`, `1<3`, `2<6`, `3<6`; least element is `1` and
> greatest element is `6`.
> **Check.** The transitive comparisons `1<6` are omitted from the Hasse
> diagram.

> [!example] Failing antisymmetry {#ex:failing-antisymmetry}
> **Problem.** On people, define `a <= b` to mean "`a` and `b` have the same
> birthday." Is this a partial order?
> **Setup.** Test antisymmetry.
> **Steps.**
> 1. Two different people can have the same birthday.
> 2. Then `a <= b` and `b <= a` both hold.
> 3. But `a != b`.
> **Answer.** This relation is not a partial order.
> **Check.** The failed property is antisymmetry.

## Practice

1. Verify that a relation is a partial order.
2. Find incomparable elements to show that a partial order is not total.
3. Read a small Hasse diagram by listing covers, minimal elements, and maximal
   elements.
4. Distinguish least from minimal and greatest from maximal in examples.
5. Find upper bounds, lower bounds, least upper bounds, and greatest lower
   bounds in a small poset.
6. Read cover relations from a Hasse diagram.
7. Decide whether a total order is a well order by testing nonempty subsets.

## Replies

To the first objection: number order is only one example. To the second: a
diagram summarizes a relation after the relation has been checked; it does not
replace the proof of reflexivity, antisymmetry, and transitivity. To the third:
least is global, while minimal is local.

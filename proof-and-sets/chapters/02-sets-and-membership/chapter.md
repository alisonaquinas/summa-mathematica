---
title: Sets and Membership
status: tested
sources:
  - proof-and-sets-repo-derived §sets
  - book-of-proof §boundary
kg_deps:
  - 01-mathematical-speech#def:statement
exports:
  - def:set
  - def:subset
  - thm:set-equality-test
---

<!-- markdownlint-disable MD028 -->

## Question

What does it mean to know a set?

## Objections

One objection says that a set is known only when all its elements are listed.
Another says that set notation is decorative language for ordinary collections.

## On The Contrary

Many useful sets are too large to list, but their membership test can still be
clear.

## Main Answer

> [!def] Set {#def:set}
> A set is an object whose elements are determined by a membership test.

For a finite set such as `{2, 4, 6}`, the test can be a list. For a larger set,
the test can be a property: "an integer divisible by 3" describes a set even
though the elements continue without end.

> [!def] Subset {#def:subset}
> A set `A` is a subset of a set `B` when every element of `A` is also an
> element of `B`.

> [!thm] Set equality test {#thm:set-equality-test}
> Sets `A` and `B` are equal exactly when `A` is a subset of `B` and `B` is a
> subset of `A`.
> [!proof]
> If the sets are equal, then they have the same elements, so each one is a
> subset of the other. Conversely, if every element of `A` lies in `B` and every
> element of `B` lies in `A`, then there is no element belonging to one set and
> not the other. Thus the membership tests identify the same elements.

> [!example] Membership test {#ex:set-membership-test}
> **Problem.** Let `A` be the set of integers between 1 and 20 that leave
> remainder 1 when divided by 4. Decide whether 9, 10, and 13 belong to `A`.
> **Setup.** Check each number against the same membership rule.
> **Steps.**
> 1. `9 = 4 * 2 + 1`, so 9 belongs.
> 2. `10 = 4 * 2 + 2`, so 10 does not belong.
> 3. `13 = 4 * 3 + 1`, so 13 belongs.
> **Answer.** 9 and 13 are in `A`; 10 is not.
> **Check.** Each decision uses the declared remainder test.

## Replies

To the first objection: listing is only one way to give a membership test. To
the second: notation is not decoration; it compresses the membership decisions
that make subset and equality arguments possible.

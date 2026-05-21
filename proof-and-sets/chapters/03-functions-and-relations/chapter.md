---
title: Functions and Relations
status: tested
sources:
  - proof-and-sets-repo-derived §functions
  - book-of-proof §boundary
kg_deps:
  - 02-sets-and-membership#def:set
exports:
  - def:function
  - def:image
  - def:relation
---

<!-- markdownlint-disable MD028 -->

## Question

When does a rule between two sets deserve to be called a function?

## Objections

One objection says that any formula is automatically a function. Another says
that relations are unnecessary once functions are available.

## On The Contrary

A formula without declared inputs and outputs is incomplete, and many useful
comparisons allow more than one output.

## Main Answer

> [!def] Function {#def:function}
> A function from a set `A` to a set `B` assigns each element of `A` exactly one
> element of `B`.

The set `A` is the domain. The set `B` is the codomain. The word "exactly" does
two jobs: every input must receive an output, and no input may receive two
different outputs.

> [!def] Image {#def:image}
> The image of a subset `S` of the domain is the set of outputs assigned to
> elements of `S`.

> [!def] Relation {#def:relation}
> A relation from `A` to `B` is a set of ordered pairs whose first entries lie
> in `A` and whose second entries lie in `B`.

Every function can be viewed as a relation with a single second entry for each
first entry. A general relation may connect one input to several outputs, or to
none.

> [!example] Function check {#ex:function-check}
> **Problem.** Let `A = {red, blue, green}` and `B = {1, 2, 3}`. The rule sends
> red to 2, blue to 2, and green to 3. Is this a function from `A` to `B`?
> **Setup.** Check whether every input in `A` has exactly one output in `B`.
> **Steps.**
> 1. Red has one output, 2.
> 2. Blue has one output, 2.
> 3. Green has one output, 3.
> **Answer.** Yes, it is a function.
> **Check.** Repeated outputs are allowed; repeated outputs for one input are
> not.

## Replies

To the first objection: a formula still needs a domain and codomain before its
function claim is complete. To the second: relations are broader; they describe
connections that need not choose a single output.

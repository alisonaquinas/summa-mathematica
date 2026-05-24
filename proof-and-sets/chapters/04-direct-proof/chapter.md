---
title: Direct Proof
status: tested
sources:
  - proof-and-sets-repo-derived ch.4
kg_deps:
  def:direct-proof:
    - def:statement
  def:given-to-show-split:
    - def:direct-proof
  def:arbitrary-object:
    - def:direct-proof
  thm:direct-proof-test:
    - def:given-to-show-split
    - def:arbitrary-object
exports:
  - def:direct-proof
  - def:given-to-show-split
  - def:arbitrary-object
  - thm:direct-proof-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does a direct proof turn hypotheses into a conclusion?

## Objections

One objection says that a direct proof is just any proof that feels
straightforward. Another says that the writer should begin by manipulating the
conclusion until something familiar appears. A third says that checking several
examples is enough when the pattern is obvious.

## On The Contrary

A direct proof begins with the assumptions and moves by definitions, previously
proved facts, and valid algebra or membership reasoning until the target
statement is reached.

## Main Answer

> [!def] Direct proof {#def:direct-proof}
> A direct proof proves an implication by assuming the hypothesis and deriving
> the conclusion without changing the claim to its contrapositive or assuming a
> contradiction.

The usual target has the form "if `P`, then `Q`" or "for every object with
property `P`, property `Q` holds." The proof does not start by assuming `Q`.
It starts with an object satisfying `P`, unfolds the definitions in `P`, and
uses legal steps until the definition of `Q` is satisfied.

> [!def] Given-to-show split {#def:given-to-show-split}
> A given-to-show split rewrites a proof task into the assumptions that may be
> used and the conclusion that must be reached.

For the claim "if `n` is a multiple of `6`, then `n` is even," the split is:
given `n = 6k` for some integer `k`; show `n = 2m` for some integer `m`.
This split identifies the definitions that will actually be used.

> [!def] Arbitrary object {#def:arbitrary-object}
> An arbitrary object is a named object chosen only with the assumptions stated
> in the theorem, so that the finished argument applies to every such object.

If a theorem begins "for every integer `n`," a direct proof should introduce
an arbitrary integer `n`. Extra assumptions may be added only when they appear
in the hypothesis.

> [!thm] Direct proof test {#thm:direct-proof-test}
> A direct proof is complete when it identifies the arbitrary objects, states
> the usable assumptions, expands the needed definitions, and reaches the
> target conclusion by justified steps.
> [!proof]
> The arbitrary objects fix the scope of the theorem. The assumptions are the
> only starting facts allowed by the implication. Expanding definitions turns
> abstract words such as "subset," "divisible," or "even" into usable
> conditions. If each later step follows from these facts and the final line is
> exactly the target condition, then the proof establishes the implication for
> every allowed object.

> [!example] Divisibility direct proof {#ex:direct-proof-divisibility}
> **Problem.** Prove directly: if an integer `n` is divisible by `6`, then `n`
> is even.
> **Setup.** Split the claim into given and to-show parts.
> **Steps.**
> 1. Let `n` be an arbitrary integer divisible by `6`.
> 2. Then `n = 6k` for some integer `k`.
> 3. Since `6k = 2(3k)` and `3k` is an integer, `n` has the form `2m`.
> **Answer.** Therefore `n` is even.
> **Check.** The proof begins from the hypothesis and ends with the definition
> of even.

> [!example] Subset direct proof {#ex:direct-proof-subset}
> **Problem.** Prove directly: if `A subseteq B` and `B subseteq C`, then
> `A subseteq C`.
> **Setup.** To prove a subset statement, begin with an arbitrary element of
> the first set.
> **Steps.**
> 1. Let `x in A` be arbitrary.
> 2. Since `A subseteq B`, the element `x` lies in `B`.
> 3. Since `B subseteq C`, the element `x` lies in `C`.
> **Answer.** Every element of `A` lies in `C`, so `A subseteq C`.
> **Check.** The proof uses the subset hypotheses in order and never assumes
> the conclusion.

## Practice

1. Write the given-to-show split for a divisibility implication.
2. Prove directly that if `A subseteq B` and `x in A`, then `x in B`.
3. Diagnose a proof that starts by assuming the desired conclusion.
4. Convert a few checked examples into a valid arbitrary-object proof.

## Replies

To the first objection: direct proof is not a mood; it is a logical route from
hypothesis to conclusion. To the second: the conclusion guides the target but
is not an assumption. To the third: examples can suggest the claim, but a
direct proof must handle an arbitrary object satisfying the hypothesis.

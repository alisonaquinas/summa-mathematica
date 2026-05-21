---
title: Stacks And Queues
status: tested
sources:
  - data-structures-algorithms-repo-derived §4
kg_deps: []
exports:
  - def:data-structures-algorithms-stacks-and-queues
  - thm:data-structures-algorithms-stacks-and-queues-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner recognize the central idea of stacks and queues?

## Objections

One objection says that the topic is only a collection of procedures. Another
objection says that examples are enough and that definitions can wait.

## On The Contrary

A procedure is reliable only when the object it acts on has been named.

## Main Answer

> [!def] Stacks And Queues Anchor {#def:data-structures-algorithms-stacks-and-queues}
> The working idea of stacks and queues is the stable object or operation
> that this chapter teaches the learner to recognize and use.

The chapter develops the idea by separating the object, the allowed operation,
and the test that confirms a correct use. This gives the student a reusable
method rather than a memorized pattern.

> [!thm] Stacks And Queues Test {#thm:data-structures-algorithms-stacks-and-queues-test}
> A solution in this chapter is complete when it names the object, applies the
> allowed operation, and checks the result against the stated condition.
> [!proof]
> Naming fixes the object under discussion. Applying the operation produces the
> proposed result. Checking the result shows that the proposal satisfies the
> condition instead of merely resembling a familiar example.

> [!example] Original check {#ex:stacks-and-queues-check}
> **Problem.** Decide whether a proposed response correctly uses the chapter
> idea in a small constructed case.
> **Setup.** Identify the object, operation, and check.
> **Steps.**
> 1. Name the object.
> 2. Apply the operation.
> 3. Verify the condition.
> **Answer.** The response is correct exactly when all three parts are present.
> **Check.** The verification refers to the stated condition, not to source
> example wording.

## Replies

To the first objection: procedures are included, but they are organized by the
object they act on. To the second: examples help after the definition is stable;
without the definition, the example has no reusable target.

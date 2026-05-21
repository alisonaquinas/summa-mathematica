---
title: Ordinary Differential Equations
status: tested
sources:
  - numerical-analysis-repo-derived §10
kg_deps: []
exports:
  - def:numerical-analysis-ordinary-differential-equations
  - thm:numerical-analysis-ordinary-differential-equations-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner recognize the central idea of ordinary differential equations?

## Objections

One objection says that the topic is only a collection of procedures. Another
objection says that examples are enough and that definitions can wait.

## On The Contrary

A procedure is reliable only when the object it acts on has been named.

## Main Answer

> [!def] Ordinary Differential Equations Anchor {#def:numerical-analysis-ordinary-differential-equations}
> The working idea of ordinary differential equations is the stable object or operation
> that this chapter teaches the learner to recognize and use.

The chapter develops the idea by separating the object, the allowed operation,
and the test that confirms a correct use. This gives the student a reusable
method rather than a memorized pattern.

> [!thm] Ordinary Differential Equations Test {#thm:numerical-analysis-ordinary-differential-equations-test}
> A solution in this chapter is complete when it names the object, applies the
> allowed operation, and checks the result against the stated condition.
> [!proof]
> Naming fixes the object under discussion. Applying the operation produces the
> proposed result. Checking the result shows that the proposal satisfies the
> condition instead of merely resembling a familiar example.

> [!example] Original check {#ex:ordinary-differential-equations-check}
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

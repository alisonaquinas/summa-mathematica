---
title: Mathematical Speech
status: tested
sources:
  - proof-and-sets-repo-derived §speech
  - book-of-proof §boundary
kg_deps: []
exports:
  - def:statement
  - def:quantifier-scope
  - prop:implication-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

What must be clear before a sentence can function as mathematics?

## Objections

One might object that mathematics is mostly calculation, so sentence form is a
secondary matter. Another objection is that ordinary language already carries
enough meaning, so formal attention to words like "all" and "some" feels
excessive.

## On The Contrary

A calculation cannot be checked until the claim being checked is clear.

## Main Answer

> [!def] Statement {#def:statement}
> A statement is a declarative sentence that has a truth value, even when the
> reader does not yet know which truth value it has.

"Every square has four sides" is a statement. "Draw a square" is not a
statement, because it gives an instruction rather than making a claim.

> [!def] Quantifier scope {#def:quantifier-scope}
> The scope of a quantifier is the part of a sentence controlled by words such
> as "every", "some", or "no".

Scope matters because a small movement of a quantifier can change the claim. "A
student solved every problem" does not say the same thing as "Every problem was
solved by a student." The first sentence may point to one student; the second
may allow different students for different problems.

> [!prop] Implication test {#prop:implication-test}
> To read an implication, identify the hypothesis, identify the conclusion, and
> then ask whether the conclusion must hold in every case where the hypothesis
> holds.
> [!proof]
> The word "if" marks the condition under discussion. The word "then" marks the
> claim being forced by that condition. Separating those roles gives the test:
> all cases satisfying the hypothesis must also satisfy the conclusion.

> [!example] Classifying sentences {#ex:speech-classify}
> **Problem.** Decide whether each sentence is a statement.
> 1. "Every even integer is divisible by 2."
> 2. "List three even integers."
> 3. "Some triangle has two equal sides."
> **Setup.** Check whether the sentence makes a truth-valued claim.
> **Steps.**
> 1. The first sentence makes a claim, so it is a statement.
> 2. The second sentence is a command, so it is not a statement.
> 3. The third sentence makes an existence claim, so it is a statement.
> **Answer.** Statements: 1 and 3. Non-statement: 2.
> **Check.** Each answer follows from whether the sentence can be true or false.

## Replies

To the first objection: calculation is important, but a calculation answers a
claim. Without the claim, the result has no target. To the second objection:
ordinary language is useful, but mathematical reading requires knowing exactly
which objects a quantifier controls.

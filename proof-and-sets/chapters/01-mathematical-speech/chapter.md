---
title: Mathematical Speech
status: tested
sources:
  - proof-and-sets-repo-derived ch.1
  - book-of-proof §boundary
kg_deps: []
exports:
  - def:statement
  - def:quantifier-scope
  - def:logical-negation
  - def:biconditional
  - def:vacuous-truth
  - prop:implication-test
  - prop:quantifier-negation-test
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

> [!def] Logical negation {#def:logical-negation}
> The negation of a statement is the statement that is true exactly when the
> original statement is false.

Negation must be attached to the whole claim. The negation of "every submitted
solution is correct" is not "every submitted solution is incorrect." It is
"some submitted solution is not correct." One counterexample defeats a
universal claim.

> [!def] Biconditional {#def:biconditional}
> A biconditional `P if and only if Q` means both implications: `P -> Q` and
> `Q -> P`.

The phrase "if and only if" creates two proof obligations. To prove `n` is even
if and only if `n^2` is even, one direction starts with `n` even, and the other
direction starts with `n^2` even. A proof of only one direction is incomplete.

> [!def] Vacuous truth {#def:vacuous-truth}
> A universal conditional is vacuously true when there are no objects satisfying
> its hypothesis.

"Every integer in the empty set is odd" is true in the proof sense: there is no
integer in the empty set that could violate the conclusion. Vacuous truth is
not a claim that oddness was inspected; it is a claim that no counterexample
exists inside the stated domain.

> [!prop] Quantifier negation test {#prop:quantifier-negation-test}
> To negate a quantified statement, change universal quantifiers to existential
> quantifiers, change existential quantifiers to universal quantifiers, and
> negate the final predicate.
> [!proof]
> A universal statement fails exactly when at least one counterexample exists.
> An existential statement fails exactly when every candidate fails the
> predicate. Applying this rule inside each quantifier scope gives the test.

### Truth Tables And Connectives

For beginning proof work, the useful truth-table facts are these:

| Form | True when | False when |
|---|---|---|
| `P and Q` | both `P` and `Q` are true | at least one is false |
| `P or Q` | at least one of `P`, `Q` is true | both are false |
| `P -> Q` | `P` is false or `Q` is true | `P` true and `Q` false |
| `P <-> Q` | `P` and `Q` have the same truth value | their truth values differ |

The only false row of an implication is the row with true hypothesis and false
conclusion. That row explains both counterexamples and vacuous truth.

> [!example] Truth-table check {#ex:truth-table-implication}
> **Problem.** Decide when the implication "if a card is marked `A`, then it is
> blue" is false.
> **Setup.** Use the false row of `P -> Q`: hypothesis true and conclusion
> false.
> **Steps.**
> 1. Let `P` be "the card is marked `A`."
> 2. Let `Q` be "the card is blue."
> 3. The implication is false exactly when the card is marked `A` and is not
> blue.
> **Answer.** A nonblue card marked `A` is the counterexample.
> **Check.** Cards not marked `A` do not test the promise.

> [!example] Negating nested quantifiers {#ex:nested-quantifier-negation}
> **Problem.** Negate: "For every problem `p`, there exists a student `s` who
> solved `p`."
> **Setup.** Change `for every` to `there exists`, change `there exists` to
> `for every`, then negate the predicate.
> **Steps.**
> 1. The original form is `forall p exists s solved(s,p)`.
> 2. Its negation begins `exists p forall s`.
> 3. The final predicate becomes `not solved(s,p)`.
> **Answer.** "There is a problem `p` such that no student solved `p`."
> **Check.** This says one problem was missed by all students, not that every
> problem was missed.

## Practice

1. Make a truth table for `P -> Q` and identify the single false row.
2. Negate one universal statement, one existential statement, and one nested
   quantified statement.
3. Rewrite a biconditional as two implications.
4. Explain why a universal claim over the empty set has no counterexample.

## Replies

To the first objection: calculation is important, but a calculation answers a
claim. Without the claim, the result has no target. To the second objection:
ordinary language is useful, but mathematical reading requires knowing exactly
which objects a quantifier controls.

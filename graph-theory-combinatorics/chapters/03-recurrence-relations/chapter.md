---
title: Recurrence Relations
status: tested
sources:
  - graph-theory-combinatorics-repo-derived §1
kg_deps:
  def:graph-theory-combinatorics-recurrence-relations: []
  thm:graph-theory-combinatorics-recurrence-relations-test:
    - def:graph-theory-combinatorics-recurrence-relations
exports:
  - def:graph-theory-combinatorics-recurrence-relations
  - thm:graph-theory-combinatorics-recurrence-relations-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does a recurrence become a complete counting solution?

## Objections

One objection treats this as a pattern-matching topic. Another treats the theorem name as a substitute for hypotheses. A third postpones edge cases until after the answer.

## On The Contrary

A teachable solution states the object, the hypotheses, the construction, and the certificate that proves the required conclusion.

## Main Answer

> [!def] Recurrence Relations Core Definition {#def:graph-theory-combinatorics-recurrence-relations}
> A recurrence defines later sequence terms from earlier terms. It is complete only with a domain and enough initial values to start every backward reference.

> [!thm] Recurrence Relations Main Theorem {#thm:graph-theory-combinatorics-recurrence-relations-test}
> If a_n=p a_{n-1}+q a_{n-2} and r^2-pr-q has distinct roots r1,r2, then a_n=alpha r1^n+beta r2^n for constants set by a_0,a_1.
> [!proof]
> Substitute r^n into the recurrence to get r^2-pr-q=0. Each root sequence satisfies the
> recurrence, and linearity preserves solutions. Distinct roots make the two initial
> equations determine alpha and beta.

The load-bearing ideas are:

- A recurrence needs initial conditions.
- Combinatorial recurrences come from disjoint last-step cases.
- Characteristic roots solve homogeneous linear recurrences.
- Generating functions turn shifts into algebra.
- Small n checks catch bad indexing.

Working sequence:

1. recurrences from decompositions.
1. initial conditions.
1. first-order iteration.
1. characteristic equations.
1. generating-function solution.
1. Fibonacci tilings.

> [!example] Domino-square tilings {#ex:03-recurrence-relations-routine}
> **Problem.** Count tilings of a 2 by n board by vertical dominoes and 2 by 2 squares.
>
> **Setup.** The last piece is a domino after size n-1 or a square after size n-2.
>
> **Answer.** a_n=a_{n-1}+a_{n-2}, a_0=1, a_1=1, so a_5=8.
>
> **Check.** The last-piece cases are disjoint and exhaustive.

> [!example] Nonhomogeneous trap {#ex:03-recurrence-relations-diagnostic}
> **Problem.** A recurrence a_n=2a_{n-1}+1, a_0=0, is solved as a_n=2^n. What failed?
>
> **Setup.** Substitution gives 2^n=2*2^(n-1), missing the +1.
>
> **Answer.** The correct solution is a_n=2^n-1.
>
> **Check.** Always substitute the closed form back.

## Working Method

1. Name the exact object and target.
2. Check the theorem or algorithm hypotheses.
3. Carry out the count, construction, proof, or obstruction.
4. Verify that the final certificate proves the requested direction.
5. Test a small boundary case.

## Common Failure Mode

The common failure is using a topic label where a certificate is needed. The repair is to state whether the last line proves an equality, construction, upper bound, lower bound, existence statement, or impossibility statement.

## Replies

Procedures are useful only after definitions fix the object. Theorem names matter only with their hypotheses. Edge cases are not cosmetic; they often reveal the wrong model.

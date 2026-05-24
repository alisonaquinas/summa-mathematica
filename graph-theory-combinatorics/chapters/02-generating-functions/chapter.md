---
title: Generating Functions
status: tested
sources:
  - graph-theory-combinatorics-repo-derived §1
kg_deps:
  def:graph-theory-combinatorics-generating-functions: []
  thm:graph-theory-combinatorics-generating-functions-test:
    - def:graph-theory-combinatorics-generating-functions
exports:
  - def:graph-theory-combinatorics-generating-functions
  - thm:graph-theory-combinatorics-generating-functions-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

When does a sequence become easier to study as a power series?

## Objections

One objection treats this as a pattern-matching topic. Another treats the theorem name as a substitute for hypotheses. A third postpones edge cases until after the answer.

## On The Contrary

A teachable solution states the object, the hypotheses, the construction, and the certificate that proves the required conclusion.

## Main Answer

> [!def] Generating Functions Core Definition {#def:graph-theory-combinatorics-generating-functions}
> The OGF of a sequence a_n is A(x)=sum a_n x^n. The EGF is E(x)=sum a_n x^n/n!. OGFs fit unlabelled additive size; EGFs fit labelled structures.

> [!thm] Generating Functions Main Theorem {#thm:graph-theory-combinatorics-generating-functions-test}
> If A(x)=sum a_n x^n and B(x)=sum b_n x^n, then [x^n]A(x)B(x)=sum_{i=0}^n a_i b_{n-i}.
> [!proof]
> A term contributing x^n chooses x^i from A and x^(n-i) from B. Summing over all i
> gives the coefficient. This is formal-series algebra, so convergence is irrelevant.

The load-bearing ideas are:

- Coefficient extraction writes a_n=[x^n]A(x).
- Products encode splitting total size among independent components.
- 1/(1-x)^r counts weak compositions into r parts.
- EGFs divide by n! to handle labelled objects.
- Rational OGFs often encode constant-coefficient recurrences.

Working sequence:

1. formal power series.
1. ordinary generating functions.
1. exponential generating functions.
1. coefficient extraction.
1. rational OGFs.
1. products as choices.

> [!example] Weak compositions by OGF {#ex:02-generating-functions-routine}
> **Problem.** Find the OGF for triples of nonnegative integers with total n.
>
> **Setup.** Each coordinate contributes 1+x+x^2+...=1/(1-x).
>
> **Answer.** The OGF is (1-x)^(-3), and [x^n] is binomial(n+2,2).
>
> **Check.** This agrees with stars-and-bars.

> [!example] Wrong generating function type {#ex:02-generating-functions-diagnostic}
> **Problem.** Why is an EGF inappropriate for ordinary coin-change combinations?
>
> **Setup.** Coin types are unlabelled and repeated denominations are allowed.
>
> **Answer.** Use an OGF such as 1/((1-x)(1-x^5)(1-x^10)).
>
> **Check.** An EGF would introduce label factors with no coin meaning.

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

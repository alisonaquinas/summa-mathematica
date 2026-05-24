---
title: Counting Principles
status: tested
sources:
  - graph-theory-combinatorics-repo-derived §1
kg_deps:
  def:graph-theory-combinatorics-counting-principles: []
  thm:graph-theory-combinatorics-counting-principles-test:
    - def:graph-theory-combinatorics-counting-principles
exports:
  - def:graph-theory-combinatorics-counting-principles
  - thm:graph-theory-combinatorics-counting-principles-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does a learner count without guessing which formula fits?

## Objections

One objection treats this as a pattern-matching topic. Another treats the theorem name as a substitute for hypotheses. A third postpones edge cases until after the answer.

## On The Contrary

A teachable solution states the object, the hypotheses, the construction, and the certificate that proves the required conclusion.

## Main Answer

> [!def] Counting Principles Core Definition {#def:graph-theory-combinatorics-counting-principles}
> A counting model describes the objects being counted, including order, repetition, labels, and exclusions. Two counts solve the same problem only when a bijection connects their objects.

> [!thm] Counting Principles Main Theorem {#thm:graph-theory-combinatorics-counting-principles-test}
> Sum/product rules and inclusion-exclusion are valid when their disjointness, independence, or overlap hypotheses are explicit.
> [!proof]
> Product rule histories are ordered pairs, so a bijection counts them. For inclusion-
> exclusion, an object lying in exactly t sets is counted
> binomial(t,1)-binomial(t,2)+...+(-1)^(t+1)binomial(t,t)=1 time, while an object in no
> set is counted zero times.

The load-bearing ideas are:

- Sum rule counts disjoint cases: |A union B|=|A|+|B| when A and B are disjoint.
- Product rule counts independent sequential choices.
- Combinations ignore order; permutations remember order.
- Stars-and-bars counts nonnegative solutions to x1+...+xr=n by binomial(n+r-1,r-1).
- Inclusion-exclusion subtracts overlaps instead of pretending cases are disjoint.

Working sequence:

1. counted objects before formulas.
1. sum and product rules.
1. permutations and combinations.
1. order/repetition diagnostics.
1. stars-and-bars.
1. complementary counting.

> [!example] No repeated code {#ex:01-counting-principles-routine}
> **Problem.** Count length-5 codes over {A,B,C,D} with no repeated letter and first letter not A.
>
> **Setup.** First letter has 3 choices; the next positions use the remaining 3, then 2, then 1 letters.
>
> **Answer.** 3*3*2*1=18 codes.
>
> **Check.** Order matters and repetition is forbidden.

> [!example] Lower bound before stars-and-bars {#ex:01-counting-principles-diagnostic}
> **Problem.** How many nonnegative triples satisfy a+b+c=8 with a at least 2?
>
> **Setup.** Set a=a_prime+2, so a_prime+b+c=6.
>
> **Answer.** binomial(8,2)=28.
>
> **Check.** The lower bound is handled before applying stars-and-bars.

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

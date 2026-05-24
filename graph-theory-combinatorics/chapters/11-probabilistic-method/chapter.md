---
title: Probabilistic Method
status: tested
sources:
  - graph-theory-combinatorics-repo-derived §1
kg_deps:
  def:graph-theory-combinatorics-probabilistic-method: []
  thm:graph-theory-combinatorics-probabilistic-method-test:
    - def:graph-theory-combinatorics-probabilistic-method
exports:
  - def:graph-theory-combinatorics-probabilistic-method
  - thm:graph-theory-combinatorics-probabilistic-method-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How can randomness prove that a deterministic object exists?

## Objections

One objection treats this as a pattern-matching topic. Another treats the theorem name as a substitute for hypotheses. A third postpones edge cases until after the answer.

## On The Contrary

A teachable solution states the object, the hypotheses, the construction, and the certificate that proves the required conclusion.

## Main Answer

> [!def] Probabilistic Method Core Definition {#def:graph-theory-combinatorics-probabilistic-method}
> The probabilistic method chooses a random object from a specified probability space and proves the desired property has positive probability. The conclusion is deterministic existence.

> [!thm] Probabilistic Method Main Theorem {#thm:graph-theory-combinatorics-probabilistic-method-test}
> If X is a nonnegative integer random variable and E[X]<1, then some outcome has X=0. In alteration, if expected kept objects minus expected bad objects is positive, some repaired object exists.
> [!proof]
> If every outcome had X>=1, then E[X]>=1. Thus E[X]<1 forces an outcome with X=0. For
> alteration, define kept minus deletions. Some outcome is at least its expectation, and
> deleting one witness for each bad event leaves a valid object.

The load-bearing ideas are:

- Indicator variables turn counts into sums.
- Linearity of expectation does not require independence.
- First moment proves existence of a zero-bad-event outcome when expectation is below 1.
- Alteration deletes or repairs bad structures.
- The Lovasz local lemma handles rare, limited-dependence bad events.

Working sequence:

1. random model.
1. indicator variables.
1. linearity of expectation.
1. first moment existence.
1. alteration.
1. second moment preview.

> [!example] Expected triangles {#ex:11-probabilistic-method-routine}
> **Problem.** In G(n,p), compute the expected number of triangles.
>
> **Setup.** Each 3-set forms a triangle with probability p^3.
>
> **Answer.** E[triangles]=binomial(n,3)p^3.
>
> **Check.** Indicators make the count linear.

> [!example] Existential not universal {#ex:11-probabilistic-method-diagnostic}
> **Problem.** A proof says E[X]=0.7, so every outcome has X=0. What is wrong?
>
> **Setup.** Expectation below 1 gives at least one zero outcome for integer X.
>
> **Answer.** Other outcomes may still have X>0.
>
> **Check.** The first moment conclusion is existential.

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

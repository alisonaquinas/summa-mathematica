---
title: Ranking And Recommendation
status: tested
sources:
  - machine-learning-ii-repo-derived ch.4
kg_deps: []
exports:
  - def:machine-learning-ii-ranking-and-recommendation
  - thm:machine-learning-ii-ranking-and-recommendation-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does ranking and recommendation close a documented source-coverage gap in Machine Learning II?

## Learning Targets

- Identify the source-indexed concept that made this chapter necessary.
- State the mathematical objects and the tests used in this chapter.
- Work one concrete example from setup through verification.
- Explain how this chapter connects to prerequisite Summa books.

## Context

This chapter exists because the source coverage audit found material indexed in
`docs/` or `sources/` that was not yet taught in `summa-mathematica`. The local
remediation target is: Continuation closing structured, sequence, causal, and decision ML gaps.

The chapter uses the clean-room source spine `machine-learning-ii-repo-derived`. It is a repo-derived
teaching note that summarizes scope and examples without copying restricted
source prose.

## Core Definition

> [!def] Ranking And Recommendation Working Object {#def:machine-learning-ii-ranking-and-recommendation}
> The working object for this chapter is items, users, scores, exposure constraints, and ranking metrics. The chapter method is to
> learn a scoring function, sort candidates, and evaluate with NDCG, MAP, or counterfactual exposure-aware metrics. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Ranking And Recommendation Coverage Test {#thm:machine-learning-ii-ranking-and-recommendation-test}
> A valid ranking and recommendation solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

NDCG discounts relevant items by rank, so moving a relevant item from rank 10 to rank 1 changes the metric more than moving it from 10 to 9.

Use the example in three visible passes:

1. Name the object: items, users, scores, exposure constraints, and ranking metrics.
2. Execute the method: learn a scoring function, sort candidates, and evaluate with NDCG, MAP, or counterfactual exposure-aware metrics.
3. Compare with the near-miss: Classification accuracy on clicked/not-clicked labels does not evaluate ranking quality.

## Failure Modes

- Treating `ranking-and-recommendation` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: Classification accuracy on clicked/not-clicked labels does not evaluate ranking quality.
- Claiming source coverage without a chapter-level example, exercise, and
  source-map entry.

## Practice

1. Rework the model example with one numerical or structural detail changed.
2. Build a nonexample by violating exactly one condition from the definition.
3. Write a short proof or calculation that uses the chapter method explicitly.
4. Add a source-map sentence explaining why this chapter closes the audit gap.

## Source Boundary

This chapter is clean-room remediation. The source index determines scope, but
the teaching prose, examples, and exercises are repo-authored. Restricted or
unavailable sources remain boundary references only.

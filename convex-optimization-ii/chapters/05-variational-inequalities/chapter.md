---
title: Variational Inequalities
status: tested
sources:
  - convex-optimization-ii-repo-derived ch.5
kg_deps: []
exports:
  - def:convex-optimization-ii-variational-inequalities
  - thm:convex-optimization-ii-variational-inequalities-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does variational inequalities close a documented source-coverage gap in Convex Optimization II?

## Learning Targets

- Identify the source-indexed concept that made this chapter necessary.
- State the mathematical objects and the tests used in this chapter.
- Work one concrete example from setup through verification.
- Explain how this chapter connects to prerequisite Summa books.

## Context

This chapter exists because the source coverage audit found material indexed in
`docs/` or `sources/` that was not yet taught in `summa-mathematica`. The local
remediation target is: Continuation closing conic, monotone, VI, and robust optimization gaps.

The chapter uses the clean-room source spine `convex-optimization-ii-repo-derived`. It is a repo-derived
teaching note that summarizes scope and examples without copying restricted
source prose.

## Core Definition

> [!def] Variational Inequalities Working Object {#def:convex-optimization-ii-variational-inequalities}
> The working object for this chapter is a feasible set K and operator F with condition <F(x*), y-x*> >= 0 for all y in K. The chapter method is to
> form the gap function or projected residual and prove monotonicity or existence conditions. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Variational Inequalities Coverage Test {#thm:convex-optimization-ii-variational-inequalities-test}
> A valid variational inequalities solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

For K=[0,infinity) and F(x)=x-1, the VI solution is x*=1 because (1-1)(y-1)=0 for every feasible y.

Use the example in three visible passes:

1. Name the object: a feasible set K and operator F with condition <F(x*), y-x*> >= 0 for all y in K.
2. Execute the method: form the gap function or projected residual and prove monotonicity or existence conditions.
3. Compare with the near-miss: Solving F(x)=0 can fail when the unconstrained root lies outside K.

## Failure Modes

- Treating `variational-inequalities` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: Solving F(x)=0 can fail when the unconstrained root lies outside K.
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

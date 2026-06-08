---
title: Data Cleaning And Missingness
status: tested
sources:
  - data-science-repo-derived ch.3
kg_deps: []
exports:
  - def:data-science-data-cleaning-and-missingness
  - thm:data-science-data-cleaning-and-missingness-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does data cleaning and missingness close a documented source-coverage gap in Data Science?

## Learning Targets

- Identify the source-indexed concept that made this chapter necessary.
- State the mathematical objects and the tests used in this chapter.
- Work one concrete example from setup through verification.
- Explain how this chapter connects to prerequisite Summa books.

## Context

This chapter exists because the source coverage audit found material indexed in
`docs/` or `sources/` that was not yet taught in `summa-mathematica`. The local
remediation target is: P1 partial family needing a workflow book beyond probability and machine learning.

The chapter uses the clean-room source spine `data-science-repo-derived`. It is a repo-derived
teaching note that summarizes scope and examples without copying restricted
source prose.

## Core Definition

> [!def] Data Cleaning And Missingness Working Object {#def:data-science-data-cleaning-and-missingness}
> The working object for this chapter is an analysis table, missingness pattern, cleaning rule, retained-row set, and audit trail. The chapter method is to
> measure missingness before cleaning, apply justified imputation or deletion rules, preserve the target variable definition, and record the rows changed or removed. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Data Cleaning And Missingness Coverage Test {#thm:data-science-data-cleaning-and-missingness-test}
> A valid data cleaning and missingness solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

A student table has missing study hours and one missing score. The workflow first reports missingness by column, imputes study hours within comparable groups, drops rows without the response, and records exactly which cleaning rule changed the table.

Use the example in three visible passes:

1. Name the object: analysis table, missingness pattern, cleaning rule, retained rows, and audit trail.
2. Execute the method: compute missingness rates, impute only justified predictors, drop unusable response rows, and record the rule.
3. Compare with the near-miss: silently filling missing values before measuring or explaining missingness.

## Failure Modes

- Treating `data-cleaning-and-missingness` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: silently filling missing values before measuring or explaining missingness.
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

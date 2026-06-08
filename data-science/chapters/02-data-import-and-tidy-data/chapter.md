---
title: Data Import And Tidy Data
status: tested
sources:
  - data-science-repo-derived ch.2
kg_deps: []
exports:
  - def:data-science-data-import-and-tidy-data
  - thm:data-science-data-import-and-tidy-data-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does data import and tidy data close a documented source-coverage gap in Data Science?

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

> [!def] Data Import And Tidy Data Working Object {#def:data-science-data-import-and-tidy-data}
> The working object for this chapter is a raw file or table, declared schema, tidy variable layout, key columns, and missingness report. The chapter method is to
> validate column types, reshape each variable into one column and each observation into one row, check keys, audit missingness, and preserve units. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Data Import And Tidy Data Coverage Test {#thm:data-science-data-import-and-tidy-data-test}
> A valid data import and tidy data solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

A wide table with columns `math_2025` and `math_2026` becomes tidy after pivoting year into a variable and score into a value column. The certificate is not the pivot alone: the imported columns also need type checks, key checks, and missingness counts.

Use the example in three visible passes:

1. Name the object: raw table, declared schema, key columns, tidy variables, and missingness report.
2. Execute the method: validate types, pivot year into a variable, keep one observation per row, and audit missing scores.
3. Compare with the near-miss: importing or joining files without checking keys, types, units, or missing values.

## Failure Modes

- Treating `data-import-and-tidy-data` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: importing or joining files without checking keys, types, units, or missing values.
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

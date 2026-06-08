---
title: Chunking And Named Entities
status: tested
sources:
  - natural-language-processing-repo-derived ch.8
kg_deps: []
exports:
  - def:natural-language-processing-chunking-and-named-entities
  - thm:natural-language-processing-chunking-and-named-entities-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does chunking and named entities close a documented source-coverage gap in Natural Language Processing?

## Learning Targets

- Identify the source-indexed concept that made this chapter necessary.
- State the mathematical objects and the tests used in this chapter.
- Work one concrete example from setup through verification.
- Explain how this chapter connects to prerequisite Summa books.

## Context

This chapter exists because the source coverage audit found material indexed in
`docs/` or `sources/` that was not yet taught in `summa-mathematica`. The local
remediation target is: P0 missing direct book for classical corpus and linguistic NLP workflows.

The chapter uses the clean-room source spine `natural-language-processing-repo-derived`. It is a repo-derived
teaching note that summarizes scope and examples without copying restricted
source prose.

## Core Definition

> [!def] Chunking And Named Entities Working Object {#def:natural-language-processing-chunking-and-named-entities}
> The working object for this chapter is token sequence, BIO tags, entity spans, boundary validity, and span-level evaluation. The chapter method is to
> extract chunks from BIO labels, reject invalid continuation tags, compare predicted spans with annotated spans, and report precision and recall. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Chunking And Named Entities Coverage Test {#thm:natural-language-processing-chunking-and-named-entities-test}
> A valid chunking and named entities solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

BIO tags mark entity boundaries. A `B-LOC I-LOC` run becomes one location span,
while an `I-ORG` tag with no open organization span is invalid. The evaluation
unit is the extracted span, not just the token label.

Use the example in three visible passes:

1. Name the object: token sequence, BIO tags, entity spans, boundary validity, and span-level evaluation.
2. Execute the method: extract spans, validate `I-*` boundaries, and compare predicted spans with annotated spans.
3. Compare with the near-miss: token accuracy alone does not prove named-entity spans are correct.

## Failure Modes

- Treating `chunking-and-named-entities` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: token accuracy alone does not prove named-entity spans are correct.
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

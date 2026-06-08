---
title: Context Free Parsing
status: tested
sources:
  - natural-language-processing-repo-derived ch.9
kg_deps: []
exports:
  - def:natural-language-processing-context-free-parsing
  - thm:natural-language-processing-context-free-parsing-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does context free parsing close a documented source-coverage gap in Natural Language Processing?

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

> [!def] Context Free Parsing Working Object {#def:natural-language-processing-context-free-parsing}
> The working object for this chapter is context-free grammar, input tokens, chart items, span boundaries, and full-sentence acceptance. The chapter method is to
> add lexical chart entries, combine constituents with grammar productions, record ambiguity, and accept only when the start symbol spans the full input. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Context Free Parsing Coverage Test {#thm:natural-language-processing-context-free-parsing-test}
> A valid context free parsing solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

A small grammar with productions `S -> NP VP`, `NP -> N`, and `VP -> V NP`
parses `students read books` when the chart contains an `S` item spanning the
whole sentence. Multiple full-span `S` derivations record ambiguity.

Use the example in three visible passes:

1. Name the object: grammar productions, input tokens, chart items, span boundaries, and start symbol.
2. Execute the method: add lexical items, combine spans with CFG rules, and check for a full-span `S`.
3. Compare with the near-miss: local part-of-speech labels do not certify a full context-free parse.

## Failure Modes

- Treating `context-free-parsing` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: local part-of-speech labels do not certify a full context-free parse.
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

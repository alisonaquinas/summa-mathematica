---
title: Feature Grammars And Semantics
status: tested
sources:
  - natural-language-processing-repo-derived ch.10
kg_deps: []
exports:
  - def:natural-language-processing-feature-grammars-and-semantics
  - thm:natural-language-processing-feature-grammars-and-semantics-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does feature grammars and semantics close a documented source-coverage gap in Natural Language Processing?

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

> [!def] Feature Grammars And Semantics Working Object {#def:natural-language-processing-feature-grammars-and-semantics}
> The working object for this chapter is feature structures, agreement constraints, unification result, syntactic category, and semantic attachment. The chapter method is to
> represent constituents as feature maps, unify compatible constraints, reject conflicts, and attach semantics only after the syntactic constraints pass. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Feature Grammars And Semantics Coverage Test {#thm:natural-language-processing-feature-grammars-and-semantics-test}
> A valid feature grammars and semantics solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

A determiner with `NUM=plural` and a noun with `NUM=singular` fail an NP
agreement rule that requires matching number. A parse tree with category labels
alone is incomplete until the feature structures unify.

Use the example in three visible passes:

1. Name the object: feature structures, agreement constraints, unification result, syntactic category, and semantic attachment.
2. Execute the method: unify compatible features, reject conflicts, and carry semantics after constraints pass.
3. Compare with the near-miss: a context-free category label is not a feature-grammar certificate.

## Failure Modes

- Treating `feature-grammars-and-semantics` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: a context-free category label is not a feature-grammar certificate.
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

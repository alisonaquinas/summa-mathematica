---
title: Etale Cohomology
status: tested
sources:
  - algebraic-geometry-ii-repo-derived ch.5
kg_deps: []
exports:
  - def:algebraic-geometry-ii-etale-cohomology
  - thm:algebraic-geometry-ii-etale-cohomology-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does etale cohomology close a documented source-coverage gap in Algebraic Geometry II?

## Learning Targets

- Identify the source-indexed concept that made this chapter necessary.
- State the mathematical objects and the tests used in this chapter.
- Work one concrete example from setup through verification.
- Explain how this chapter connects to prerequisite Summa books.

## Context

This chapter exists because the source coverage audit found material indexed in
`docs/` or `sources/` that was not yet taught in `summa-mathematica`. The local
remediation target is: Continuation closing advanced algebraic geometry gaps.

The chapter uses the clean-room source spine `algebraic-geometry-ii-repo-derived`. It is a repo-derived
teaching note that summarizes scope and examples without copying restricted
source prose.

## Core Definition

> [!def] Etale Cohomology Working Object {#def:algebraic-geometry-ii-etale-cohomology}
> The working object for this chapter is sheaves on the etale site and their cohomology groups. The chapter method is to
> replace open covers by etale covers, define sections on the site, and compute cohomology through compatible descent data. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Etale Cohomology Coverage Test {#thm:algebraic-geometry-ii-etale-cohomology-test}
> A valid etale cohomology solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

A finite etale cover behaves like a locally constant finite-sheeted cover, so etale cohomology can detect arithmetic monodromy invisible to Zariski opens.

Use the example in three visible passes:

1. Name the object: sheaves on the etale site and their cohomology groups.
2. Execute the method: replace open covers by etale covers, define sections on the site, and compute cohomology through compatible descent data.
3. Compare with the near-miss: Singular homology chains on a topological space are not the objects of etale cohomology.

## Failure Modes

- Treating `etale-cohomology` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: Singular homology chains on a topological space are not the objects of etale cohomology.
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

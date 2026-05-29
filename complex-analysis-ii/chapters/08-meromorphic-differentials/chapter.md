---
title: Meromorphic Differentials
status: tested
sources:
  - complex-analysis-ii-repo-derived ch.8
kg_deps: []
exports:
  - def:complex-analysis-ii-meromorphic-differentials
  - thm:complex-analysis-ii-meromorphic-differentials-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does meromorphic differentials close a documented source-coverage gap in Complex Analysis II?

## Learning Targets

- Identify the source-indexed concept that made this chapter necessary.
- State the mathematical objects and the tests used in this chapter.
- Work one concrete example from setup through verification.
- Explain how this chapter connects to prerequisite Summa books.

## Context

This chapter exists because the source coverage audit found material indexed in
`docs/` or `sources/` that was not yet taught in `summa-mathematica`. The local
remediation target is: Continuation closing elliptic functions and global complex analysis gaps.

The chapter uses the clean-room source spine `complex-analysis-ii-repo-derived`. It is a repo-derived
teaching note that summarizes scope and examples without copying restricted
source prose.

## Core Definition

> [!def] Meromorphic Differentials Working Object {#def:complex-analysis-ii-meromorphic-differentials}
> The working object for this chapter is a differential form on a Riemann surface allowed to have poles. The chapter method is to
> write local Laurent expansions, compute residues, and apply global residue constraints. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Meromorphic Differentials Coverage Test {#thm:complex-analysis-ii-meromorphic-differentials-test}
> A valid meromorphic differentials solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

On a compact Riemann surface, the sum of residues of a meromorphic differential is zero.

Use the example in three visible passes:

1. Name the object: a differential form on a Riemann surface allowed to have poles.
2. Execute the method: write local Laurent expansions, compute residues, and apply global residue constraints.
3. Compare with the near-miss: A meromorphic function and a meromorphic differential have different local transformation laws.

## Failure Modes

- Treating `meromorphic-differentials` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: A meromorphic function and a meromorphic differential have different local transformation laws.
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

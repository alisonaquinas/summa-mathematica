---
title: Hyperelliptic Curves
status: tested
sources:
  - number-theory-ii-repo-derived ch.8
kg_deps: []
exports:
  - def:number-theory-ii-hyperelliptic-curves
  - thm:number-theory-ii-hyperelliptic-curves-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does hyperelliptic curves close a documented source-coverage gap in Number Theory II?

## Learning Targets

- Identify the source-indexed concept that made this chapter necessary.
- State the mathematical objects and the tests used in this chapter.
- Work one concrete example from setup through verification.
- Explain how this chapter connects to prerequisite Summa books.

## Context

This chapter exists because the source coverage audit found material indexed in
`docs/` or `sources/` that was not yet taught in `summa-mathematica`. The local
remediation target is: Continuation closing modular, L-function, local/global EC, and higher-genus gaps.

The chapter uses the clean-room source spine `number-theory-ii-repo-derived`. It is a repo-derived
teaching note that summarizes scope and examples without copying restricted
source prose.

## Core Definition

> [!def] Hyperelliptic Curves Working Object {#def:number-theory-ii-hyperelliptic-curves}
> The working object for this chapter is a curve y^2=f(x) of genus at least 2 with rational, local, or divisor data. The chapter method is to
> study branch points, divisor classes, and local solubility before asking for rational points. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Hyperelliptic Curves Coverage Test {#thm:number-theory-ii-hyperelliptic-curves-test}
> A valid hyperelliptic curves solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

A squarefree polynomial f of degree 2g+1 or 2g+2 defines a hyperelliptic curve of genus g after smooth projective completion.

Use the example in three visible passes:

1. Name the object: a curve y^2=f(x) of genus at least 2 with rational, local, or divisor data.
2. Execute the method: study branch points, divisor classes, and local solubility before asking for rational points.
3. Compare with the near-miss: Elliptic-curve group law formulas do not directly transfer to a genus-2 Jacobian without divisor-class machinery.

## Failure Modes

- Treating `hyperelliptic-curves` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: Elliptic-curve group law formulas do not directly transfer to a genus-2 Jacobian without divisor-class machinery.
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

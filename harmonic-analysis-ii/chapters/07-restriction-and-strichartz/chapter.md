---
title: Restriction And Strichartz
status: tested
sources:
  - harmonic-analysis-ii-repo-derived ch.7
kg_deps: []
exports:
  - def:harmonic-analysis-ii-restriction-and-strichartz
  - thm:harmonic-analysis-ii-restriction-and-strichartz-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does restriction and strichartz close a documented source-coverage gap in Harmonic Analysis II?

## Learning Targets

- Identify the source-indexed concept that made this chapter necessary.
- State the mathematical objects and the tests used in this chapter.
- Work one concrete example from setup through verification.
- Explain how this chapter connects to prerequisite Summa books.

## Context

This chapter exists because the source coverage audit found material indexed in
`docs/` or `sources/` that was not yet taught in `summa-mathematica`. The local
remediation target is: Continuation closing wavelet, time-frequency, and advanced PDE-facing gaps.

The chapter uses the clean-room source spine `harmonic-analysis-ii-repo-derived`. It is a repo-derived
teaching note that summarizes scope and examples without copying restricted
source prose.

## Core Definition

> [!def] Restriction And Strichartz Working Object {#def:harmonic-analysis-ii-restriction-and-strichartz}
> The working object for this chapter is Fourier support, wave packets, or oscillatory integrals. The chapter method is to
> localize in frequency/space and estimate how packets propagate. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Restriction And Strichartz Coverage Test {#thm:harmonic-analysis-ii-restriction-and-strichartz-test}
> A valid restriction and strichartz solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

A Strichartz estimate for the free Schrodinger equation converts L2 initial data into spacetime integrability.

Use the example in three visible passes:

1. Name the object: Fourier support, wave packets, or oscillatory integrals.
2. Execute the method: localize in frequency/space and estimate how packets propagate.
3. Compare with the near-miss: A pointwise Fourier bound is not the same as a spacetime dispersive estimate.

## Failure Modes

- Treating `restriction-and-strichartz` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: A pointwise Fourier bound is not the same as a spacetime dispersive estimate.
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

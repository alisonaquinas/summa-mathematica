---
title: Finite Element Methods
status: tested
sources:
  - numerical-pde-hpc-repo-derived ch.3
kg_deps: []
exports:
  - def:numerical-pde-hpc-finite-element-methods
  - thm:numerical-pde-hpc-finite-element-methods-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does finite element methods close a documented source-coverage gap in Numerical PDE And HPC?

## Learning Targets

- Identify the source-indexed concept that made this chapter necessary.
- State the mathematical objects and the tests used in this chapter.
- Work one concrete example from setup through verification.
- Explain how this chapter connects to prerequisite Summa books.

## Context

This chapter exists because the source coverage audit found material indexed in
`docs/` or `sources/` that was not yet taught in `summa-mathematica`. The local
remediation target is: Continuation closing numerical PDE and high-performance solver gaps.

The chapter uses the clean-room source spine `numerical-pde-hpc-repo-derived`. It is a repo-derived
teaching note that summarizes scope and examples without copying restricted
source prose.

## Core Definition

> [!def] Finite Element Methods Working Object {#def:numerical-pde-hpc-finite-element-methods}
> The working object for this chapter is a variational problem on a finite-dimensional trial space. The chapter method is to
> choose basis functions, assemble stiffness and mass matrices, and enforce boundary data. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Finite Element Methods Coverage Test {#thm:numerical-pde-hpc-finite-element-methods-test}
> A valid finite element methods solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

Piecewise linear elements for -u''=f produce a tridiagonal stiffness matrix from integrals of basis-function derivatives.

Use the example in three visible passes:

1. Name the object: a variational problem on a finite-dimensional trial space.
2. Execute the method: choose basis functions, assemble stiffness and mass matrices, and enforce boundary data.
3. Compare with the near-miss: Using arbitrary interpolation nodes without the weak form is not a finite-element method.

## Failure Modes

- Treating `finite-element-methods` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: Using arbitrary interpolation nodes without the weak form is not a finite-element method.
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

---
title: Symplectic Manifolds
status: tested
sources:
  - differential-geometry-ii-repo-derived ch.1
kg_deps: []
exports:
  - def:differential-geometry-ii-symplectic-manifolds
  - thm:differential-geometry-ii-symplectic-manifolds-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does symplectic manifolds close a documented source-coverage gap in Differential Geometry II?

## Learning Targets

- Identify the source-indexed concept that made this chapter necessary.
- State the mathematical objects and the tests used in this chapter.
- Work one concrete example from setup through verification.
- Explain how this chapter connects to prerequisite Summa books.

## Context

This chapter exists because the source coverage audit found material indexed in
`docs/` or `sources/` that was not yet taught in `summa-mathematica`. The local
remediation target is: Continuation closing symplectic, Kahler, flow, and gauge gaps.

The chapter uses the clean-room source spine `differential-geometry-ii-repo-derived`. It is a repo-derived
teaching note that summarizes scope and examples without copying restricted
source prose.

## Core Definition

> [!def] Symplectic Manifolds Working Object {#def:differential-geometry-ii-symplectic-manifolds}
> The working object for this chapter is a closed nondegenerate 2-form omega on an even-dimensional manifold. The chapter method is to
> check d omega=0 and nondegeneracy, then use Darboux or Hamiltonian coordinates. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Symplectic Manifolds Coverage Test {#thm:differential-geometry-ii-symplectic-manifolds-test}
> A valid symplectic manifolds solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

On R^{2n}, omega=sum dq_i wedge dp_i is closed and nondegenerate, giving canonical phase-space coordinates.

Use the example in three visible passes:

1. Name the object: a closed nondegenerate 2-form omega on an even-dimensional manifold.
2. Execute the method: check d omega=0 and nondegeneracy, then use Darboux or Hamiltonian coordinates.
3. Compare with the near-miss: A closed 2-form with a kernel is presymplectic, not symplectic.

## Failure Modes

- Treating `symplectic-manifolds` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: A closed 2-form with a kernel is presymplectic, not symplectic.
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

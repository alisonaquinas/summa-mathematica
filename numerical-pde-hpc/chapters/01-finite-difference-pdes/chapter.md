---
title: Finite Difference Pdes
status: tested
sources:
  - numerical-pde-hpc-repo-derived ch.1
kg_deps: []
exports:
  - def:numerical-pde-hpc-finite-difference-pdes
  - thm:numerical-pde-hpc-finite-difference-pdes-test
---

<!-- markdownlint-disable MD028 -->

## Question

How does finite difference pdes close a documented source-coverage gap in Numerical PDE And HPC?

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

> [!def] Finite Difference Pdes Working Object {#def:numerical-pde-hpc-finite-difference-pdes}
> The working object for this chapter is grid values approximating a PDE solution. The chapter method is to
> replace derivatives by difference quotients and check consistency, stability, and convergence. This pins the topic to a concrete object, a legal operation, and a
> verification certificate rather than to a label alone.

## Main Test

> [!thm] Finite Difference Pdes Coverage Test {#thm:numerical-pde-hpc-finite-difference-pdes-test}
> A valid finite difference pdes solution states the object, performs the stated
> method, records the preserved condition, and checks the result on the
> worked model or a boundary case.
> [!proof]
> The object fixes the type of statement. The method lists the legitimate
> transformations. The preserved condition prevents a hidden change of problem.
> The final check compares the result with a small model, so a purely verbal
> answer is rejected.

## Worked Example

For u_t=k u_xx, the explicit update U_i^{n+1}=U_i^n+r(U_{i+1}^n-2U_i^n+U_{i-1}^n) requires r<=1/2 for stability.

Use the example in three visible passes:

1. Name the object: grid values approximating a PDE solution.
2. Execute the method: replace derivatives by difference quotients and check consistency, stability, and convergence.
3. Compare with the near-miss: A consistent stencil can still diverge if the CFL condition fails.

## Failure Modes

- Treating `finite-difference-pdes` as vocabulary rather than as the object above.
- Running the method without the preserved condition that makes it valid.
- Omitting the near-miss: A consistent stencil can still diverge if the CFL condition fails.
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

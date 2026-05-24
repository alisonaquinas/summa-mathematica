---
title: Systems And Elimination
status: tested
sources:
  - linear-algebra-repo-derived §2
kg_deps:
  def:linear-algebra-systems-and-elimination: []
  thm:linear-algebra-systems-and-elimination-test:
    - def:linear-algebra-systems-and-elimination
exports:
  - def:linear-algebra-systems-and-elimination
  - thm:linear-algebra-systems-and-elimination-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does row reduction reveal the solution set of a linear system?

## Objections

One objection says that this topic is only a calculation procedure. Another
says that examples are enough because the notation announces the method. A
third says that geometric interpretation is optional once row or matrix
calculation works.

## On The Contrary

Linear algebra calculations are reliable only when the object, representation,
invariant, and verification test are all explicit.

## Main Answer

> [!def] Systems And Elimination {#def:linear-algebra-systems-and-elimination}
> A linear system is a collection of linear equations in common unknowns, and elimination replaces it by an equivalent system with the same solutions.

The augmented matrix records coefficients and constants while suppressing repeated variables. Row swaps, nonzero row scalings, and row replacements preserve the solution set.

A pivot marks a leading variable. A column without a pivot gives a free variable, and free variables parametrize the solution set.

A row of the form `[0 ... 0 | c]` with `c != 0` proves inconsistency because it represents the impossible equation `0=c`.

### Load-Bearing Concepts

- augmented matrix
- row operation
- pivot
- free variable
- consistency

> [!thm] Systems And Elimination Test {#thm:linear-algebra-systems-and-elimination-test}
> A row-equivalent augmented matrix has the same solution set as the original system.
> [!proof]
> Each elementary row operation rewrites equations by reversible algebraic steps: reorder equations, multiply by a nonzero scalar, or replace one equation by itself plus a multiple of another. Reversibility preserves exactly the same solutions.

> [!example] Consistent System {#ex:systems-and-elimination-consistent-system}
> **Problem.** Solve `x+y=3`, `2x+y=5`.
>
> **Setup.** Use the chapter definitions before computing.
>
> **Steps.**
>
> 1. Identify the relevant object and representation.
> 2. Carry out the computation while preserving the stated invariant.
> 3. Interpret the result in the original problem.
>
> **Answer.** Subtract the first equation from the second to get `x=2`; then `y=1`. The unique solution is `(2,1)`.
>
> **Check.** The verification uses the defining equation or subspace condition.
> [!example] Free Variable {#ex:systems-and-elimination-free-variable}
> **Problem.** Interpret `x+2y=4` as a system in two unknowns.
>
> **Setup.** Use the chapter definitions before computing.
>
> **Steps.**
>
> 1. Identify the relevant object and representation.
> 2. Carry out the computation while preserving the stated invariant.
> 3. Interpret the result in the original problem.
>
> **Answer.** Let `y=t`. Then `x=4-2t`, so the solutions form a line `(4-2t,t)`.
>
> **Check.** The verification uses the defining equation or subspace condition.

## Working Method

1. Name the object: vector, system, matrix, subspace, or linear map.
2. Choose the representation: coordinates, augmented matrix, basis, or operator equation.
3. Apply only operations that preserve the object or its solution set.
4. Record the invariant: span, kernel, image, dimension, determinant, eigenvalue, or inner product.
5. Verify the answer in the original notation.

## Common Failure Mode

The common mistake is stopping at row echelon form without reading pivots and free variables. The repair is to write the parametric solution.

## Practice Directions

- Compute one routine example using the chapter method.
- Explain the invariant that the computation preserves.
- Give one near-miss where a hypothesis or dimension check fails.
- Verify the final answer by substitution, closure, dimension count, or the
  defining equation.

## Replies

To the first objection: procedures are present, but they are organized by the
object they preserve. To the second: notation suggests a method only after the
object is known. To the third: geometric and structural interpretation are the
tests that keep the calculation attached to the original problem.

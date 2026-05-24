---
title: Determinants
status: tested
sources:
  - linear-algebra-repo-derived §8
kg_deps:
  def:linear-algebra-determinants: []
  thm:linear-algebra-determinants-test:
    - def:linear-algebra-determinants
exports:
  - def:linear-algebra-determinants
  - thm:linear-algebra-determinants-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

What does the determinant measure, and how does it detect invertibility?

## Objections

One objection says that this topic is only a calculation procedure. Another
says that examples are enough because the notation announces the method. A
third says that geometric interpretation is optional once row or matrix
calculation works.

## On The Contrary

Linear algebra calculations are reliable only when the object, representation,
invariant, and verification test are all explicit.

## Main Answer

> [!def] Determinants {#def:linear-algebra-determinants}
> The determinant is a scalar attached to a square matrix that measures signed volume scaling and detects whether the matrix is invertible.

For a `2 x 2` matrix `[[a,b],[c,d]]`, the determinant is `ad-bc`. Its absolute value is the area-scaling factor of the associated linear map.

A zero determinant means the map collapses dimension: a square, cube, or parallelepiped is flattened into lower-dimensional space. That collapse prevents invertibility.

Row swaps change the sign of the determinant, row scaling scales it, and adding a multiple of one row to another leaves it unchanged.

### Load-Bearing Concepts

- square matrix
- signed area
- volume scaling
- row operations
- invertibility

> [!thm] Determinants Test {#thm:linear-algebra-determinants-test}
> A square matrix is invertible exactly when its determinant is nonzero.
> [!proof]
> Row reduction changes determinant in controlled reversible ways. A pivot in every column reduces the matrix to the identity with nonzero determinant; a missing pivot forces a zero row and determinant zero.

> [!example] Det 2X2 {#ex:determinants-det-2x2}
> **Problem.** Compute the determinant of `[[3,2],[5,4]]`.
>
> **Setup.** Use the chapter definitions before computing.
>
> **Steps.**
>
> 1. Identify the relevant object and representation.
> 2. Carry out the computation while preserving the stated invariant.
> 3. Interpret the result in the original problem.
>
> **Answer.** `3*4-2*5=12-10=2`, so the matrix is invertible.
>
> **Check.** The verification uses the defining equation or subspace condition.
> [!example] Area Scale {#ex:determinants-area-scale}
> **Problem.** A linear map has determinant `-6`. What does this say geometrically?
>
> **Setup.** Use the chapter definitions before computing.
>
> **Steps.**
>
> 1. Identify the relevant object and representation.
> 2. Carry out the computation while preserving the stated invariant.
> 3. Interpret the result in the original problem.
>
> **Answer.** It scales area by `6` and reverses orientation.
>
> **Check.** The verification uses the defining equation or subspace condition.

## Working Method

1. Name the object: vector, system, matrix, subspace, or linear map.
2. Choose the representation: coordinates, augmented matrix, basis, or operator equation.
3. Apply only operations that preserve the object or its solution set.
4. Record the invariant: span, kernel, image, dimension, determinant, eigenvalue, or inner product.
5. Verify the answer in the original notation.

## Common Failure Mode

The common mistake is treating determinant as only a formula. The repair is to state the geometric or invertibility meaning after computing it.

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

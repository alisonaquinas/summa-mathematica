---
title: Vectors And Linear Combinations
status: tested
sources:
  - linear-algebra-repo-derived §1
kg_deps:
  def:linear-algebra-vectors-and-linear-combinations: []
  thm:linear-algebra-vectors-and-linear-combinations-test:
    - def:linear-algebra-vectors-and-linear-combinations
exports:
  - def:linear-algebra-vectors-and-linear-combinations
  - thm:linear-algebra-vectors-and-linear-combinations-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

What does it mean to build one vector from other vectors?

## Objections

One objection says that this topic is only a calculation procedure. Another
says that examples are enough because the notation announces the method. A
third says that geometric interpretation is optional once row or matrix
calculation works.

## On The Contrary

Linear algebra calculations are reliable only when the object, representation,
invariant, and verification test are all explicit.

## Main Answer

> [!def] Vectors And Linear Combinations {#def:linear-algebra-vectors-and-linear-combinations}
> Vectors in linear algebra are objects that can be added and scaled, and a linear combination is an expression `c_1 v_1 + ... + c_k v_k` formed from scalars and vectors.

A vector may be drawn as an arrow, stored as a column of coordinates, or treated abstractly as an element of a vector space. The operations are the stable part: vectors of the same size add componentwise, and scalar multiplication stretches or reverses direction.

The span of a list of vectors is the set of all linear combinations of that list. To test whether `b` lies in the span of columns `v_1,...,v_k`, solve the matrix equation `[v_1 ... v_k]x=b`.

In `R^2`, two non-parallel vectors span the plane; one nonzero vector spans a line. In `R^3`, three vectors span space only when none of the third-direction information is redundant.

### Load-Bearing Concepts

- vector addition
- scalar multiplication
- linear combination
- span
- column viewpoint

> [!thm] Vectors And Linear Combinations Test {#thm:linear-algebra-vectors-and-linear-combinations-test}
> A vector `b` is in the span of `v_1,...,v_k` exactly when the linear system `[v_1 ... v_k]x=b` is consistent.
> [!proof]
> The equation `[v_1 ... v_k]x=b` expands to `x_1 v_1 + ... + x_k v_k=b`. Thus a solution gives the required linear combination, and a linear combination gives a solution vector.

> [!example] Span Membership {#ex:vectors-and-linear-combinations-span-membership}
> **Problem.** Decide whether `(5,7)` lies in the span of `(1,1)` and `(2,3)`.
>
> **Setup.** Use the chapter definitions before computing.
>
> **Steps.**
>
> 1. Identify the relevant object and representation.
> 2. Carry out the computation while preserving the stated invariant.
> 3. Interpret the result in the original problem.
>
> **Answer.** Solve `a(1,1)+b(2,3)=(5,7)`. The equations are `a+2b=5` and `a+3b=7`; subtracting gives `b=2`, then `a=1`. The vector is in the span.
>
> **Check.** The verification uses the defining equation or subspace condition.
> [!example] Line Span {#ex:vectors-and-linear-combinations-line-span}
> **Problem.** Describe the span of `(2,-1)` in `R^2`.
>
> **Setup.** Use the chapter definitions before computing.
>
> **Steps.**
>
> 1. Identify the relevant object and representation.
> 2. Carry out the computation while preserving the stated invariant.
> 3. Interpret the result in the original problem.
>
> **Answer.** All combinations have form `t(2,-1)=(2t,-t)`, so the span is the line through the origin in that direction.
>
> **Check.** The verification uses the defining equation or subspace condition.

## Working Method

1. Name the object: vector, system, matrix, subspace, or linear map.
2. Choose the representation: coordinates, augmented matrix, basis, or operator equation.
3. Apply only operations that preserve the object or its solution set.
4. Record the invariant: span, kernel, image, dimension, determinant, eigenvalue, or inner product.
5. Verify the answer in the original notation.

## Common Failure Mode

The common mistake is treating span as a geometric picture only. The repair is to translate the picture into a matrix equation and check consistency.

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

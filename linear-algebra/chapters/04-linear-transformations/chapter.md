---
title: Linear Transformations
status: tested
sources:
  - linear-algebra-repo-derived §4
kg_deps:
  def:linear-algebra-linear-transformations: []
  thm:linear-algebra-linear-transformations-test:
    - def:linear-algebra-linear-transformations
exports:
  - def:linear-algebra-linear-transformations
  - thm:linear-algebra-linear-transformations-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

What makes a function between vector spaces linear?

## Objections

One objection says that this topic is only a calculation procedure. Another
says that examples are enough because the notation announces the method. A
third says that geometric interpretation is optional once row or matrix
calculation works.

## On The Contrary

Linear algebra calculations are reliable only when the object, representation,
invariant, and verification test are all explicit.

## Main Answer

> [!def] Linear Transformations {#def:linear-algebra-linear-transformations}
> A linear transformation is a function `T` between vector spaces satisfying `T(u+v)=T(u)+T(v)` and `T(cv)=cT(v)`.

Linearity means that the transformation respects linear combinations. Once the images of basis vectors are known, the transformation is known on every vector.

For a map `T:R^n -> R^m`, the standard matrix has columns `T(e_1),...,T(e_n)`. Then `T(x)=Ax`.

The kernel is the set of vectors sent to zero. The image is the set of outputs actually reached. These two subspaces measure collapse and reach.

### Load-Bearing Concepts

- linearity
- standard matrix
- kernel
- image
- composition

> [!thm] Linear Transformations Test {#thm:linear-algebra-linear-transformations-test}
> A map `T:R^n -> R^m` is linear exactly when there is an `m x n` matrix `A` such that `T(x)=Ax` for every `x`.
> [!proof]
> If `T` is linear, write `x=x_1e_1+...+x_ne_n`; then `T(x)=x_1T(e_1)+...+x_nT(e_n)`, which is multiplication by the matrix with those image columns. Matrix multiplication is linear in the input.

> [!example] Standard Matrix {#ex:linear-transformations-standard-matrix}
> **Problem.** Find the matrix for `T(x,y)=(x+2y,3y)`.
>
> **Setup.** Use the chapter definitions before computing.
>
> **Steps.**
>
> 1. Identify the relevant object and representation.
> 2. Carry out the computation while preserving the stated invariant.
> 3. Interpret the result in the original problem.
>
> **Answer.** `T(e_1)=(1,0)` and `T(e_2)=(2,3)`, so `A=[[1,2],[0,3]]`.
>
> **Check.** The verification uses the defining equation or subspace condition.
> [!example] Kernel Check {#ex:linear-transformations-kernel-check}
> **Problem.** Find the kernel of `T(x,y)=(x+y,0)`.
>
> **Setup.** Use the chapter definitions before computing.
>
> **Steps.**
>
> 1. Identify the relevant object and representation.
> 2. Carry out the computation while preserving the stated invariant.
> 3. Interpret the result in the original problem.
>
> **Answer.** Solve `x+y=0`; the kernel is `{(t,-t): t in R}`.
>
> **Check.** The verification uses the defining equation or subspace condition.

## Working Method

1. Name the object: vector, system, matrix, subspace, or linear map.
2. Choose the representation: coordinates, augmented matrix, basis, or operator equation.
3. Apply only operations that preserve the object or its solution set.
4. Record the invariant: span, kernel, image, dimension, determinant, eigenvalue, or inner product.
5. Verify the answer in the original notation.

## Common Failure Mode

The common mistake is checking only one example of additivity. The repair is to verify both linearity laws symbolically or produce a counterexample.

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

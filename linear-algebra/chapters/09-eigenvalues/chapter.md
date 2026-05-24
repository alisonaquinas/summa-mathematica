---
title: Eigenvalues
status: tested
sources:
  - linear-algebra-repo-derived §9
kg_deps:
  def:linear-algebra-eigenvalues: []
  thm:linear-algebra-eigenvalues-test:
    - def:linear-algebra-eigenvalues
exports:
  - def:linear-algebra-eigenvalues
  - thm:linear-algebra-eigenvalues-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

Which directions does a matrix merely scale?

## Objections

One objection says that this topic is only a calculation procedure. Another
says that examples are enough because the notation announces the method. A
third says that geometric interpretation is optional once row or matrix
calculation works.

## On The Contrary

Linear algebra calculations are reliable only when the object, representation,
invariant, and verification test are all explicit.

## Main Answer

> [!def] Eigenvalues {#def:linear-algebra-eigenvalues}
> An eigenvector of a square matrix `A` is a nonzero vector `v` satisfying `Av=lambda v`; the scalar `lambda` is the corresponding eigenvalue.

Eigenvectors are directions preserved by the transformation. The vector may stretch, shrink, reverse, or remain fixed, but it stays on the same line.

The equation `Av=lambda v` becomes `(A-lambda I)v=0`. A nonzero solution exists only when `A-lambda I` is singular.

Thus eigenvalues are roots of the characteristic polynomial `det(A-lambda I)`. For each eigenvalue, the eigenspace is the null space of `A-lambda I`.

### Load-Bearing Concepts

- eigenvalue equation
- eigenvector
- eigenspace
- characteristic polynomial
- nonzero condition

> [!thm] Eigenvalues Test {#thm:linear-algebra-eigenvalues-test}
> A scalar `lambda` is an eigenvalue of `A` exactly when `det(A-lambda I)=0`.
> [!proof]
> The eigenvalue equation has a nonzero solution exactly when the homogeneous system `(A-lambda I)v=0` has a nontrivial solution. That happens exactly when the coefficient matrix is singular, equivalently when its determinant is zero.

> [!example] Diagonal Eigenvalues {#ex:eigenvalues-diagonal-eigenvalues}
> **Problem.** Find the eigenvalues of `diag(2,5)`.
>
> **Setup.** Use the chapter definitions before computing.
>
> **Steps.**
>
> 1. Identify the relevant object and representation.
> 2. Carry out the computation while preserving the stated invariant.
> 3. Interpret the result in the original problem.
>
> **Answer.** The coordinate axes are preserved and scaled by `2` and `5`; the eigenvalues are `2` and `5`.
>
> **Check.** The verification uses the defining equation or subspace condition.
> [!example] Eigenspace {#ex:eigenvalues-eigenspace}
> **Problem.** For `A=[[2,0],[0,3]]`, find the eigenspace for `2`.
>
> **Setup.** Use the chapter definitions before computing.
>
> **Steps.**
>
> 1. Identify the relevant object and representation.
> 2. Carry out the computation while preserving the stated invariant.
> 3. Interpret the result in the original problem.
>
> **Answer.** Solve `(A-2I)v=0`, giving vectors `(t,0)` with `t != 0` for eigenvectors and the whole x-axis as eigenspace.
>
> **Check.** The verification uses the defining equation or subspace condition.

## Working Method

1. Name the object: vector, system, matrix, subspace, or linear map.
2. Choose the representation: coordinates, augmented matrix, basis, or operator equation.
3. Apply only operations that preserve the object or its solution set.
4. Record the invariant: span, kernel, image, dimension, determinant, eigenvalue, or inner product.
5. Verify the answer in the original notation.

## Common Failure Mode

The common mistake is allowing the zero vector as an eigenvector. The repair is to require a nonzero vector and then include zero only as part of the eigenspace.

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

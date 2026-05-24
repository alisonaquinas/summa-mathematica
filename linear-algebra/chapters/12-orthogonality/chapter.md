---
title: Orthogonality
status: tested
sources:
  - linear-algebra-repo-derived §12
kg_deps:
  def:linear-algebra-orthogonality: []
  thm:linear-algebra-orthogonality-test:
    - def:linear-algebra-orthogonality
exports:
  - def:linear-algebra-orthogonality
  - thm:linear-algebra-orthogonality-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do perpendicular directions simplify decomposition?

## Objections

One objection says that this topic is only a calculation procedure. Another
says that examples are enough because the notation announces the method. A
third says that geometric interpretation is optional once row or matrix
calculation works.

## On The Contrary

Linear algebra calculations are reliable only when the object, representation,
invariant, and verification test are all explicit.

## Main Answer

> [!def] Orthogonality {#def:linear-algebra-orthogonality}
> Orthogonality means inner product zero; orthogonal projection decomposes a vector into a component in a subspace and an error perpendicular to it.

Orthogonal vectors do not interfere in length computations: for perpendicular components, squared lengths add.

Projection onto a line spanned by a nonzero vector `u` is `proj_u(v)=(v dot u)/(u dot u) u`. The error `v-proj_u(v)` is perpendicular to `u`.

Gram-Schmidt turns an independent list into an orthogonal or orthonormal list spanning the same subspace by repeatedly subtracting projections.

### Load-Bearing Concepts

- orthogonal complement
- projection
- least squares
- Gram-Schmidt
- orthonormal basis

> [!thm] Orthogonality Test {#thm:linear-algebra-orthogonality-test}
> For a subspace `W` of an inner product space, the best approximation to `v` in `W` is its orthogonal projection, characterized by error perpendicular to `W`.
> [!proof]
> Write any candidate as `p+w` where `p` is the projection and `w` lies in `W`. The error from `v` to `p+w` is the perpendicular error minus `w`, so Pythagoras makes its squared length larger unless `w=0`.

> [!example] Line Projection {#ex:orthogonality-line-projection}
> **Problem.** Project `(3,1)` onto the line spanned by `(1,1)`.
>
> **Setup.** Use the chapter definitions before computing.
>
> **Steps.**
>
> 1. Identify the relevant object and representation.
> 2. Carry out the computation while preserving the stated invariant.
> 3. Interpret the result in the original problem.
>
> **Answer.** The coefficient is `(4)/(2)=2`, so the projection is `(2,2)`.
>
> **Check.** The verification uses the defining equation or subspace condition.
> [!example] Orthogonal Error {#ex:orthogonality-orthogonal-error}
> **Problem.** Check the error from the previous projection.
>
> **Setup.** Use the chapter definitions before computing.
>
> **Steps.**
>
> 1. Identify the relevant object and representation.
> 2. Carry out the computation while preserving the stated invariant.
> 3. Interpret the result in the original problem.
>
> **Answer.** `(3,1)-(2,2)=(1,-1)`, and `(1,-1) dot (1,1)=0`.
>
> **Check.** The verification uses the defining equation or subspace condition.

## Working Method

1. Name the object: vector, system, matrix, subspace, or linear map.
2. Choose the representation: coordinates, augmented matrix, basis, or operator equation.
3. Apply only operations that preserve the object or its solution set.
4. Record the invariant: span, kernel, image, dimension, determinant, eigenvalue, or inner product.
5. Verify the answer in the original notation.

## Common Failure Mode

The common mistake is making a projection formula before identifying the subspace. The repair is to state the subspace and the perpendicular error condition.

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

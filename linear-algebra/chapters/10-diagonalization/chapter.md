---
title: Diagonalization
status: tested
sources:
  - linear-algebra-repo-derived §10
kg_deps:
  def:linear-algebra-diagonalization: []
  thm:linear-algebra-diagonalization-test:
    - def:linear-algebra-diagonalization
exports:
  - def:linear-algebra-diagonalization
  - thm:linear-algebra-diagonalization-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

When can a matrix be rewritten as independent scaling directions?

## Objections

One objection says that this topic is only a calculation procedure. Another
says that examples are enough because the notation announces the method. A
third says that geometric interpretation is optional once row or matrix
calculation works.

## On The Contrary

Linear algebra calculations are reliable only when the object, representation,
invariant, and verification test are all explicit.

## Main Answer

> [!def] Diagonalization {#def:linear-algebra-diagonalization}
> A square matrix is diagonalizable when it has a basis of eigenvectors, equivalently when `A=PDP^{-1}` with `D` diagonal.

Diagonalization changes coordinates to an eigenvector basis. In that basis, the transformation acts by scaling each coordinate separately.

The columns of `P` are eigenvectors, and the diagonal entries of `D` are the matching eigenvalues. The order must agree.

Diagonalization is useful because powers become simple: `A^k=PD^kP^{-1}`. The hard part is having enough independent eigenvectors.

### Load-Bearing Concepts

- eigenbasis
- similarity
- diagonal matrix
- powers
- geometric multiplicity

> [!thm] Diagonalization Test {#thm:linear-algebra-diagonalization-test}
> An `n x n` matrix is diagonalizable exactly when it has `n` linearly independent eigenvectors.
> [!proof]
> If `A=PDP^{-1}`, the columns of `P` are independent and satisfy `AP=PD`, so they are eigenvectors. Conversely, an eigenbasis placed into `P` gives `AP=PD`, hence `A=PDP^{-1}`.

> [!example] Diagonalize Diagonal {#ex:diagonalization-diagonalize-diagonal}
> **Problem.** Diagonalize `A=diag(4,-1)`.
>
> **Setup.** Use the chapter definitions before computing.
>
> **Steps.**
>
> 1. Identify the relevant object and representation.
> 2. Carry out the computation while preserving the stated invariant.
> 3. Interpret the result in the original problem.
>
> **Answer.** Use `P=I` and `D=A`; the standard basis is already an eigenbasis.
>
> **Check.** The verification uses the defining equation or subspace condition.
> [!example] Not Enough Eigenvectors {#ex:diagonalization-not-enough-eigenvectors}
> **Problem.** Why can a repeated eigenvalue fail to diagonalize?
>
> **Setup.** Use the chapter definitions before computing.
>
> **Steps.**
>
> 1. Identify the relevant object and representation.
> 2. Carry out the computation while preserving the stated invariant.
> 3. Interpret the result in the original problem.
>
> **Answer.** The algebraic count may be two while the eigenspace has dimension one, so no eigenbasis exists.
>
> **Check.** The verification uses the defining equation or subspace condition.

## Working Method

1. Name the object: vector, system, matrix, subspace, or linear map.
2. Choose the representation: coordinates, augmented matrix, basis, or operator equation.
3. Apply only operations that preserve the object or its solution set.
4. Record the invariant: span, kernel, image, dimension, determinant, eigenvalue, or inner product.
5. Verify the answer in the original notation.

## Common Failure Mode

The common mistake is listing eigenvalues but not checking eigenvector independence. The repair is to count the dimension of eigenspaces.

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

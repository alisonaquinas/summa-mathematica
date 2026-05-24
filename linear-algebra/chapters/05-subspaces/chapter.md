---
title: Subspaces
status: tested
sources:
  - linear-algebra-repo-derived §5
kg_deps:
  def:linear-algebra-subspaces: []
  thm:linear-algebra-subspaces-test:
    - def:linear-algebra-subspaces
exports:
  - def:linear-algebra-subspaces
  - thm:linear-algebra-subspaces-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How can one recognize vector spaces sitting inside larger spaces?

## Objections

One objection says that this topic is only a calculation procedure. Another
says that examples are enough because the notation announces the method. A
third says that geometric interpretation is optional once row or matrix
calculation works.

## On The Contrary

Linear algebra calculations are reliable only when the object, representation,
invariant, and verification test are all explicit.

## Main Answer

> [!def] Subspaces {#def:linear-algebra-subspaces}
> A subspace is a nonempty subset of a vector space that is closed under vector addition and scalar multiplication.

The subspace test asks for the zero vector and closure under linear combinations. A set defined by homogeneous linear equations is a subspace; a shifted line or plane usually is not.

The span of any list of vectors is automatically a subspace because linear combinations of linear combinations are still linear combinations.

For a matrix `A`, the column space is the span of its columns, and the null space is the solution set of `Ax=0`.

### Load-Bearing Concepts

- zero vector
- closure
- span
- column space
- null space

> [!thm] Subspaces Test {#thm:linear-algebra-subspaces-test}
> A nonempty subset `W` is a subspace exactly when `au+bv` lies in `W` for all `u,v in W` and scalars `a,b`.
> [!proof]
> The condition directly gives closure under addition and scalar multiplication by choosing `a=b=1` or one coefficient zero. Conversely, separate closure operations combine to give closure under any two-term linear combination.

> [!example] Homogeneous Subspace {#ex:subspaces-homogeneous-subspace}
> **Problem.** Show that `{(x,y,z): x+y-z=0}` is a subspace.
>
> **Setup.** Use the chapter definitions before computing.
>
> **Steps.**
>
> 1. Identify the relevant object and representation.
> 2. Carry out the computation while preserving the stated invariant.
> 3. Interpret the result in the original problem.
>
> **Answer.** The equation is homogeneous, so zero satisfies it, and linear combinations of solutions still satisfy it.
>
> **Check.** The verification uses the defining equation or subspace condition.
> [!example] Shifted Not Subspace {#ex:subspaces-shifted-not-subspace}
> **Problem.** Is `{(x,y): x+y=1}` a subspace?
>
> **Setup.** Use the chapter definitions before computing.
>
> **Steps.**
>
> 1. Identify the relevant object and representation.
> 2. Carry out the computation while preserving the stated invariant.
> 3. Interpret the result in the original problem.
>
> **Answer.** No. It does not contain `(0,0)`, and closure under addition fails.
>
> **Check.** The verification uses the defining equation or subspace condition.

## Working Method

1. Name the object: vector, system, matrix, subspace, or linear map.
2. Choose the representation: coordinates, augmented matrix, basis, or operator equation.
3. Apply only operations that preserve the object or its solution set.
4. Record the invariant: span, kernel, image, dimension, determinant, eigenvalue, or inner product.
5. Verify the answer in the original notation.

## Common Failure Mode

The common mistake is seeing a line or plane and assuming subspace. The repair is to check whether the set passes through the origin and is closed.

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

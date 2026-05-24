---
title: Bases And Dimension
status: tested
sources:
  - linear-algebra-repo-derived §6
kg_deps:
  def:linear-algebra-bases-and-dimension: []
  thm:linear-algebra-bases-and-dimension-test:
    - def:linear-algebra-bases-and-dimension
exports:
  - def:linear-algebra-bases-and-dimension
  - thm:linear-algebra-bases-and-dimension-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

When does a list of vectors give unique coordinates?

## Objections

One objection says that this topic is only a calculation procedure. Another
says that examples are enough because the notation announces the method. A
third says that geometric interpretation is optional once row or matrix
calculation works.

## On The Contrary

Linear algebra calculations are reliable only when the object, representation,
invariant, and verification test are all explicit.

## Main Answer

> [!def] Bases And Dimension {#def:linear-algebra-bases-and-dimension}
> A basis is a linearly independent spanning list, and dimension is the number of vectors in any basis of the space.

Spanning guarantees existence of a representation. Linear independence guarantees uniqueness. A basis supplies both.

A dependence relation is a nontrivial linear combination equal to zero. If one vector can be built from the others, the list has redundant information.

Dimension counts degrees of freedom, not the number of coordinates written in a particular ambient space. A plane through the origin in `R^3` has dimension two.

### Load-Bearing Concepts

- linear independence
- spanning
- basis
- coordinates
- dimension

> [!thm] Bases And Dimension Test {#thm:linear-algebra-bases-and-dimension-test}
> In a finite-dimensional vector space, every basis has the same number of vectors.
> [!proof]
> The exchange idea says an independent list cannot be longer than a spanning list. Applying this in both directions to two bases forces their lengths to be equal.

> [!example] Basis R2 {#ex:bases-and-dimension-basis-r2}
> **Problem.** Check whether `(1,1)` and `(1,-1)` form a basis of `R^2`.
>
> **Setup.** Use the chapter definitions before computing.
>
> **Steps.**
>
> 1. Identify the relevant object and representation.
> 2. Carry out the computation while preserving the stated invariant.
> 3. Interpret the result in the original problem.
>
> **Answer.** They are not scalar multiples, so they are independent in `R^2`; two independent vectors in `R^2` form a basis.
>
> **Check.** The verification uses the defining equation or subspace condition.
> [!example] Coordinate Vector {#ex:bases-and-dimension-coordinate-vector}
> **Problem.** Write `(5,1)` in the basis `b_1=(1,1)`, `b_2=(1,-1)`.
>
> **Setup.** Use the chapter definitions before computing.
>
> **Steps.**
>
> 1. Identify the relevant object and representation.
> 2. Carry out the computation while preserving the stated invariant.
> 3. Interpret the result in the original problem.
>
> **Answer.** Solve `c_1+c_2=5`, `c_1-c_2=1`; get `c_1=3`, `c_2=2`.
>
> **Check.** The verification uses the defining equation or subspace condition.

## Working Method

1. Name the object: vector, system, matrix, subspace, or linear map.
2. Choose the representation: coordinates, augmented matrix, basis, or operator equation.
3. Apply only operations that preserve the object or its solution set.
4. Record the invariant: span, kernel, image, dimension, determinant, eigenvalue, or inner product.
5. Verify the answer in the original notation.

## Common Failure Mode

The common mistake is proving only spanning or only independence. The repair is to name which half of the basis condition has been established.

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

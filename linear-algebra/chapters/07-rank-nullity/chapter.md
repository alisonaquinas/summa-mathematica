---
title: Rank Nullity
status: tested
sources:
  - linear-algebra-repo-derived §7
kg_deps:
  def:linear-algebra-rank-nullity: []
  thm:linear-algebra-rank-nullity-test:
    - def:linear-algebra-rank-nullity
exports:
  - def:linear-algebra-rank-nullity
  - thm:linear-algebra-rank-nullity-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How are the dimensions of image and kernel linked?

## Objections

One objection says that this topic is only a calculation procedure. Another
says that examples are enough because the notation announces the method. A
third says that geometric interpretation is optional once row or matrix
calculation works.

## On The Contrary

Linear algebra calculations are reliable only when the object, representation,
invariant, and verification test are all explicit.

## Main Answer

> [!def] Rank Nullity {#def:linear-algebra-rank-nullity}
> Rank is the dimension of the image of a linear map, and nullity is the dimension of its kernel.

For a matrix transformation `A:R^n -> R^m`, pivot variables describe independent output directions, while free variables describe kernel directions.

Rank can be read as the number of pivot columns. Nullity can be read as the number of free variables in `Ax=0`.

The domain dimension splits into visible output degrees of freedom and collapsed degrees of freedom.

### Load-Bearing Concepts

- rank
- nullity
- pivot column
- free variable
- dimension balance

> [!thm] Rank Nullity Test {#thm:linear-algebra-rank-nullity-test}
> If `T:V -> W` is linear and `V` is finite-dimensional, then `dim V = rank(T) + nullity(T)`.
> [!proof]
> Choose a basis of the kernel and extend it to a basis of `V`. The added basis vectors map to a basis of the image, while the kernel basis maps to zero. Counting the two groups gives the formula.

> [!example] Rank Nullity Count {#ex:rank-nullity-rank-nullity-count}
> **Problem.** A `4`-column matrix has two pivots. What are rank and nullity?
>
> **Setup.** Use the chapter definitions before computing.
>
> **Steps.**
>
> 1. Identify the relevant object and representation.
> 2. Carry out the computation while preserving the stated invariant.
> 3. Interpret the result in the original problem.
>
> **Answer.** Rank is `2`, and nullity is `4-2=2`.
>
> **Check.** The verification uses the defining equation or subspace condition.
> [!example] Injective Test {#ex:rank-nullity-injective-test}
> **Problem.** If `T:R^3 -> R^5` has rank `3`, what is its nullity?
>
> **Setup.** Use the chapter definitions before computing.
>
> **Steps.**
>
> 1. Identify the relevant object and representation.
> 2. Carry out the computation while preserving the stated invariant.
> 3. Interpret the result in the original problem.
>
> **Answer.** Nullity is `0`, so the map is injective.
>
> **Check.** The verification uses the defining equation or subspace condition.

## Working Method

1. Name the object: vector, system, matrix, subspace, or linear map.
2. Choose the representation: coordinates, augmented matrix, basis, or operator equation.
3. Apply only operations that preserve the object or its solution set.
4. Record the invariant: span, kernel, image, dimension, determinant, eigenvalue, or inner product.
5. Verify the answer in the original notation.

## Common Failure Mode

The common mistake is subtracting from the codomain dimension. The repair is to remember that rank plus nullity equals the domain dimension.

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

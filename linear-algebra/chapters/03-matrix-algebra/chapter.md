---
title: Matrix Algebra
status: tested
sources:
  - linear-algebra-repo-derived §3
kg_deps:
  def:linear-algebra-matrix-algebra: []
  thm:matrix-algebra-laws:
    - def:linear-algebra-matrix-algebra
  thm:linear-algebra-matrix-algebra-test:
    - def:linear-algebra-matrix-algebra
exports:
  - def:linear-algebra-matrix-algebra
  - thm:matrix-algebra-laws
  - thm:linear-algebra-matrix-algebra-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

Which matrix operations are legal, and what do they mean?

## Objections

One objection says that this topic is only a calculation procedure. Another
says that examples are enough because the notation announces the method. A
third says that geometric interpretation is optional once row or matrix
calculation works.

## On The Contrary

Linear algebra calculations are reliable only when the object, representation,
invariant, and verification test are all explicit.

## Main Answer

> [!def] Matrix Algebra {#def:linear-algebra-matrix-algebra}
> Matrix algebra studies arrays of scalars with size-dependent addition, scalar multiplication, multiplication, identity matrices, zero matrices, and inverses.

Matrix addition requires the same size and is componentwise. Matrix multiplication requires matching inner dimensions: an `m x n` matrix can multiply an `n x p` matrix.

The product `AB` is best read column by column: each column of `AB` is `A` applied to the corresponding column of `B`. This explains why matrix multiplication represents composition.

Matrix multiplication is associative and distributes over addition, but it is not commutative. Usually `AB` and `BA` have different meanings, different sizes, or different values.

### Load-Bearing Concepts

- matrix size
- conformable product
- identity
- inverse
- noncommutativity

> [!thm] Matrix Algebra Test {#thm:linear-algebra-matrix-algebra-test}
> When the products are defined, matrix multiplication is associative and distributive, but not generally commutative.
> [!proof]
> Associativity and distributivity follow by comparing entries as finite sums. Noncommutativity is shown by any example where `AB` and `BA` are both defined but unequal.

> [!thm] Matrix algebra laws {#thm:matrix-algebra-laws}
> Matrix addition and multiplication obey the conformable-size laws: addition
> is commutative and associative, multiplication is associative and
> distributive over addition, and multiplication is not generally commutative.
> [!proof]
> Addition laws follow componentwise. Multiplication laws follow from finite
> sums over matching inner dimensions. Noncommutativity is witnessed by any
> pair of square matrices with `AB != BA`.

> [!example] Product Columns {#ex:matrix-algebra-product-columns}
> **Problem.** Let `A=[[1,2],[0,1]]` and `b=(3,4)`. Compute `Ab`.
>
> **Setup.** Use the chapter definitions before computing.
>
> **Steps.**
>
> 1. Identify the relevant object and representation.
> 2. Carry out the computation while preserving the stated invariant.
> 3. Interpret the result in the original problem.
>
> **Answer.** `Ab=(11,4)`, because the first row gives `1*3+2*4=11` and the second gives `4`.
>
> **Check.** The verification uses the defining equation or subspace condition.
> [!example] Noncommuting {#ex:matrix-algebra-noncommuting}
> **Problem.** Use `A=[[1,1],[0,1]]`, `B=[[1,0],[1,1]]`.
>
> **Setup.** Use the chapter definitions before computing.
>
> **Steps.**
>
> 1. Identify the relevant object and representation.
> 2. Carry out the computation while preserving the stated invariant.
> 3. Interpret the result in the original problem.
>
> **Answer.** `AB=[[2,1],[1,1]]` while `BA=[[1,1],[1,2]]`, so the order matters.
>
> **Check.** The verification uses the defining equation or subspace condition.

## Working Method

1. Name the object: vector, system, matrix, subspace, or linear map.
2. Choose the representation: coordinates, augmented matrix, basis, or operator equation.
3. Apply only operations that preserve the object or its solution set.
4. Record the invariant: span, kernel, image, dimension, determinant, eigenvalue, or inner product.
5. Verify the answer in the original notation.

## Common Failure Mode

The common mistake is multiplying matrices whose sizes do not conform. The repair is to write the dimensions before writing the product.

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

---
title: Matrix Algebra
status: tested
sources:
  - linear-algebra-repo-derived §3
kg_deps:
  def:linear-algebra-matrix-algebra: []
  thm:linear-algebra-matrix-algebra-test:
    - def:linear-algebra-matrix-algebra
exports:
  - def:linear-algebra-matrix-algebra
  - thm:linear-algebra-matrix-algebra-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do matrix operations encode linear computation?

## Objections

One objection says that matrices are just tables of numbers. Another says that
matrix multiplication is an arbitrary rule. A third says that inverses should
be treated like ordinary reciprocals.

## On The Contrary

Matrix multiplication is designed so that the columns of `AB` are the images
of the columns of `B` under the transformation represented by `A`.

## Main Answer

> [!def] Matrix Algebra {#def:linear-algebra-matrix-algebra}
> A matrix is a rectangular array of scalars. Matrices of the same size add
> entrywise, scalar multiples scale every entry, and the product `AB` is
> defined when the number of columns of `A` equals the number of rows of `B`.

Matrix algebra is controlled by shape. An `m x n` matrix sends vectors in
`R^n` to vectors in `R^m` by `x |-> Ax`. Addition requires equal shapes because
the two matrices must act on the same input space and land in the same output
space. Multiplication requires compatible inner dimensions because `B` first
produces an intermediate vector that `A` can accept.

The entry formula is useful: `(AB)_{ij}` is row `i` of `A` dotted with column
`j` of `B`. The column formula is often more conceptual: column `j` of `AB`
is `A` times column `j` of `B`. Thus products should be read as composition:
`ABx=A(Bx)`.

The identity matrix `I_n` leaves every vector of `R^n` unchanged. A square
matrix `A` is invertible when there is a matrix `A^{-1}` with
`A^{-1}A=I` and `AA^{-1}=I`. Inverses are special: most matrices do not have
them, nonsquare matrices cannot have two-sided inverses, and order matters.

The transpose `A^T` switches rows and columns. It is not an inverse. It becomes
central later because dot products satisfy `(Ax) dot y = x dot (A^T y)`.

### Load-Bearing Concepts

- shape and conformability
- matrix addition and scalar multiplication
- row-column and column-action product readings
- identity and inverse matrices
- transpose
- noncommutativity and composition order

> [!thm] Matrix Algebra Test {#thm:linear-algebra-matrix-algebra-test}
> When products are defined, matrix multiplication represents composition:
> `(AB)x=A(Bx)`.
>
> [!proof]
> Write `B=[b_1 ... b_k]` by columns. The vector `Bx` is
> `x_1 b_1 + ... + x_k b_k`. Applying `A` gives
> `x_1 A b_1 + ... + x_k A b_k`. The matrix with columns `A b_1,...,A b_k`
> is `AB`, so this vector is exactly `(AB)x`.

> [!example] Product As Column Action {#ex:matrix-algebra-column-action}
> **Problem.** Compute `AB` for `A=[1 2; 0 3]` and `B=[2 -1; 4 5]`.
>
> **Setup.** Multiply `A` by each column of `B`.
>
> **Steps.**
>
> 1. Compute `A(2,4)`.
> 2. Compute `A(-1,5)`.
> 3. Use those two outputs as the columns of `AB`.
>
> **Answer.** `A(2,4)=(10,12)` and `A(-1,5)=(9,15)`, so
> `AB=[10 9; 12 15]`.
>
> **Check.** Row-column products give the same four entries.

> [!example] Inverse By Row Reduction {#ex:matrix-algebra-inverse-row-reduction}
> **Problem.** Find the inverse of `A=[1 2; 3 7]`.
>
> **Setup.** Row-reduce `[A | I]`.
>
> **Steps.**
>
> 1. Start with `[1 2 | 1 0; 3 7 | 0 1]`.
> 2. Replace row 2 by `row 2 - 3 row 1`.
> 3. Clear above the second pivot.
>
> **Answer.** Row 2 becomes `[0 1 | -3 1]`. Row 1 minus `2 row 2` becomes
> `[1 0 | 7 -2]`. Thus `A^{-1}=[7 -2; -3 1]`.
>
> **Check.** `AA^{-1}=[1 0; 0 1]`.

## Working Method

1. Check shapes before computing.
2. Decide whether entry, row, column, or transformation reading is fastest.
3. Preserve order in products; generally `AB` and `BA` are different.
4. For inverses, row-reduce `[A | I]` and require pivots in every column of
   `A`.
5. Verify matrix identities by multiplication or by applying both sides to an
   arbitrary vector.

## Common Failure Mode

The common mistake is treating matrix algebra as scalar algebra. The repair is
to check shape and order first. There is no general cancellation law unless the
matrix being canceled is known to be invertible on the correct side.

## Practice Directions

Practice addition, scalar multiplication, multiplication, transposes, inverse
tests, and map composition. Every answer should include a shape check.

## Replies

To the first objection: a matrix is a table, but its table shape records input
and output dimensions. To the second: multiplication is forced by composition.
To the third: inverses exist only under strong square-matrix conditions.

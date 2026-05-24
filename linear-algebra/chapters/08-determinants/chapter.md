---
title: Determinants
status: tested
sources:
  - linear-algebra-repo-derived §8
kg_deps:
  def:linear-algebra-determinants: []
  thm:linear-algebra-determinants-test:
    - def:linear-algebra-determinants
exports:
  - def:linear-algebra-determinants
  - thm:linear-algebra-determinants-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

What does the determinant measure, and why does it test invertibility?

## Objections

One objection says that determinants are only a formula to memorize. Another
says that row reduction makes determinants unnecessary. A third says that
area-scaling intuition is too geometric to support algebraic theorems.

## On The Contrary

The determinant is the signed volume-scaling factor of a square linear map,
and zero determinant means some nonzero direction has been flattened.

## Main Answer

> [!def] Determinants {#def:linear-algebra-determinants}
> The determinant assigns a scalar `det(A)` to each square matrix `A`. It
> records signed volume scaling, changes sign when two rows are swapped, scales
> by `c` when one row is scaled by `c`, is unchanged by adding a multiple of
> one row to another, and is zero exactly when `A` is not invertible.

For a `2 x 2` matrix, `det([a b; c d])=ad-bc`. The absolute value is the area
scaling of the parallelogram spanned by the two column vectors. The sign
records orientation. In `3 x 3`, the absolute value is volume scaling.

Row operations give an efficient determinant workflow. Row replacement leaves
the determinant unchanged. Row interchange changes its sign. Scaling a row by
`c` scales the determinant by `c`. Once a matrix is triangular, the determinant
is the product of diagonal entries. These rules explain why a missing pivot
forces determinant zero.

Cofactor expansion gives a recursive definition and a useful exact method
when a row or column has many zeros. The determinant also satisfies
`det(AB)=det(A)det(B)`, `det(A^T)=det(A)`, and if `A` is invertible then
`det(A^{-1})=1/det(A)`.

### Load-Bearing Concepts

- signed area or volume scaling
- `2 x 2` formula and cofactor expansion
- row-operation effects
- triangular determinant
- multiplicativity
- determinant links in the invertible matrix theorem

> [!thm] Determinants Test {#thm:linear-algebra-determinants-test}
> A square matrix `A` is invertible if and only if `det(A)` is nonzero.
>
> [!proof]
> Row-reduce `A` to echelon form. If every column has a pivot, the echelon form
> is triangular with nonzero diagonal entries, so its determinant is nonzero;
> reversing the row-operation effects keeps `det(A)` nonzero. If a pivot is
> missing, the echelon form has a zero row, hence determinant zero, and the row
> operation rules force `det(A)=0`.

> [!example] Row-Operation Determinant {#ex:determinants-row-operation}
> **Problem.** Compute `det([1 2 0; 3 8 1; 0 4 2])`.
>
> **Setup.** Use row replacement to make the matrix triangular.
>
> **Steps.**
>
> 1. Replace row 2 by `row 2 - 3 row 1`.
> 2. Replace row 3 by `row 3 - 2 row 2` after the second pivot is visible.
> 3. Multiply diagonal entries.
>
> **Answer.** After row 2 replacement, the matrix is
> `[1 2 0; 0 2 1; 0 4 2]`. Then row 3 minus `2 row 2` is zero. The triangular
> form has a zero row, so the determinant is `0`.
>
> **Check.** The third row was dependent after elimination, so the columns do
> not span `R^3`.

> [!example] Cofactor Expansion {#ex:determinants-cofactor-expansion}
> **Problem.** Compute `det([2 0 1; 3 0 -1; 4 5 2])`.
>
> **Setup.** Expand along the second column because it has two zeros.
>
> **Steps.**
>
> 1. The only nonzero entry in column 2 is `5` in position `(3,2)`.
> 2. Its sign is negative because `3+2` is odd.
> 3. Compute the remaining `2 x 2` determinant.
>
> **Answer.** `det(A)=-5 det([2 1; 3 -1])=-5((-2)-3)=25`.
>
> **Check.** Nonzero determinant means the matrix is invertible.

## Working Method

1. For `2 x 2`, use `ad-bc`.
2. For sparse matrices, use cofactor expansion along a sparse row or column.
3. For general computation, row-reduce while tracking determinant changes.
4. For triangular matrices, multiply diagonal entries.
5. Interpret determinant zero as loss of dimension and noninvertibility.

## Common Failure Mode

The common mistake is forgetting that row scaling changes the determinant. The
repair is to record every swap and every scaling operation, or use row
replacement only until the final triangular form.

## Practice Directions

Practice should include `2 x 2` computations, cofactor expansion, row-operation
tracking, triangular determinants, determinant laws, and invertibility
decisions.

## Replies

To the first objection: formulas are special cases of volume-scaling rules. To
the second: row reduction and determinants explain each other. To the third:
the geometric interpretation predicts the algebraic invertibility test exactly.

---
title: Rank Nullity
status: tested
sources:
  - linear-algebra-repo-derived §7
kg_deps:
  def:linear-algebra-rank-nullity: []
  def:linear-algebra-left-null-space:
    - def:linear-algebra-rank-nullity
  thm:linear-algebra-rank-nullity-test:
    - def:linear-algebra-rank-nullity
exports:
  - def:linear-algebra-rank-nullity
  - def:linear-algebra-left-null-space
  - thm:linear-algebra-rank-nullity-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do rank and nullity divide the input directions of a linear map?

## Objections

One objection says that rank is only the number of pivots. Another says that
nullity is only the number of free variables. A third says that row rank,
column rank, kernel, and image are separate facts with no common theorem.

## On The Contrary

For a map out of an `n`-dimensional space, every input direction either
contributes to the image or is absorbed by the kernel, and the counts add to
`n`.

## Main Answer

> [!def] Rank Nullity {#def:linear-algebra-rank-nullity}
> For a linear map `T:V -> W`, the rank of `T` is `dim(im T)` and the nullity
> of `T` is `dim(ker T)`. For a matrix `A`, these are the dimensions of the
> column space and null space of `A`.

> [!def] Left null space {#def:linear-algebra-left-null-space}
> The left null space of an `m x n` matrix `A` is `ker(A^T)`, the set of
> vectors `y in R^m` such that `y^T A=0`.

Row reduction gives the computational route. Pivot columns in the original
matrix form a basis for the column space, so the number of pivots is the rank.
Free variables parametrize the null space, so the number of free variables is
the nullity. If `A` has `n` columns, then
`rank(A)+nullity(A)=n`.

Rank also equals the dimension of the row space. Row operations preserve the
solution set of `Ax=0` and reveal nonzero rows in echelon form; those nonzero
rows form a basis for the row space. Thus row rank and column rank agree, even
though row space lives in `R^n` and column space lives in `R^m`.

The fourth fundamental subspace is the left null space. It lives in the output
coordinate space `R^m`, not in the input space `R^n`. A vector in the left null
space gives a linear relation among rows of `A`, or equivalently a direction
perpendicular to every column of `A`.

Geometrically, rank measures reachable output directions. Nullity measures
input directions collapsed to zero. A map `R^3 -> R^2` with rank `2` and
nullity `1` sends all of space onto the plane `R^2` while losing one line of
input information.

### Load-Bearing Concepts

- rank as image dimension
- nullity as kernel dimension
- pivot columns and free variables
- row rank equals column rank
- fundamental subspaces: column, null, row, and left null spaces
- injective and surjective dimension tests

> [!thm] Rank Nullity Test {#thm:linear-algebra-rank-nullity-test}
> If `T:V -> W` is linear and `V` is finite-dimensional, then
> `dim(V)=rank(T)+nullity(T)`.
>
> [!proof]
> Choose a basis `k_1,...,k_r` for `ker(T)` and extend it to a basis
> `k_1,...,k_r,v_1,...,v_s` for `V`. The vectors
> `T(v_1),...,T(v_s)` span `im(T)` because every input is a combination of the
> extended basis and the kernel-basis part maps to zero. They are independent:
> if a combination maps to zero, then the corresponding combination of the
> `v_i` lies in the kernel, forcing all coefficients to be zero by basis
> independence. Thus `s=rank(T)` and `r=nullity(T)`.

> [!example] Pivot Count {#ex:rank-nullity-pivot-count}
> **Problem.** For `A=[1 2 0 1; 0 1 3 -2; 0 0 0 0]`, find rank and nullity.
>
> **Setup.** The matrix is already in echelon form.
>
> **Steps.**
>
> 1. Count pivot columns.
> 2. Count total columns.
> 3. Use `nullity = columns - rank`.
>
> **Answer.** There are two pivot columns and four columns. Therefore
> `rank(A)=2` and `nullity(A)=2`.
>
> **Check.** Rank-nullity gives `2+2=4`, the input dimension.

> [!example] Kernel Basis {#ex:rank-nullity-kernel-basis}
> **Problem.** Find a basis for the null space of
> `A=[1 2 0 1; 0 1 3 -2]`.
>
> **Setup.** Solve `Ax=0` with free variables `x_3=s` and `x_4=t`.
>
> **Steps.**
>
> 1. From row 2, `x_2=-3s+2t`.
> 2. From row 1, `x_1=-2x_2-t`.
> 3. Separate the `s` and `t` directions.
>
> **Answer.** `x_1=6s-5t`, so
> `x=s(6,-3,1,0)+t(-5,2,0,1)`. A null-space basis is
> `((6,-3,1,0),(-5,2,0,1))`.
>
> **Check.** Multiplying `A` by each basis vector gives zero.

> [!example] Left Null Space {#ex:rank-nullity-left-null-space}
> **Problem.** Find the left null space of `A=[1 0; 2 0; 3 0]`.
>
> **Setup.** Solve `A^T y=0` for `y in R^3`.
>
> **Steps.**
>
> 1. Compute `A^T=[1 2 3; 0 0 0]`.
> 2. Solve `y_1+2y_2+3y_3=0`.
> 3. Let `y_2=s` and `y_3=t`.
> 4. Separate parameter directions.
>
> **Answer.** `y=(-2s-3t,s,t)`, so a basis is
> `((-2,1,0),(-3,0,1))`.
>
> **Check.** Each basis vector is perpendicular to the single nonzero column
> `(1,2,3)`.

## Working Method

1. Row-reduce the matrix.
2. Count pivot columns for rank.
3. Count free variables or solve `Ax=0` for nullity.
4. Use original pivot columns for a column-space basis.
5. Use nonzero echelon rows for a row-space basis.
6. Find the left null space by solving `A^T y=0`.
7. Interpret injectivity as nullity `0` and surjectivity as rank equal to the
   codomain dimension.

## Common Failure Mode

The common mistake is using echelon pivot columns themselves as a basis for the
original column space. Row operations change columns. The repair is to identify
pivot positions after reduction, then return to the original matrix for the
actual column vectors.

## Practice Directions

Practice should include rank/nullity counts, null-space bases, column-space
bases, row-space bases, injective/surjective decisions, and one map described
without a matrix.

## Replies

To the first objection: pivot count computes rank because pivots identify a
basis for the image. To the second: free variables compute nullity because
they parametrize the kernel. To the third: rank-nullity is the common theorem
organizing all four subspace counts.

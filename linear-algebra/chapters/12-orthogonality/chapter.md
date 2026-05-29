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

How does perpendicularity produce projections and least-squares solutions?

## Objections

One objection says that projection onto a line is enough. Another says that
Gram-Schmidt is only an algorithm. A third says that least squares is a
statistics topic rather than linear algebra.

## On The Contrary

Orthogonal projection is the best-approximation theorem for subspaces, and
least squares is projection onto a column space.

## Main Answer

> [!def] Orthogonality {#def:linear-algebra-orthogonality}
> Vectors are orthogonal when their inner product is zero. The orthogonal
> complement `W^\perp` of a subspace `W` is the set of all vectors orthogonal
> to every vector in `W`.

If `q_1,...,q_k` is an orthonormal basis for a subspace `W`, then the
projection of `b` onto `W` is
`proj_W(b)=(b dot q_1)q_1+...+(b dot q_k)q_k`. The error
`b-proj_W(b)` is orthogonal to `W`. This orthogonality condition is the
verification test.

> [!prop] Orthonormal Projection Formula {#prop:orthogonality-projection-formula}
> For an orthonormal basis `q_1,...,q_k` of `W`, the vector
> `(b dot q_1)q_1+...+(b dot q_k)q_k` is the projection of `b` onto `W`.
> Its residual is orthogonal to each `q_i`, hence orthogonal to `W`.

Gram-Schmidt converts an independent list into an orthogonal or orthonormal
list spanning the same subspace. At each step, subtract the projections onto
the directions already built. Normalizing gives unit vectors. The process is
the conceptual source of QR factorization: a full-rank matrix `A` can be
written as `A=QR` with orthonormal columns in `Q` and upper triangular `R`.

Least squares solves inconsistent systems `Ax=b` by finding `x` so that `Ax`
is the projection of `b` onto the column space of `A`. The residual
`r=b-Ax` must be orthogonal to every column of `A`, which gives the normal
equations `A^T A x=A^T b`.

### Load-Bearing Concepts

- orthogonal complement
- projection onto a line and onto a subspace
- best approximation
- Gram-Schmidt
- QR viewpoint
- least squares and normal equations
- residual orthogonality

> [!thm] Orthogonality Test {#thm:linear-algebra-orthogonality-test}
> If `W` is a finite-dimensional subspace and `p` is in `W`, then `p` is the
> closest vector in `W` to `b` if and only if `b-p` is orthogonal to `W`.
>
> [!proof]
> For any `w` in `W`, write `b-w=(b-p)+(p-w)`. The vector `p-w` is in `W`, so
> it is orthogonal to `b-p`. By the Pythagorean theorem,
> `||b-w||^2=||b-p||^2+||p-w||^2`, which is minimized when `w=p`. Conversely,
> if the residual is not orthogonal to some direction in `W`, moving a small
> amount in that direction decreases the distance.

> [!example] Gram-Schmidt {#ex:orthogonality-gram-schmidt}
> **Problem.** Orthogonalize `v_1=(1,1,0)` and `v_2=(1,0,1)`.
>
> **Setup.** Keep `u_1=v_1` and subtract the projection of `v_2` onto `u_1`.
>
> **Steps.**
>
> 1. Compute `u_1 dot u_1=2` and `v_2 dot u_1=1`.
> 2. Set `u_2=v_2-(1/2)u_1`.
> 3. Check orthogonality.
>
> **Answer.** `u_2=(1,0,1)-(1/2)(1,1,0)=(1/2,-1/2,1)`.
>
> **Check.** `u_1 dot u_2=1/2-1/2+0=0`.

> [!example] Projection Onto An Orthonormal Basis {#ex:orthogonality-projection-subspace}
> **Problem.** Project `b=(2,3,4)` onto the subspace with orthonormal basis
> `q_1=(1,0,0)` and `q_2=(0,1/sqrt(2),1/sqrt(2))`.
>
> **Setup.** Use the orthonormal projection formula.
>
> **Steps.**
>
> 1. Compute `b dot q_1=2`.
> 2. Compute `b dot q_2=(3+4)/sqrt(2)=7/sqrt(2)`.
> 3. Add `(b dot q_1)q_1+(b dot q_2)q_2`.
>
> **Answer.** The projection is
> `(2,0,0)+(0,7/2,7/2)=(2,7/2,7/2)`.
>
> **Check.** The residual `b-p=(0,-1/2,1/2)` is orthogonal to both `q_1`
> and `q_2`.

> [!example] QR From Gram-Schmidt {#ex:orthogonality-qr-workflow}
> **Problem.** Find a QR factorization for `A=[1 1; 1 0]`.
>
> **Setup.** Apply Gram-Schmidt to the columns `a_1=(1,1)` and `a_2=(1,0)`.
>
> **Steps.**
>
> 1. Normalize `a_1` to get `q_1=(1/sqrt(2))(1,1)`.
> 2. Compute `r_12=q_1 dot a_2=1/sqrt(2)`.
> 3. Subtract `r_12 q_1` from `a_2`, giving `(1/2,-1/2)`.
> 4. Normalize to get `q_2=(1/sqrt(2))(1,-1)`.
>
> **Answer.** `Q=(1/sqrt(2))[1 1; 1 -1]` and
> `R=[sqrt(2) 1/sqrt(2); 0 1/sqrt(2)]`.
>
> **Check.** `Q^TQ=I`, `R` is upper triangular, and `QR=A`.

> [!example] Least Squares Line {#ex:orthogonality-least-squares-line}
> **Problem.** Fit `y=c+dx` to points `(0,1)`, `(1,2)`, `(2,2)` by least
> squares.
>
> **Setup.** Use `A=[1 0; 1 1; 1 2]` and `b=(1,2,2)`.
>
> **Steps.**
>
> 1. Compute `A^T A=[3 3; 3 5]`.
> 2. Compute `A^T b=(5,6)`.
> 3. Solve the normal equations.
>
> **Answer.** Solving `[3 3; 3 5](c,d)=(5,6)` gives `d=1/2` and `c=7/6`.
> The best-fit line is `y=7/6+(1/2)x`.
>
> **Check.** The residual is orthogonal to both columns of `A`.

## Working Method

1. Use orthonormal bases when possible; projections become coefficient sums.
2. For a general independent basis, first apply Gram-Schmidt or use normal
   equations.
3. For least squares, build `A`, compute `A^T A` and `A^T b`, and solve.
4. Verify by checking residual orthogonality.
5. Distinguish exact solution `Ax=b` from best approximation when `b` is not
   in the column space.

## Common Failure Mode

The common mistake is projecting onto a spanning list that is not orthogonal
as if it were orthonormal. The repair is to orthonormalize first or solve the
normal equations.

## Practice Directions

Practice should include line projection, subspace projection with an
orthonormal basis, Gram-Schmidt, QR construction, least squares through normal
equations, and residual checks.

## Replies

To the first objection: line projection is the one-dimensional case of a
subspace theorem. To the second: Gram-Schmidt preserves span while producing
orthogonal coordinates. To the third: least squares is projection onto a
column space.

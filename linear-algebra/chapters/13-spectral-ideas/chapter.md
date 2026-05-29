---
title: Spectral Ideas
status: tested
sources:
  - linear-algebra-repo-derived §13
kg_deps:
  def:linear-algebra-spectral-ideas: []
  thm:linear-algebra-spectral-ideas-test:
    - def:linear-algebra-spectral-ideas
exports:
  - def:linear-algebra-spectral-ideas
  - thm:linear-algebra-spectral-ideas-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

Why are symmetric matrices especially well behaved?

## Objections

One objection says that spectral ideas are only diagonalization again. Another
says that orthogonal diagonalization is a technical refinement. A third says
that SVD and PCA belong outside a first linear-algebra synthesis.

## On The Contrary

Real symmetric matrices have orthonormal eigenvector bases, and SVD extends
the same orthogonal-coordinate idea to rectangular matrices.

## Main Answer

> [!def] Spectral Ideas {#def:linear-algebra-spectral-ideas}
> Spectral analysis studies a linear map through its eigenvalues, eigenspaces,
> and orthogonal decompositions. For a real symmetric matrix `A=A^T`, the
> spectral theorem gives an orthonormal eigenbasis and a factorization
> `A=QDQ^T`.

The hypotheses matter. A general square matrix may fail to diagonalize, and a
diagonalizable matrix may require a nonorthogonal basis. Real symmetric
matrices are different: their eigenvalues are real, eigenvectors for distinct
eigenvalues are orthogonal, and the whole space has an orthonormal eigenbasis.

Orthogonal diagonalization is stronger than ordinary diagonalization because
`Q^{-1}=Q^T`. This makes computations stable and geometric. Quadratic forms
become transparent: if `A=QDQ^T` and `y=Q^T x`, then `x^T A x=y^T D y`, so the
signs of eigenvalues classify the form as positive definite, negative
definite, indefinite, or semidefinite.

> [!def] Singular Value Decomposition {#def:spectral-ideas-svd}
> A singular value decomposition writes an `m x n` matrix as
> `A=U Sigma V^T`, where the columns of `V` are orthonormal input directions,
> the columns of `U` are orthonormal output directions, and the nonnegative
> diagonal entries of `Sigma` are stretch factors.

SVD is the rectangular analogue of orthogonal diagonalization. It does not ask
for `Ax=lambda x`, which only makes sense for square maps from a space to
itself. Instead it asks which orthogonal input directions are stretched into
orthogonal output directions. The singular values are the square roots of the
eigenvalues of `A^T A`; the right singular vectors are eigenvectors of
`A^T A`.

> [!def] Principal Component Routing {#def:spectral-ideas-pca}
> PCA chooses orthogonal directions in centered data that maximize variance.
> Equivalently, it applies the spectral theorem to the sample covariance
> matrix or uses the right singular vectors of the centered data matrix.

The PCA bridge is source-aligned but still first-course: it is just
orthogonality plus variance. If a centered data matrix has singular values
`sigma_1 >= sigma_2 >= ...`, then the first principal direction captures the
largest share of squared length, and the ratio
`sigma_1^2/(sigma_1^2+sigma_2^2+...)` reports the one-dimensional explained
variance in this simplified setting.

### Load-Bearing Concepts

- real symmetric hypotheses
- orthogonal eigenvectors
- orthogonal diagonalization `A=QDQ^T`
- quadratic forms and signs of eigenvalues
- SVD as orthogonal stretch decomposition
- PCA and compression bridge

> [!thm] Spectral Ideas Test {#thm:linear-algebra-spectral-ideas-test}
> If `A` is real symmetric and `u,v` are eigenvectors for distinct eigenvalues
> `lambda` and `mu`, then `u` and `v` are orthogonal.
>
> [!proof]
> Since `A` is symmetric, `(Au) dot v = u dot (Av)`. The left side is
> `lambda(u dot v)` and the right side is `mu(u dot v)`. Thus
> `(lambda-mu)(u dot v)=0`. Because `lambda != mu`, we get `u dot v=0`.

> [!example] Orthogonal Diagonalization {#ex:spectral-ideas-orthogonal-diagonalization}
> **Problem.** Orthogonally diagonalize `A=[2 1; 1 2]`.
>
> **Setup.** Find eigenvalues and choose unit eigenvectors.
>
> **Steps.**
>
> 1. The eigenvalues are `3` and `1`.
> 2. Unit eigenvectors are `(1/sqrt(2))(1,1)` and `(1/sqrt(2))(1,-1)`.
> 3. Put them into `Q` and the eigenvalues into `D`.
>
> **Answer.** `Q=(1/sqrt(2))[1 1; 1 -1]` and `D=[3 0; 0 1]`, so
> `A=QDQ^T`.
>
> **Check.** The columns of `Q` are orthonormal, so `Q^TQ=I`.

> [!example] Quadratic Form Classification {#ex:spectral-ideas-quadratic-form}
> **Problem.** Classify `q(x,y)=2x^2+2xy+2y^2`.
>
> **Setup.** Use the symmetric matrix `A=[2 1; 1 2]`.
>
> **Steps.**
>
> 1. Use eigenvalues from the previous example.
> 2. Check their signs.
> 3. Translate to the quadratic form.
>
> **Answer.** The eigenvalues are `3` and `1`, both positive. Therefore the
> quadratic form is positive definite.
>
> **Check.** The form is positive for every nonzero vector.

> [!example] A Small SVD Computation {#ex:spectral-ideas-small-svd}
> **Problem.** Find an SVD-style description of `A=[3 0; 0 1]` and explain
> what it says geometrically.
>
> **Setup.** Since `A` is already diagonal with positive entries, inspect
> `A^T A`.
>
> **Steps.**
>
> 1. Compute `A^T A=[9 0; 0 1]`.
> 2. The eigenvectors are `e_1=(1,0)` and `e_2=(0,1)`.
> 3. The singular values are `sqrt(9)=3` and `sqrt(1)=1`.
> 4. Because `Ae_1=3e_1` and `Ae_2=e_2`, the left singular directions are
>    also `e_1` and `e_2`.
>
> **Answer.** One SVD is `A=U Sigma V^T` with `U=I`, `V=I`, and
> `Sigma=[3 0; 0 1]`. The map stretches the horizontal direction by `3` and
> the vertical direction by `1`.
>
> **Check.** `U Sigma V^T=[3 0; 0 1]`, and the columns of `U` and `V` are
> orthonormal.

> [!example] Rank-One SVD Approximation {#ex:spectral-ideas-rank-one-svd}
> **Problem.** For `A=[4 0; 0 2]`, find the best rank-one SVD approximation
> and the squared-energy share it retains.
>
> **Setup.** Keep the largest singular value and its singular directions.
>
> **Steps.**
>
> 1. `A^T A=[16 0; 0 4]`, so the singular values are `4` and `2`.
> 2. The leading right and left singular direction is `e_1`.
> 3. The rank-one approximation keeps `4 e_1 e_1^T`.
> 4. Compare retained squared singular value with total squared singular
>    values.
>
> **Answer.** The rank-one approximation is `[4 0; 0 0]`. It retains
> `4^2/(4^2+2^2)=16/20=0.8`, or `80%`, of the squared energy.
>
> **Check.** The discarded part has singular value `2`, so the lost squared
> energy is `4`, exactly `20%` of the total.

> [!example] PCA From A Centered Data Matrix {#ex:spectral-ideas-pca-variance}
> **Problem.** A centered data matrix has singular values `6` and `2`. What
> fraction of total squared variation is captured by the first principal
> direction?
>
> **Setup.** PCA variance shares are computed from squared singular values.
>
> **Steps.**
>
> 1. Square the singular values: `6^2=36` and `2^2=4`.
> 2. Add total squared variation: `36+4=40`.
> 3. Divide the leading squared singular value by the total.
>
> **Answer.** The first principal direction captures `36/40=0.9`, or `90%`,
> of the squared variation.
>
> **Check.** The answer is a proportion between `0` and `1`, and it increases
> when the leading singular value dominates.

## Working Method

1. Check symmetry before using the real spectral theorem.
2. Find eigenvalues and eigenspaces.
3. Choose orthonormal eigenvectors, using Gram-Schmidt inside repeated
   eigenspaces if needed.
4. Assemble `Q` and `D`, then verify `Q^TQ=I` and `AQ=QD`.
5. For rectangular matrices, compute through `A^T A` to identify right
   singular directions and singular values.
6. For centered data, interpret squared singular values as variance carried by
   orthogonal principal directions.

## Common Failure Mode

The common mistake is applying symmetric-matrix conclusions to a nonsymmetric
matrix. The repair is to check `A=A^T` before claiming real eigenvalues,
orthogonal eigenspaces, or `QDQ^T`.

## Practice Directions

Practice should include orthogonal diagonalization, hypothesis checking,
quadratic-form classification, contrast with nonsymmetric diagonalization,
SVD singular-value computation, rank-one approximation, and PCA variance-share
calculations.

## Replies

To the first objection: spectral ideas add orthogonality and geometry to
diagonalization. To the second: orthogonality makes the change of coordinates
length-preserving. To the third: SVD and PCA are the natural first bridge from
spectral structure to data and rectangular matrices.

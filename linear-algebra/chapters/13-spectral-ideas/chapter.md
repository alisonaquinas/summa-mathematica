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

Singular value decomposition is the rectangular analogue. Every `m x n`
matrix has a factorization `A=U Sigma V^T` with orthonormal columns in `U` and
`V` and nonnegative singular values on `Sigma`. SVD describes domain
directions, output directions, and stretch factors. PCA uses eigenvectors of a
covariance matrix, or equivalently singular vectors of centered data, to find
orthogonal directions of greatest variance.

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

## Working Method

1. Check symmetry before using the real spectral theorem.
2. Find eigenvalues and eigenspaces.
3. Choose orthonormal eigenvectors, using Gram-Schmidt inside repeated
   eigenspaces if needed.
4. Assemble `Q` and `D`, then verify `Q^TQ=I` and `AQ=QD`.
5. For rectangular matrices or data problems, switch to SVD language rather
   than forcing ordinary eigenvalue diagonalization.

## Common Failure Mode

The common mistake is applying symmetric-matrix conclusions to a nonsymmetric
matrix. The repair is to check `A=A^T` before claiming real eigenvalues,
orthogonal eigenspaces, or `QDQ^T`.

## Practice Directions

Practice should include orthogonal diagonalization, hypothesis checking,
quadratic-form classification, contrast with nonsymmetric diagonalization, and
a short SVD/PCA interpretation.

## Replies

To the first objection: spectral ideas add orthogonality and geometry to
diagonalization. To the second: orthogonality makes the change of coordinates
length-preserving. To the third: SVD and PCA are the natural first bridge from
spectral structure to data and rectangular matrices.

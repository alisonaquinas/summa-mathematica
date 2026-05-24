---
title: Linear Algebra Synthesis
status: tested
sources:
  - linear-algebra-repo-derived §14
kg_deps:
  def:linear-algebra-linear-algebra-synthesis: []
  thm:linear-algebra-linear-algebra-synthesis-test:
    - def:linear-algebra-linear-algebra-synthesis
exports:
  - def:linear-algebra-linear-algebra-synthesis
  - thm:linear-algebra-linear-algebra-synthesis-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does one choose the right linear-algebra tool in a mixed problem?

## Objections

One objection says that each chapter has its own recipe, so synthesis is just
review. Another says that computation should decide the method. A third says
that geometric language slows down problem solving.

## On The Contrary

A complete solution names the object, chooses a representation, preserves the
right invariant, and verifies the result in the original problem.

## Main Answer

> [!def] Linear Algebra Synthesis {#def:linear-algebra-linear-algebra-synthesis}
> Linear-algebra synthesis is the habit of routing a problem by object,
> representation, invariant, and verification rather than by surface notation.

The same matrix can ask different questions. In `Ax=b`, the question may be
consistency, a least-squares approximation, a column-space membership test, or
an inverse computation. In `Av=lambda v`, the question is eigendirection. In
`x^T A x`, the question is often spectral signs. In `A=PDP^{-1}` or
`A=QDQ^T`, the question is a coordinate system in which the map is simple.

The main routing checks are:

- Use row reduction for systems, span membership, pivots, rank, nullity, and
  bases extracted from generated subspaces.
- Use kernel and image for linear-map structure, injectivity, and
  surjectivity.
- Use determinants for square-matrix invertibility, volume scaling, and quick
  `2 x 2` or `3 x 3` tests.
- Use eigenvalues and diagonalization for invariant directions, powers, and
  dynamics.
- Use orthogonality, projections, and least squares when exact consistency
  fails or best approximation is requested.
- Use SVD language for rectangular stretch structure, compression, and PCA.

Synthesis also includes negative routing. Do not use determinants for
nonsquare matrices. Do not use ordinary diagonalization when a matrix lacks an
eigenbasis. Do not use symmetric spectral conclusions without checking
symmetry. Do not project by coefficient formulas unless the basis is
orthonormal.

### Load-Bearing Concepts

- object: vector, matrix, map, subspace, inner-product space
- representation: augmented matrix, coordinate matrix, basis, factorization
- invariant: solution set, span, dimension, determinant, eigenspace, norm
- verification: substitution, closure, pivot count, determinant, `AP=PD`,
  residual orthogonality

> [!thm] Linear Algebra Synthesis Test {#thm:linear-algebra-linear-algebra-synthesis-test}
> A linear-algebra solution is complete when its computation preserves the
> invariant named by the problem and the final answer is checked in the
> original representation.
>
> [!proof]
> Linear-algebra methods replace one representation by another: equations by
> row-equivalent matrices, maps by coordinate matrices, bases by coordinate
> vectors, and quadratic forms by diagonal forms. Each replacement is justified
> only because it preserves a specific invariant. If the invariant is not named
> or the final result is not checked back in the original representation, the
> computation may answer a different question.

> [!example] Mixed System And Least Squares {#ex:linear-algebra-synthesis-mixed-least-squares}
> **Problem.** For `A=[1 0; 1 1; 1 2]` and `b=(1,2,2)`, decide whether
> `Ax=b` is consistent. If not, find the least-squares solution.
>
> **Setup.** First test column-space membership, then project onto the column
> space if needed.
>
> **Steps.**
>
> 1. Row-reduce `[A | b]` to test consistency.
> 2. If inconsistent, solve `A^T A x=A^T b`.
> 3. Check residual orthogonality.
>
> **Answer.** The three points are not exactly collinear, so `Ax=b` is
> inconsistent. The normal equations give `x=(7/6,1/2)`, representing the line
> `y=7/6+(1/2)t`.
>
> **Check.** `A^T(b-Ax)=0`, so the residual is orthogonal to the column space.

> [!example] Routing A Square Matrix {#ex:linear-algebra-synthesis-square-routing}
> **Problem.** For `A=[4 1; 2 3]`, choose tools to answer: is `A` invertible,
> what are its invariant directions, and how can `A^k` be computed?
>
> **Setup.** Use determinant for invertibility, eigenvalues for invariant
> directions, and diagonalization for powers.
>
> **Steps.**
>
> 1. Compute `det(A)=10`.
> 2. Find eigenvalues `5` and `2`.
> 3. Use eigenvectors to form `P` and `D`.
>
> **Answer.** Nonzero determinant gives invertibility. Eigenvectors
> `(1,1)` and `(1,-2)` give the invariant directions. With
> `P=[1 1; 1 -2]` and `D=[5 0; 0 2]`, powers are `A^k=PD^kP^{-1}`.
>
> **Check.** `AP=PD`, so the diagonalization is correctly aligned.

## Working Method

1. Ask what object the problem is really about.
2. Choose the representation that exposes the requested invariant.
3. Use a method whose legal steps preserve that invariant.
4. Interpret the result geometrically or structurally.
5. Verify in the original notation.

## Common Failure Mode

The common mistake is choosing a familiar computation before identifying the
question. The repair is to write one sentence naming the invariant before any
calculation: solution set, span, rank, determinant, eigenspace, norm, or
projection.

## Practice Directions

Practice should mix systems, spans, kernels, images, determinants,
eigenvalues, diagonalization, projections, least squares, and SVD routing. Each
solution should include a rejected method and the reason it was rejected.

## Replies

To the first objection: synthesis is not a recipe list; it is method
selection. To the second: computation should follow the invariant, not choose
it. To the third: geometry is often the fastest way to catch a computation
that answers the wrong question.

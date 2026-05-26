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

> [!def] Method Router {#def:linear-algebra-method-router}
> A method router is a short decision record that names the object, the
> requested invariant, the tool chosen, one tempting tool rejected, and the
> verification equation or condition.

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
- rejected method: a plausible but illegal or inefficient route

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

> [!example] Network Flow Routing {#ex:linear-algebra-synthesis-network-flow}
> **Problem.** A directed network incidence matrix `B` sends edge flows to net
> vertex imbalance. For
> `B=[1 -1 0; 0 1 -1; -1 0 1]`, decide whether the demand vector
> `d=(1,-1,0)` is feasible as `Bx=d`.
>
> **Setup.** This is a column-space question, not a determinant question,
> because `B` is `3 x 3` but the row sum is zero and incidence matrices have
> built-in dependence.
>
> **Steps.**
>
> 1. Check the necessary conservation condition: entries of `d` sum to `0`.
> 2. Solve one route: choose edge flows `x=(1,0,0)`.
> 3. Verify `Bx=(1,0,-1)`, which misses the requested demand.
> 4. Adjust by solving equations: `x_1-x_2=1`, `x_2-x_3=-1`,
>    `-x_1+x_3=0`; one solution is `x=(1,0,1)`.
>
> **Answer.** The demand is feasible; `x=(1,0,1)` gives
> `Bx=(1,-1,0)`.
>
> **Check.** Substitution verifies the demand, and the zero-sum condition
> explains why feasibility is possible.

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

> [!example] Markov Dynamics And Steady State {#ex:linear-algebra-synthesis-markov}
> **Problem.** For the column-stochastic matrix
> `P=[0.8 0.3; 0.2 0.7]`, find the steady distribution.
>
> **Setup.** Do not diagonalize first. A steady distribution is an eigenvector
> for eigenvalue `1` whose entries sum to `1`.
>
> **Steps.**
>
> 1. Solve `(P-I)x=0`, giving equations `-0.2x_1+0.3x_2=0` and
>    `0.2x_1-0.3x_2=0`.
> 2. Use `x_1=1.5x_2`.
> 3. Normalize: if `x_2=2`, then `x_1=3`, so total is `5`.
>
> **Answer.** The steady distribution is `(3/5,2/5)`.
>
> **Check.** `P(3/5,2/5)^T=(3/5,2/5)^T`, and the entries sum to `1`.

> [!example] Image Compression Routing {#ex:linear-algebra-synthesis-compression}
> **Problem.** A grayscale image block is modeled by
> `A=[3 0; 0 1]`. If a rank-one approximation is required, which direction
> should be kept?
>
> **Setup.** This is rectangular/stretch routing, so use SVD rather than
> determinant or ordinary diagonalization.
>
> **Steps.**
>
> 1. The singular values are `3` and `1`.
> 2. The largest stretch is along `e_1`.
> 3. The rank-one approximation keeps the `3e_1e_1^T` component and discards
>    the smaller vertical component.
>
> **Answer.** Keep the horizontal singular direction; the rank-one model is
> `[3 0; 0 0]`.
>
> **Check.** The kept component has the largest singular value and therefore
> preserves the largest squared energy contribution, `9` out of `10`.

> [!example] Coordinate And Verification Capstone {#ex:linear-algebra-synthesis-coordinate-capstone}
> **Problem.** In the basis `B=((1,1),(1,-1))`, the coordinate vector of `v`
> is `[v]_B=(2,3)`. Find `v` in standard coordinates and explain which tool is
> being used.
>
> **Setup.** This is not a system-consistency or eigenvalue problem. It is a
> coordinate-representation problem.
>
> **Steps.**
>
> 1. Form the basis matrix `P=[1 1; 1 -1]`.
> 2. Convert by multiplication: `v=P[v]_B`.
> 3. Compute `P(2,3)^T=(5,-1)^T`.
>
> **Answer.** The standard-coordinate vector is `v=(5,-1)`.
>
> **Check.** `2(1,1)+3(1,-1)=(5,-1)`, so the answer is verified in the
> original basis notation.

## Working Method

1. Ask what object the problem is really about.
2. Choose the representation that exposes the requested invariant.
3. Use a method whose legal steps preserve that invariant.
4. Interpret the result geometrically or structurally.
5. Name one attractive method that was rejected and why.
6. Verify in the original notation.

## Capstone Routing Table

| Problem signal | Primary tool | Rejected tool | Verification |
| --- | --- | --- | --- |
| exact system or span membership | row reduction | determinant for nonsquare matrices | substitute into `Ax=b` |
| best fit or noisy data | projection / least squares | exact solve after inconsistency | residual orthogonality |
| square invertibility | determinant or pivots | eigenvalues alone | inverse test or nonzero determinant |
| powers or steady dynamics | eigenvectors / diagonalization | row reduction of every iterate | `AP=PD` or `Px=x` |
| centered data directions | SVD / PCA | ordinary diagonalization of rectangular data | variance share from squared singular values |
| coordinate conversion | basis matrix | treating coordinates as standard vectors | recombine basis vectors |

## Common Failure Mode

The common mistake is choosing a familiar computation before identifying the
question. The repair is to write one sentence naming the invariant before any
calculation: solution set, span, rank, determinant, eigenspace, norm, or
projection.

## Practice Directions

Practice should mix systems, spans, kernels, images, determinants,
eigenvalues, diagonalization, projections, least squares, coordinate changes,
network incidence matrices, Markov dynamics, image compression, and SVD/PCA
routing. Each solution should include a rejected method and the reason it was
rejected.

## Replies

To the first objection: synthesis is not a recipe list; it is method
selection. To the second: computation should follow the invariant, not choose
it. To the third: geometry is often the fastest way to catch a computation
that answers the wrong question.

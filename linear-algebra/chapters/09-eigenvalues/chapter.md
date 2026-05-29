---
title: Eigenvalues
status: tested
sources:
  - linear-algebra-repo-derived §9
kg_deps:
  def:linear-algebra-eigenvalues: []
  def:linear-algebra-eigen-dynamics:
    - def:linear-algebra-eigenvalues
  thm:linear-algebra-eigenvalues-test:
    - def:linear-algebra-eigenvalues
exports:
  - def:linear-algebra-eigenvalues
  - def:linear-algebra-eigen-dynamics
  - thm:linear-algebra-eigenvalues-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

When does a matrix act by stretching a direction without turning it?

## Objections

One objection says that eigenvalues are just roots of a polynomial. Another
says that diagonal matrices are enough examples. A third says that algebraic
and geometric multiplicity are advanced distractions.

## On The Contrary

Eigenvectors identify invariant directions, and the characteristic polynomial
is the computational test for when such directions exist.

## Main Answer

> [!def] Eigenvalues {#def:linear-algebra-eigenvalues}
> For a square matrix `A`, a nonzero vector `v` is an eigenvector with
> eigenvalue `lambda` when `Av=lambda v`. The eigenspace for `lambda` is
> `ker(A-lambda I)`.

> [!def] Eigen-dynamics {#def:linear-algebra-eigen-dynamics}
> Eigen-dynamics studies repeated application of a matrix by decomposing an
> initial vector into eigenvector directions, where each direction is scaled
> by powers of its eigenvalue.

The vector must be nonzero. The zero vector satisfies `A0=lambda 0` for every
`lambda`, so it carries no direction information. An eigenvector spans a line
that the matrix sends back into itself. On that line, the map acts as scalar
multiplication by `lambda`.

To find eigenvalues, solve `det(A-lambda I)=0`. This determinant is the
characteristic polynomial. After finding a root `lambda`, compute the
eigenspace by solving `(A-lambda I)x=0`.

Algebraic multiplicity is the multiplicity of `lambda` as a root of the
characteristic polynomial. Geometric multiplicity is the dimension of its
eigenspace. The geometric multiplicity is at least `1` for an eigenvalue and
never exceeds the algebraic multiplicity. The comparison becomes decisive for
diagonalization.

Eigenvalues are useful because powers simplify on eigenvectors:
if `Av=lambda v`, then `A^k v=lambda^k v`. This supports discrete dynamics,
stability checks, Markov-chain motifs, and later diagonalization.

When an initial state is a combination of eigenvectors, each component evolves
separately. If `x_0=c_1v_1+c_2v_2` and `Av_i=lambda_i v_i`, then
`A^k x_0=c_1 lambda_1^k v_1+c_2 lambda_2^k v_2`. Large eigenvalues dominate,
eigenvalues with absolute value below `1` decay, and negative eigenvalues
alternate signs.

### Load-Bearing Concepts

- eigenvector as nonzero invariant direction
- eigenspace `ker(A-lambda I)`
- characteristic polynomial
- algebraic and geometric multiplicity
- powers and dynamics along eigendirections

> [!thm] Eigenvalues Test {#thm:linear-algebra-eigenvalues-test}
> A scalar `lambda` is an eigenvalue of `A` if and only if
> `det(A-lambda I)=0`.
>
> [!proof]
> A scalar `lambda` is an eigenvalue exactly when there is a nonzero vector
> `v` with `(A-lambda I)v=0`. That means the homogeneous system
> `(A-lambda I)x=0` has a nontrivial solution. A square matrix has a nontrivial
> null space exactly when it is not invertible, and by the determinant test
> this occurs exactly when `det(A-lambda I)=0`.

> [!example] Characteristic Polynomial {#ex:eigenvalues-characteristic-polynomial}
> **Problem.** Find the eigenvalues of `A=[4 1; 2 3]`.
>
> **Setup.** Compute `det(A-lambda I)`.
>
> **Steps.**
>
> 1. Form `[4-lambda 1; 2 3-lambda]`.
> 2. Compute the determinant.
> 3. Solve the resulting quadratic.
>
> **Answer.** The determinant is `(4-lambda)(3-lambda)-2`, which simplifies to
> `lambda^2-7lambda+10=(lambda-5)(lambda-2)`. The eigenvalues are `5` and `2`.
>
> **Check.** The trace is `7` and determinant is `10`, matching sum and product
> of the eigenvalues.

> [!example] Eigenspace Computation {#ex:eigenvalues-eigenspace-computation}
> **Problem.** Find an eigenvector for eigenvalue `5` of `A=[4 1; 2 3]`.
>
> **Setup.** Solve `(A-5I)x=0`.
>
> **Steps.**
>
> 1. Compute `A-5I=[-1 1; 2 -2]`.
> 2. Solve `-x+y=0`.
> 3. Choose a nonzero vector in the solution line.
>
> **Answer.** The eigenspace is `span((1,1))`, so `(1,1)` is an eigenvector.
>
> **Check.** `A(1,1)=(5,5)=5(1,1)`.

> [!example] Powers Along Eigendirections {#ex:eigenvalues-powers-dynamics}
> **Problem.** Let `A` have eigenvectors `v_1=(1,1)` with eigenvalue `5` and
> `v_2=(1,-2)` with eigenvalue `2`. If `x_0=3v_1-v_2`, compute `A^4 x_0`.
>
> **Setup.** Eigenspace coordinates evolve by powers of eigenvalues.
>
> **Steps.**
>
> 1. Keep the starting coefficients `3` and `-1`.
> 2. Scale the `v_1` component by `5^4`.
> 3. Scale the `v_2` component by `2^4`.
> 4. Recombine the two eigenvector components.
>
> **Answer.** `A^4x_0=3*5^4 v_1-2^4 v_2=1875v_1-16v_2`.
>
> **Check.** The `5`-eigendirection dominates after repeated application.

## Working Method

1. Confirm the matrix is square.
2. Compute `det(A-lambda I)`.
3. Factor the characteristic polynomial.
4. For each root, solve `(A-lambda I)x=0`.
5. Check at least one eigenvector by direct multiplication.
6. Record algebraic and geometric multiplicities when repeated roots occur.

## Common Failure Mode

The common mistake is solving `det(lambda I-A)=0` in one problem and
`det(A-lambda I)=0` in another, then mixing signs. The roots are the same, but
intermediate coefficients may differ by a sign. The repair is to choose one
convention and check with trace and determinant in `2 x 2` cases.

## Practice Directions

Practice should include non-diagonal `2 x 2` matrices, repeated eigenvalues,
eigenspace bases, direct verification, and powers/dynamics along
eigendirections.

## Replies

To the first objection: the polynomial is the test for invariant directions,
not the idea itself. To the second: diagonal matrices hide the real workflow.
To the third: multiplicities explain why some matrices with repeated roots do
not diagonalize.

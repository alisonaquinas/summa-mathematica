---
title: Diagonalization
status: tested
sources:
  - linear-algebra-repo-derived §10
kg_deps:
  def:linear-algebra-diagonalization: []
  thm:linear-algebra-diagonalization-test:
    - def:linear-algebra-diagonalization
exports:
  - def:linear-algebra-diagonalization
  - thm:linear-algebra-diagonalization-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

When can a matrix be replaced by a diagonal matrix in a better basis?

## Objections

One objection says that having eigenvalues is enough for diagonalization.
Another says that `A=PDP^{-1}` is only a computational trick. A third says
that repeated eigenvalues always cause failure.

## On The Contrary

Diagonalization is possible exactly when there is a basis of eigenvectors.

## Main Answer

> [!def] Diagonalization {#def:linear-algebra-diagonalization}
> A square matrix `A` is diagonalizable when there is an invertible matrix `P`
> and a diagonal matrix `D` such that `A=PDP^{-1}`. The columns of `P` are a
> basis of eigenvectors, and the corresponding diagonal entries of `D` are
> their eigenvalues.

The equation `A=PDP^{-1}` says: convert a vector into eigenvector coordinates,
scale each coordinate by its eigenvalue, then convert back. This makes powers
easy: `A^k=PD^kP^{-1}`.

Distinct eigenvalues always produce independent eigenvectors. Therefore an
`n x n` matrix with `n` distinct eigenvalues is diagonalizable. Repeated
eigenvalues require more care. For each eigenvalue, compare algebraic
multiplicity with geometric multiplicity. Diagonalization succeeds exactly
when the total number of independent eigenvectors is `n`, equivalently when
each eigenspace supplies enough dimensions to match its algebraic multiplicity.

Failure is structural, not cosmetic. A matrix can have the right eigenvalue
count as roots but too few eigenvectors. Then no change of basis can make the
map act by independent coordinate scalings.

> [!prop] Powers Through Diagonalization {#prop:diagonalization-powers}
> If `A=PDP^{-1}`, then for every positive integer `k`,
> `A^k=PD^kP^{-1}`. The formula is valid only after `P` has been verified as
> an eigenvector basis, for example by checking `AP=PD`.

### Load-Bearing Concepts

- eigenbasis
- similarity `A=PDP^{-1}`
- assembling `P` and `D`
- checking `AP=PD`
- algebraic versus geometric multiplicity
- powers and dynamics

> [!thm] Diagonalization Test {#thm:linear-algebra-diagonalization-test}
> An `n x n` matrix `A` is diagonalizable if and only if `R^n` or `C^n` has a
> basis of eigenvectors of `A`.
>
> [!proof]
> If `A=PDP^{-1}`, then `AP=PD`. Column `i` of this equation says
> `A p_i=d_i p_i`, so the columns of the invertible matrix `P` are a basis of
> eigenvectors. Conversely, if `p_1,...,p_n` is an eigenvector basis with
> eigenvalues `d_1,...,d_n`, put those vectors into `P` and those eigenvalues
> on the diagonal of `D`. Then `AP=PD`, and multiplying by `P^{-1}` gives
> `A=PDP^{-1}`.

> [!example] Full Diagonalization {#ex:diagonalization-full-workflow}
> **Problem.** Diagonalize `A=[4 1; 2 3]`.
>
> **Setup.** Use the eigenvalues and eigenspaces from the previous chapter.
>
> **Steps.**
>
> 1. Eigenvalues are `5` and `2`.
> 2. Choose eigenvectors `(1,1)` for `5` and `(1,-2)` for `2`.
> 3. Put eigenvectors into `P` in the same order as eigenvalues in `D`.
>
> **Answer.** `P=[1 1; 1 -2]` and `D=[5 0; 0 2]`. Then `A=PDP^{-1}`.
>
> **Check.** `AP=[5 2; 5 -4]` and `PD=[5 2; 5 -4]`, so `AP=PD`.

> [!example] Repeated Eigenvalue Failure {#ex:diagonalization-repeated-failure}
> **Problem.** Decide whether `A=[2 1; 0 2]` is diagonalizable.
>
> **Setup.** Compute the eigenspace for the repeated eigenvalue.
>
> **Steps.**
>
> 1. The only eigenvalue is `2`, with algebraic multiplicity `2`.
> 2. Solve `(A-2I)x=0`.
> 3. Count independent eigenvectors.
>
> **Answer.** `A-2I=[0 1; 0 0]`, so `y=0` and the eigenspace is
> `span((1,0))`. Its dimension is `1`, not `2`.
>
> **Check.** There is no eigenvector basis, so `A` is not diagonalizable.

> [!example] Repeated Eigenvalue Success {#ex:diagonalization-repeated-success}
> **Problem.** Decide whether `A=[3 0; 0 3]` is diagonalizable, even though
> its only eigenvalue is repeated.
>
> **Setup.** Compare algebraic and geometric multiplicity for `lambda=3`.
>
> **Steps.**
>
> 1. The characteristic polynomial is `(3-lambda)^2`.
> 2. `A-3I` is the zero matrix.
> 3. The eigenspace is all of `R^2`.
>
> **Answer.** The eigenspace has dimension `2`, so there is an eigenbasis.
> The matrix is diagonalizable; take `P=I` and `D=[3 0; 0 3]`.
>
> **Check.** Repetition did not cause failure because the repeated eigenspace
> supplied two independent eigenvectors.

> [!example] Powers From Diagonalization {#ex:diagonalization-powers}
> **Problem.** For `A=[4 1; 2 3]`, compute `A^3` using the diagonalization
> from the full workflow example.
>
> **Setup.** Use `P=[1 1; 1 -2]`, `D=[5 0; 0 2]`, and
> `P^{-1}=(1/-3)[-2 -1; -1 1]`.
>
> **Steps.**
>
> 1. Replace `D` by `D^3=[125 0; 0 8]`.
> 2. Compute `PD^3=[125 8; 125 -16]`.
> 3. Multiply by `P^{-1}`.
>
> **Answer.** `A^3=P D^3 P^{-1}=[86 39; 78 47]`.
>
> **Check.** Direct multiplication gives `A^2=[18 7; 14 11]` and
> `A^3=A^2A=[86 39; 78 47]`.

## Working Method

1. Find all eigenvalues and algebraic multiplicities.
2. Find a basis for each eigenspace.
3. Count the total number of independent eigenvectors.
4. If the count is `n`, assemble `P` from eigenvectors and `D` from matching
   eigenvalues.
5. Verify with `AP=PD`.
6. Use `A^k=PD^kP^{-1}` only after diagonalization has been verified.

## Common Failure Mode

The common mistake is putting eigenvalues in `D` in an order that does not
match the columns of `P`. The repair is to label each eigenvector with its
eigenvalue and check `AP=PD`.

## Practice Directions

Practice should include a matrix with distinct eigenvalues, a repeated
eigenvalue that succeeds, a repeated eigenvalue that fails, and a full power
computation using `PD^kP^{-1}` with an `AP=PD` check.

## Replies

To the first objection: eigenvalues alone do not guarantee enough
eigenvectors. To the second: `A=PDP^{-1}` is a basis-change statement. To the
third: repeated eigenvalues require checking eigenspace dimension; they do not
automatically fail.

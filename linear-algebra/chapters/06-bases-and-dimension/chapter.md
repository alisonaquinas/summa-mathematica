---
title: Bases And Dimension
status: tested
sources:
  - linear-algebra-repo-derived §6
kg_deps:
  def:linear-algebra-bases-and-dimension: []
  thm:linear-algebra-bases-and-dimension-test:
    - def:linear-algebra-bases-and-dimension
exports:
  - def:linear-algebra-bases-and-dimension
  - thm:linear-algebra-bases-and-dimension-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does a basis turn vectors into coordinates?

## Objections

One objection says that any spanning list should be called a basis. Another
says that independence is only a technical condition. A third says that
dimension is just a count of entries in a coordinate vector.

## On The Contrary

A basis is both spanning and nonredundant, so each vector has exactly one
coordinate description in that basis.

## Main Answer

> [!def] Bases And Dimension {#def:linear-algebra-bases-and-dimension}
> A basis for a vector space `V` is a list of vectors that spans `V` and is
> linearly independent. The dimension of a finite-dimensional vector space is
> the number of vectors in any basis.

Spanning means every vector in the space can be built from the list.
Independence means no vector has two different coefficient recipes. Together
they make coordinates meaningful. If `B=(b_1,...,b_n)` is a basis and
`v=c_1b_1+...+c_nb_n`, then the coordinate vector of `v` relative to `B` is
`[v]_B=(c_1,...,c_n)`.

Row reduction tests both conditions. Put candidate basis vectors as columns.
Pivot in every row means the columns span the ambient space. Pivot in every
column means the columns are independent. For a subspace, the pivot columns of
the original generating matrix form a basis for the column space.

All bases of a finite-dimensional vector space have the same size. This is why
dimension is a property of the space, not of a chosen basis. Dimension counts
degrees of freedom: a line has dimension `1`, a plane through the origin has
dimension `2`, and `R^n` has dimension `n`.

Changing basis changes coordinates but not the vector. If `P_B` has basis
vectors as columns in standard coordinates, then `v=P_B[v]_B`. Solving this
equation converts standard coordinates into `B`-coordinates.

### Load-Bearing Concepts

- spanning
- linear independence
- basis
- dimension as basis size
- coordinates relative to a basis
- pivot tests for span and independence
- change-of-basis matrix

> [!thm] Bases And Dimension Test {#thm:linear-algebra-bases-and-dimension-test}
> A list `B=(b_1,...,b_n)` is a basis for `V` if and only if every vector in
> `V` has a unique expression as a linear combination of the vectors in `B`.
>
> [!proof]
> If `B` is a basis, spanning gives existence. If a vector had two expressions,
> subtracting them would give a nontrivial linear relation among the `b_i`,
> contradicting independence. Conversely, unique expression implies spanning
> by existence and independence because the zero vector has only the all-zero
> expression.

> [!example] Basis Test In R3 {#ex:bases-and-dimension-basis-test-r3}
> **Problem.** Decide whether `(1,0,1)`, `(0,1,1)`, and `(1,1,0)` form a basis
> of `R^3`.
>
> **Setup.** Put the vectors as columns and row-reduce.
>
> **Steps.**
>
> 1. Form `A=[1 0 1; 0 1 1; 1 1 0]`.
> 2. Compute whether every column is a pivot column.
> 3. Conclude basis or nonbasis.
>
> **Answer.** The determinant is `-2`, so the matrix has three pivots.
> Therefore the columns are independent and span `R^3`.
>
> **Check.** Three pivots in `R^3` give both independence and spanning.

> [!example] Coordinates In A Nonstandard Basis {#ex:bases-and-dimension-coordinates}
> **Problem.** Let `B=((1,1),(1,-1))`. Find `[ (5,1) ]_B`.
>
> **Setup.** Solve `c_1(1,1)+c_2(1,-1)=(5,1)`.
>
> **Steps.**
>
> 1. Write equations `c_1+c_2=5` and `c_1-c_2=1`.
> 2. Solve for `c_1,c_2`.
> 3. Report the coordinate vector.
>
> **Answer.** Adding equations gives `2c_1=6`, so `c_1=3`; then `c_2=2`.
> Thus `[ (5,1) ]_B=(3,2)`.
>
> **Check.** `3(1,1)+2(1,-1)=(5,1)`.

## Working Method

1. To test a candidate basis, put vectors as columns.
2. Use pivots to test independence and spanning.
3. To find coordinates, solve the basis-vector equation.
4. To find a basis for a span, keep pivot columns from the original list.
5. Interpret dimension as the number of independent parameters.

## Common Failure Mode

The common mistake is confusing a vector with its coordinate vector. The same
geometric vector can have many coordinate descriptions, one for each basis.
The repair is to write the basis in the subscript, such as `[v]_B`.

## Practice Directions

Practice should include basis tests, extracting a basis from a dependent list,
coordinate conversion, dimension of solution spaces, and a change-of-basis
warning.

## Replies

To the first objection: spanning alone permits redundancy. To the second:
independence is what makes coordinates unique. To the third: dimension counts
degrees of freedom in the space, not the formatting of one representation.

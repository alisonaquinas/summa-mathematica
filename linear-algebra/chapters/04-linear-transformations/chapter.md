---
title: Linear Transformations
status: tested
sources:
  - linear-algebra-repo-derived §4
kg_deps:
  def:linear-algebra-linear-transformations: []
  def:linear-algebra-basis-dependent-matrix:
    - def:linear-algebra-linear-transformations
  thm:linear-algebra-linear-transformations-test:
    - def:linear-algebra-linear-transformations
exports:
  - def:linear-algebra-linear-transformations
  - def:linear-algebra-basis-dependent-matrix
  - thm:linear-algebra-linear-transformations-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

What makes a function between vector spaces linear?

## Objections

One objection says that a linear transformation is just a matrix. Another says
that checking a few sample vectors is enough. A third says that kernel and
image are bookkeeping rather than core information.

## On The Contrary

A linear map is determined by what it does to a basis, and its kernel and image
measure exactly what information is lost and what outputs are reachable.

## Main Answer

> [!def] Linear Transformations {#def:linear-algebra-linear-transformations}
> A function `T:V -> W` is linear when
> `T(u+v)=T(u)+T(v)` and `T(cv)=cT(v)` for all vectors `u,v` in `V` and all
> scalars `c`.

> [!def] Basis-dependent matrix {#def:linear-algebra-basis-dependent-matrix}
> The matrix of a linear map relative to chosen domain and codomain bases has
> as its columns the output vectors written in the codomain basis.

Linearity means that `T` preserves linear combinations:
`T(c_1 v_1 + ... + c_k v_k)=c_1T(v_1)+...+c_kT(v_k)`. This is the reason a
linear map is determined by basis vectors. Once `T(e_1),...,T(e_n)` are known
in standard coordinates, the standard matrix of `T:R^n -> R^m` has those
images as columns.

The kernel is `ker(T)={v:T(v)=0}`. It records inputs lost by the map. The
image or range is `im(T)={T(v):v in V}`. It records reachable outputs. A map is
injective exactly when its kernel is only `{0}`. For finite-dimensional maps,
surjectivity means the image has the whole codomain dimension.

Matrices represent maps only after bases are chosen. The same abstract map can
have different coordinate matrices in different bases. Composition of maps
corresponds to multiplication of their matrices in the same order as
application: if `S` follows `T`, then the matrix is `[S][T]`.

For a nonstandard basis, do not insert the standard-coordinate outputs as
columns. First apply the map to each domain-basis vector, then rewrite each
output in the chosen codomain basis. Those coordinate columns are the matrix
seen by that pair of coordinate systems.

### Load-Bearing Concepts

- additivity and homogeneity
- preservation of all linear combinations
- standard matrix from images of basis vectors
- kernel, image, injectivity, and surjectivity
- composition and basis dependence

> [!thm] Linear Transformations Test {#thm:linear-algebra-linear-transformations-test}
> A linear map `T:R^n -> R^m` has standard matrix
> `A=[T(e_1) ... T(e_n)]`, and `T(x)=Ax` for every `x`.
>
> [!proof]
> Every `x=(x_1,...,x_n)` equals `x_1e_1+...+x_ne_n`. By linearity,
> `T(x)=x_1T(e_1)+...+x_nT(e_n)`. Matrix multiplication by the matrix whose
> columns are `T(e_i)` produces exactly that column combination.

> [!example] Standard Matrix {#ex:linear-transformations-standard-matrix}
> **Problem.** A map `T:R^2 -> R^3` satisfies
> `T(e_1)=(1,0,2)` and `T(e_2)=(-1,3,4)`. Find `T(5,-2)`.
>
> **Setup.** Put the images of basis vectors in the columns of the matrix.
>
> **Steps.**
>
> 1. Form `A=[1 -1; 0 3; 2 4]`.
> 2. Compute `A(5,-2)`.
> 3. Interpret the result as the output vector.
>
> **Answer.** `T(5,-2)=5T(e_1)-2T(e_2)=(7,-6,2)`.
>
> **Check.** Direct column multiplication gives the same vector.

> [!example] Kernel And Image {#ex:linear-transformations-kernel-image}
> **Problem.** For `A=[1 2 0; 0 1 3]`, describe the kernel and image of
> `T(x)=Ax`.
>
> **Setup.** Solve `Ax=0` and read pivot columns.
>
> **Steps.**
>
> 1. Use equations `x+2y=0` and `y+3z=0`.
> 2. Let `z=t` and solve for `x,y`.
> 3. Use pivot columns of `A` for the image.
>
> **Answer.** `y=-3t` and `x=6t`, so
> `ker(T)=span((6,-3,1))`. The pivot columns are `(1,0)` and `(2,1)`, so
> `im(T)=R^2`.
>
> **Check.** The kernel vector maps to zero, and the two pivot columns are not
> parallel in `R^2`.

> [!example] Nonstandard Basis Matrix {#ex:linear-transformations-nonstandard-basis}
> **Problem.** Let `T:R^2 -> R^2` be `T(x,y)=(x+y,y)`. Use the domain and
> codomain basis `B=((1,0),(1,1))`. Find `[T]_B`.
>
> **Setup.** Compute `T` on each vector of `B`, then express the results in
> `B`-coordinates.
>
> **Steps.**
>
> 1. `T(1,0)=(1,0)`, which has `B`-coordinates `(1,0)`.
> 2. `T(1,1)=(2,1)`.
> 3. Solve `a(1,0)+b(1,1)=(2,1)`, giving `b=1` and `a=1`.
> 4. Put the two coordinate columns into the matrix.
>
> **Answer.** `[T]_B=[1 1; 0 1]`.
>
> **Check.** The standard matrix is `[1 1; 0 1]` in this special case too, but
> the reason is the coordinate computation, not permission to ignore bases.

## Working Method

1. Test linearity using both addition and scalar multiplication, or use known
   linear constructions.
2. Build a matrix from basis-vector images when bases are fixed.
3. Compute the kernel by solving `Ax=0`.
4. Compute the image from the span of columns, preferably pivot columns.
5. Test injectivity by kernel and surjectivity by image dimension.

## Common Failure Mode

The common mistake is calling a formula linear because it contains variables
to the first power. A function such as `T(x,y)=(x+1,y)` is not linear because
`T(0,0)` is not zero. The repair is to test the defining identities.

## Practice Directions

Include formula tests, standard-matrix construction, kernel/image computation,
composition, and one nonstandard-basis coordinate matrix computation.

## Replies

To the first objection: matrices are coordinate representations of maps, not
the maps themselves. To the second: sample vectors cannot prove a universal
identity unless they form a basis and linearity is already known. To the third:
kernel and image are the main structural summary of a linear map.

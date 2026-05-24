---
title: Subspaces
status: tested
sources:
  - linear-algebra-repo-derived §5
kg_deps:
  def:linear-algebra-subspaces: []
  thm:linear-algebra-subspaces-test:
    - def:linear-algebra-subspaces
exports:
  - def:linear-algebra-subspaces
  - thm:linear-algebra-subspaces-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

Which subsets of a vector space are themselves vector spaces?

## Objections

One objection says that every plane or line should count as a subspace.
Another says that closure checks are formalism. A third says that column,
null, and row spaces are too many names for the same idea.

## On The Contrary

Subspaces are exactly the subsets that contain zero and are closed under the
linear combinations needed by the rest of the subject.

## Main Answer

> [!def] Subspaces {#def:linear-algebra-subspaces}
> A nonempty subset `W` of a vector space `V` is a subspace when every linear
> combination of vectors in `W` remains in `W`. Equivalently, `0` is in `W`,
> `u+v` is in `W` whenever `u,v` are in `W`, and `cu` is in `W` whenever
> `u` is in `W`.

Every span is a subspace. If `W=span(v_1,...,v_k)`, then adding two
combinations of the `v_i` or scaling one combination only changes the
coefficients. This makes span the standard way to build subspaces.

For a matrix `A`, the column space is the span of the columns of `A`; it is the
image of the map `x |-> Ax`. The null space is the solution set of `Ax=0`; it
is the kernel. The row space is the span of the rows. Row operations preserve
the row space up to span and reveal a basis for it, while pivot columns of the
original matrix reveal a basis for the column space.

Not every familiar set is a subspace. A line in `R^2` through the origin is a
subspace; a parallel line such as `y=2x+1` is not, because it does not contain
zero and is not closed under scaling. A plane in `R^3` through the origin may
be a subspace; an affine plane shifted away from the origin is not.

Intersections of subspaces are subspaces because a vector in the intersection
obeys the closure rules in both spaces. Sums of subspaces,
`U+W={u+w:u in U, w in W}`, are also subspaces.

### Load-Bearing Concepts

- zero vector condition
- closure under addition and scalar multiplication
- spans as generated subspaces
- column space, null space, and row space
- intersections and sums
- affine sets versus subspaces

> [!thm] Subspaces Test {#thm:linear-algebra-subspaces-test}
> A nonempty subset `W` is a subspace if and only if `au+bv` is in `W` for
> every `u,v` in `W` and all scalars `a,b`.
>
> [!proof]
> If `W` is a subspace, then `au` and `bv` are in `W` by scalar closure, and
> their sum is in `W`. Conversely, taking `a=b=1` gives closure under addition,
> and taking `b=0` gives closure under scalar multiplication. Since `W` is
> nonempty, choosing `a=0` gives the zero vector in `W`.

> [!example] Homogeneous Plane {#ex:subspaces-homogeneous-plane}
> **Problem.** Show that `W={(x,y,z):x-2y+z=0}` is a subspace of `R^3`.
>
> **Setup.** Use the linear-combination test.
>
> **Steps.**
>
> 1. Take two vectors `u,v` in `W`.
> 2. Compute the defining expression on `au+bv`.
> 3. Conclude closure.
>
> **Answer.** If `u=(x_1,y_1,z_1)` and `v=(x_2,y_2,z_2)` are in `W`, then
> `x_1-2y_1+z_1=0` and `x_2-2y_2+z_2=0`. For `au+bv`, the expression equals
> `a(x_1-2y_1+z_1)+b(x_2-2y_2+z_2)=0`.
>
> **Check.** The set is the null space of the matrix `[1 -2 1]`.

> [!example] Shifted Line Failure {#ex:subspaces-shifted-line-failure}
> **Problem.** Decide whether `L={(x,y):y=2x+1}` is a subspace of `R^2`.
>
> **Setup.** Test zero or closure under scaling.
>
> **Steps.**
>
> 1. Check whether `(0,0)` is in `L`.
> 2. If not, stop.
> 3. Explain the geometry.
>
> **Answer.** At `x=0`, the line requires `y=1`, so `(0,0)` is not in `L`.
>
> **Check.** Since every subspace contains zero, `L` is not a subspace.

## Working Method

1. Check whether zero is present.
2. Use the one-step linear-combination test for closure.
3. Recognize spans, kernels, images, row spaces, and column spaces as standard
   subspaces.
4. Distinguish subspaces from shifted affine solution sets.
5. For matrix-defined subspaces, row-reduce to find spanning sets and bases.

## Common Failure Mode

The common mistake is proving closure for one example vector instead of
arbitrary vectors. The repair is to name arbitrary elements of the set and
carry the defining condition through `au+bv`.

## Practice Directions

Practice should include a span, a null space, a column space, an intersection,
a sum, and a shifted nonexample.

## Replies

To the first objection: only lines and planes through the origin can be
subspaces of coordinate space. To the second: closure checks are what allow all
linear-combination methods to stay inside the set. To the third: the named
spaces answer different questions about the same matrix.

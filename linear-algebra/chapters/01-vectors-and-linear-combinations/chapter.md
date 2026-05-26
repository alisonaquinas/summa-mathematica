---
title: Vectors And Linear Combinations
status: tested
sources:
  - linear-algebra-repo-derived §1
kg_deps:
  def:linear-algebra-vectors-and-linear-combinations: []
  thm:linear-algebra-vectors-and-linear-combinations-test:
    - def:linear-algebra-vectors-and-linear-combinations
exports:
  - def:linear-algebra-vectors-and-linear-combinations
  - thm:linear-algebra-vectors-and-linear-combinations-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

What does it mean to build one vector from other vectors?

## Objections

One objection says that vectors are only arrows, so linear combinations are
only geometric drawings. Another says that vectors are only coordinate lists,
so the geometry is decoration. A third says that span can be learned later,
after systems are already mastered.

## On The Contrary

The same expression `c_1 v_1 + ... + c_k v_k` is a geometric recipe, a
coordinate calculation, and the column form of a linear system.

## Main Answer

> [!def] Vectors And Linear Combinations {#def:linear-algebra-vectors-and-linear-combinations}
> A vector is an object that can be added to other vectors of the same kind and
> scaled by numbers. A linear combination of `v_1,...,v_k` is a vector of the
> form `c_1 v_1 + ... + c_k v_k`.

> [!def] Span Membership {#def:vectors-and-linear-combinations-span-membership}
> A vector `b` is in the span of `v_1,...,v_k` exactly when some choice of
> coefficients builds it: `b=c_1v_1+...+c_kv_k`.

A vector in this chapter can be pictured as a displacement arrow, stored as a
column such as `(3,-1,4)`, or treated abstractly as an element of a vector
space. The representation changes, but the two operations do not: vectors add
component by component, and scalar multiplication stretches, shrinks, or
reverses direction.

The span of `v_1,...,v_k` is the set of every vector that can be built from
them by a linear combination. Span is the first place where geometry and
systems meet. If `v_1,...,v_k` are columns of a matrix `A`, then asking whether
`b` is in their span is exactly asking whether `Ax=b` is consistent. The
coefficients in the linear combination are the entries of `x`.

Geometry gives quick intuition. A nonzero vector in `R^2` spans a line through
the origin. Two nonparallel vectors in `R^2` span the whole plane. In `R^3`,
two nonparallel vectors span a plane through the origin, not all of space. A
third vector expands the span only if it has a direction not already available
from the first two.

Redundancy is already visible here. If `v_3 = 2v_1 - v_2`, then adding `v_3`
to the list does not enlarge the span. Later, linear independence formalizes
this idea: a list is independent when no vector in the list is redundant.

### Load-Bearing Concepts

- vector addition and scalar multiplication
- linear combination
- span as all possible outputs of a coefficient recipe
- column viewpoint for `Ax=b`
- geometric reading of line, plane, and whole-space spans
- redundancy as the bridge to independence

> [!thm] Vectors And Linear Combinations Test {#thm:linear-algebra-vectors-and-linear-combinations-test}
> A vector `b` is in `span(v_1,...,v_k)` if and only if the linear system
> `[v_1 ... v_k]x=b` is consistent.
>
> [!proof]
> Multiplying `[v_1 ... v_k]` by `x=(x_1,...,x_k)` produces
> `x_1 v_1 + ... + x_k v_k`. Thus a solution of `[v_1 ... v_k]x=b` supplies
> coefficients that build `b`. Conversely, any coefficients that build `b`
> form a solution vector for the system.

> [!example] Span Membership {#ex:vectors-and-linear-combinations-span-membership}
> **Problem.** Decide whether `(5,7)` lies in the span of `(1,1)` and `(2,3)`.
>
> **Setup.** Solve `a(1,1)+b(2,3)=(5,7)`.
>
> **Steps.**
>
> 1. Convert the vector equation to scalar equations.
> 2. Solve for the coefficients.
> 3. Substitute the coefficients back into the combination.
>
> **Answer.** The equations are `a+2b=5` and `a+3b=7`. Subtracting gives
> `b=2`, and then `a=1`. So `(5,7)=1(1,1)+2(2,3)`.
>
> **Check.** `(1,1)+2(2,3)=(5,7)`, so the vector is in the span.

> [!example] Redundant Generator {#ex:vectors-and-linear-combinations-redundant-generator}
> **Problem.** Does `(3,5)` add a new direction to the span of `(1,2)` and
> `(2,3)`?
>
> **Setup.** Test whether `(3,5)` is already a combination of the first two
> vectors.
>
> **Steps.**
>
> 1. Solve `a(1,2)+b(2,3)=(3,5)`.
> 2. Interpret a solution as redundancy.
> 3. Interpret inconsistency as a new direction.
>
> **Answer.** The equations are `a+2b=3` and `2a+3b=5`. From the first,
> `a=3-2b`; substituting gives `6-4b+3b=5`, so `b=1` and `a=1`.
>
> **Check.** `(3,5)=(1,2)+(2,3)`, so it adds no new span.

## Working Method

1. Put the vectors you are allowed to use as columns of a matrix.
2. Put the target vector on the right side.
3. Solve the resulting system for the unknown coefficients.
4. Translate the result back: a solution gives membership in the span; no
   solution means the target is outside the span.
5. Check by substituting the coefficients into the original vector equation.

## Common Failure Mode

The common mistake is to confuse a picture with a proof. A sketch may suggest
that two vectors span a plane or that a vector is outside a line, but the
coordinate test is the equation `[v_1 ... v_k]x=b`. The repair is to compute
the coefficients and then read the geometry from the result.

## Practice Directions

Use both representations. For each problem, write the vector equation, solve
the coefficient system, and describe the line, plane, or whole-space geometry.
Then identify whether any listed vector is redundant.

## Replies

To the first objection: arrows are useful because they show direction, but the
coefficient equation is the reliable test. To the second: coordinates are not
just bookkeeping; they record the same additions and scalings seen in the
picture. To the third: span is not later material; it is the column-language
version of solving systems.

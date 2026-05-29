---
title: Matrix Lie Groups
status: drafted
sources:
  - lie-theory-source-notes section-matrix-lie-groups
kg_deps: []
exports:
  - def:lie-theory-matrix-lie-groups
  - thm:lie-theory-matrix-lie-groups
---

<!-- markdownlint-disable MD028 -->

## Question

How do matrix equations become smooth groups, and when can their tangent
equations be trusted as the infinitesimal model?

## Learning Targets

- Recognize standard matrix Lie groups from equations such as `A^T A = I`,
  `det A = 1`, and `A^* A = I`.
- Compute tangent spaces by differentiating the defining equations.
- Use closed subgroup reasoning without confusing it with a parametrization.
- Separate global group questions from local Lie algebra calculations.
- Route a problem to the exponential, representation, or classification
  chapters when the matrix group has already been identified.

## Prerequisites

Use matrix multiplication, determinants, transpose, conjugate transpose, rank,
basic topology of `M_n(F)`, and tangent vectors as derivatives of curves. The
source boundary is `docs/lie-theory-source-notes.md` plus `sources/lie-theory/`;
this chapter is clean-room exposition and does not copy restricted prose.

## Motivation

A matrix Lie group is not just a named family of matrices. It is a group whose
elements move continuously and whose first-order motion is visible in ordinary
matrix algebra. The practical gain is large: instead of studying every nearby
matrix in the group, we study tangent matrices at the identity and then recover
local motion by exponentiating.

The first route choice is this: if the problem asks which matrices form the
group, stay global. If it asks for allowed infinitesimal motions, differentiate
at the identity. If it asks how an infinitesimal motion returns to the group,
move to the exponential chapter.

## Core Definitions

> [!def] Matrix Lie Groups Core Object {#def:lie-theory-matrix-lie-groups}
> A matrix Lie group is a subgroup `G` of `GL_n(F)` that is also a smooth
> submanifold of the ambient matrix space, with multiplication and inversion
> smooth. In this book the main examples are closed subgroups cut out by
> polynomial, real-analytic, or conjugate-transpose equations.

> [!thm] Matrix Lie Groups Working Test {#thm:lie-theory-matrix-lie-groups}
> For a closed subgroup `G <= GL_n(F)`, the tangent space at the identity,
> `g = T_I G`, is the Lie algebra of infinitesimal group motions. It is found
> by differentiating the defining equations along curves `A(t)` in `G` with
> `A(0) = I`.

## Standard Models

`GL_n(F)` is open in `M_n(F)`, so its tangent space at each point is all
matrices. `SL_n(F)` is defined by `det A = 1`; differentiating
`det(I + tX) = 1 + t tr X + O(t^2)` gives `tr X = 0`.

For the orthogonal group `O(n)`, the equation is `A^T A = I`. Set
`A(t) = I + tX + O(t^2)`. Then

```text
(I + tX^T)(I + tX) = I + t(X^T + X) + O(t^2).
```

The tangent condition is `X^T + X = 0`. Thus the infinitesimal rotations are
skew-symmetric matrices. The special orthogonal group `SO(n)` has the same Lie
algebra, because `det A = 1` adds no new first-order condition once
`X^T + X = 0` implies `tr X = 0`.

For `U(n)`, replace transpose by conjugate transpose. The tangent condition is
`X^* + X = 0`, so the Lie algebra consists of skew-Hermitian matrices.

## Worked Example: `SO(2)`

Every element of `SO(2)` has the form

```text
R(theta) = [ cos theta  -sin theta ]
           [ sin theta   cos theta ].
```

Differentiate at `theta = 0`:

```text
R'(0) = [ 0  -1 ]
        [ 1   0 ] = J.
```

The tangent space is the line `{aJ : a in R}`. Since `J^2 = -I`,

```text
exp(tJ) = I cos t + J sin t = R(t).
```

Here the global group, tangent space, and exponential all line up perfectly.
This is a model example, not the general rule: other matrix groups may have
exponential maps that miss global components or fail to be one-to-one.

## Boundary Case: Closed Versus Parametrized

A parametrized subset can look like a group locally without being a convenient
global model. Conversely, a closed subgroup may be hard to parametrize but easy
to recognize by equations. For `O(n)`, the equation `A^T A = I` gives a compact
closed subset of matrix space and automatically enforces invertibility. That is
better than trying to list all orthonormal frames by angles.

When a task says "show this is a Lie group", ask for the cleanest evidence:

1. Is it a subgroup of `GL_n(F)`?
2. Is it closed in `GL_n(F)` or cut out regularly by equations?
3. Do the equations give a tangent calculation at `I`?

## Common Failure Modes

- Treating `det A != 0` as a closed condition; it is open.
- Differentiating at a point other than the identity and calling the result the
  Lie algebra without translating back to `I`.
- Assuming a tangent calculation proves connectedness.
- Assuming all Lie group questions reduce to matrices; abstract Lie groups need
  extra structure not covered by this first chapter.

## Exercises

1. Differentiate `A^T A = I` at `I` and prove `so(n)` is the skew-symmetric
   matrices.
2. Show that `sl_n(F)` is closed under the commutator bracket.
3. Compute the Lie algebra of `Sp(2n,R)` from `A^T J A = J`.
4. Explain why `GL_n(R)` is a matrix Lie group but not closed in `M_n(R)`.
5. Decide whether a problem about roots of a semisimple Lie algebra belongs
   here or in the root-system chapter, and justify the route.

## Source Notes

- Primary index: `docs/lie-theory-source-notes.md`.
- Source cache family: `sources/lie-theory/`.
- Rights posture: clean-room synthesis from standard matrix computations.

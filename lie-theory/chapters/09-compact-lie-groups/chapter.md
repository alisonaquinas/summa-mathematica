---
title: Compact Lie Groups
status: drafted
sources:
  - lie-theory-source-notes section-compact-lie-groups
kg_deps: []
exports:
  - def:lie-theory-compact-lie-groups
  - thm:lie-theory-compact-lie-groups
---

<!-- markdownlint-disable MD028 -->

## Question

What extra structure appears when a Lie group is compact, and why do maximal
tori and averaging methods dominate the theory?

## Learning Targets

- Use Haar measure as the invariant averaging tool on compact groups.
- Recognize maximal tori in `U(n)`, `SU(n)`, and `SO(3)` examples.
- Explain why compact representations admit invariant inner products.
- State the Peter-Weyl viewpoint without replacing it by Fourier slogans.
- Route character computations to Weyl integration and character formulas.

## Prerequisites

Use compactness, continuous functions, group actions, representations, and
unitary matrices. Source use follows the indexed Lie-theory source notes.

## Motivation

Compact Lie groups are rigid because averaging works. If an object is not
invariant, average it over the group and often obtain an invariant version. This
turns representation theory into unitary linear algebra and makes maximal tori
the main coordinate systems for conjugacy.

## Core Definitions

> [!def] Compact Lie Groups Core Object {#def:lie-theory-compact-lie-groups}
> A compact Lie group is a Lie group whose underlying topological space is
> compact. It has normalized Haar measure, an invariant measure with total mass
> `1`, and its finite-dimensional representations can be made unitary by
> averaging an inner product.

> [!thm] Compact Lie Groups Working Test {#thm:lie-theory-compact-lie-groups}
> For compact connected Lie groups, maximal tori control conjugacy and
> representation data. Every element is conjugate into a maximal torus, and
> class functions can be studied through their restriction to that torus with
> Weyl-group correction.

## Haar Averaging

Let `rho:G -> GL(V)` be a finite-dimensional representation of compact `G`.
Start with any inner product `< , >_0`. Define

```text
<v,w> = integral_G <rho(g)v, rho(g)w>_0 dg.
```

Haar invariance gives

```text
<rho(h)v,rho(h)w> = <v,w>.
```

Thus every finite-dimensional compact representation can be made unitary. This
is the compact-group reason complete reducibility becomes natural.

## Worked Example: Maximal Torus In `SU(2)`

The diagonal subgroup

```text
T = { diag(z,z^(-1)) : |z|=1 }
```

is a circle inside `SU(2)`. It is abelian and cannot be enlarged to a bigger
connected abelian subgroup, so it is a maximal torus.

Writing `z = exp(i theta)`, the Lie algebra of `T` is spanned by

```text
[ i   0 ]
[ 0  -i ].
```

Conjugacy in `SU(2)` says every element is conjugate to one in this torus. The
Weyl group has order `2` and sends `z` to `z^(-1)`.

## Peter-Weyl Viewpoint

For a compact group, matrix coefficients of irreducible unitary
representations span a dense subspace of continuous functions on the group.
This generalizes Fourier series: for `S^1`, irreducibles are the characters
`z |-> z^n`; for nonabelian compact groups, irreducibles may have dimension
greater than one, so matrix coefficients replace scalar exponentials.

## Route Choices

Use Haar measure to build invariants. Use maximal tori to reduce conjugacy and
class functions. Use Peter-Weyl when functions on the group are being expanded
by representation data. Move to Chapter 10 when the Weyl denominator or
character formula becomes explicit.

## Exercises

1. Average an inner product over a finite group and compare the formula with
   Haar averaging.
2. Identify a maximal torus in `U(n)`.
3. Show that the diagonal torus in `SU(n)` has dimension `n-1`.
4. Describe the Weyl group action on the diagonal torus of `SU(3)`.
5. Explain why compactness is the hypothesis that makes averaging legitimate.

## Source Notes

- Primary index: `docs/lie-theory-source-notes.md`.
- Source cache family: `sources/lie-theory/`.
- Rights posture: clean-room compact-group synthesis.

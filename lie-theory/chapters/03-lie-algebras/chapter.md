---
title: Lie Algebras
status: drafted
sources:
  - lie-theory-source-notes section-lie-algebras
kg_deps: []
exports:
  - def:lie-theory-lie-algebras
  - thm:lie-theory-lie-algebras
---

<!-- markdownlint-disable MD028 -->

## Question

What algebraic structure remains after passing from a Lie group to its
infinitesimal motions?

## Learning Targets

- Use the commutator bracket `[X,Y]=XY-YX` in matrix examples.
- Check bilinearity, alternating behavior, and the Jacobi identity.
- Identify ideals as Lie-algebra analogues of normal subgroups.
- Test homomorphisms by bracket preservation.
- Distinguish vector subspaces, subalgebras, ideals, and quotients.

## Prerequisites

Use vector spaces, linear maps, quotient spaces, matrix multiplication, and
basic abstract algebra. Source use is bounded by `lie-theory-source-notes` and
the local source family.

## Motivation

The Lie algebra is the language in which noncommuting infinitesimal motions can
be added, bracketed, and compared. Addition describes first-order superposition.
The bracket measures the second-order difference between "move by `X`, then
`Y`" and "move by `Y`, then `X`".

For matrix groups the bracket is concrete:

```text
[X,Y] = XY - YX.
```

For abstract Lie algebras this formula becomes an axiom, but the matrix model
should remain the learner's first diagnostic.

## Core Definitions

> [!def] Lie Algebras Core Object {#def:lie-theory-lie-algebras}
> A Lie algebra over a field `F` is a vector space `g` with a bilinear bracket
> `[ , ] : g x g -> g` that is alternating and satisfies the Jacobi identity
> `[X,[Y,Z]] + [Y,[Z,X]] + [Z,[X,Y]] = 0`.

> [!thm] Lie Algebras Working Test {#thm:lie-theory-lie-algebras}
> A linear subspace of a matrix algebra is a Lie subalgebra when it is closed
> under commutators. It is an ideal when `[g,i] <= i`. Homomorphisms are exactly
> the linear maps preserving brackets.

## Worked Example: `sl_2`

Use the standard basis

```text
E = [ 0  1 ]   F = [ 0  0 ]   H = [ 1   0 ]
    [ 0  0 ],      [ 1  0 ],      [ 0  -1 ].
```

Direct multiplication gives

```text
[H,E] = 2E,     [H,F] = -2F,     [E,F] = H.
```

These three relations determine the bracket on all of `sl_2` by bilinearity.
They also show why `H` acts like a measuring operator, while `E` and `F` raise
and lower weights in representation theory.

## Ideals And Quotients

A subalgebra is closed under brackets inside itself. An ideal is stronger: it
absorbs brackets with every element of the ambient algebra. In `sl_2`, the line
`span(E)` is a subspace. It is not an ideal, because `[F,E] = -H` is not in
`span(E)`.

The quotient `g/i` is a Lie algebra only when `i` is an ideal. The bracket is
`[X+i,Y+i] = [X,Y]+i`; this is well-defined exactly because changes by elements
of `i` stay inside `i` after bracketing with `g`.

## Homomorphism Test

A linear map `phi:g -> h` is a Lie algebra homomorphism when

```text
phi([X,Y]) = [phi(X),phi(Y)].
```

The derivative of a Lie group homomorphism has this property. For matrix
conjugation, `Phi_A(X)=AXA^{-1}` satisfies

```text
[AXA^{-1}, AYA^{-1}] = A(XY-YX)A^{-1}.
```

So conjugation gives a Lie algebra automorphism.

## Route Choices

Use this chapter when the object is already infinitesimal and bracket closure is
the central issue. Use Chapter 1 when the first task is recognizing the group.
Use Chapter 2 when the task asks how infinitesimal elements flow. Use Chapters
6 through 10 when brackets are being used to organize roots, weights, or
characters.

## Exercises

1. Prove that skew-symmetric matrices are closed under commutator.
2. Show that trace-zero matrices are closed under commutator.
3. Determine whether upper triangular `2 x 2` trace-zero matrices form an ideal
   in `sl_2`.
4. Verify the Jacobi identity for `E,F,H` by using the displayed relations.
5. Give a linear map on `sl_2` that is not a Lie algebra homomorphism, and show
   exactly which bracket relation fails.

## Source Notes

- Primary index: `docs/lie-theory-source-notes.md`.
- Source cache family: `sources/lie-theory/`.
- Rights posture: clean-room matrix-bracket exposition.

---
title: Representations
status: drafted
sources:
  - lie-theory-source-notes section-representations
kg_deps: []
exports:
  - def:lie-theory-representations
  - thm:lie-theory-representations
---

<!-- markdownlint-disable MD028 -->

## Question

How does a Lie algebra act on a vector space, and when can that action be
split into irreducible pieces?

## Learning Targets

- Translate representations into modules and bracket-preserving linear maps.
- Identify subrepresentations and quotient representations.
- Apply Schur's lemma in irreducible complex examples.
- Recognize why complete reducibility needs hypotheses.
- Route weight questions to `sl_2`, roots, and character theory.

## Prerequisites

Use linear transformations, invariant subspaces, direct sums, quotients, and
Lie algebra homomorphisms. Source handling follows the indexed source notes.

## Motivation

A representation turns an abstract bracket into concrete operators. Instead of
asking only what `g` is, we ask what `g` can do to a vector space `V`. This
view is essential because roots, weights, characters, and classification all
use representations as measuring devices.

## Core Definitions

> [!def] Representations Core Object {#def:lie-theory-representations}
> A representation of a Lie algebra `g` on a vector space `V` is a Lie algebra
> homomorphism `rho:g -> gl(V)`. Equivalently, `V` is a `g`-module with action
> `X.v = rho(X)v` satisfying `[X,Y].v = X.(Y.v) - Y.(X.v)`.

> [!thm] Representations Working Test {#thm:lie-theory-representations}
> A subspace `W <= V` is a subrepresentation exactly when `rho(X)W <= W` for
> every `X in g`. Over an algebraically closed field, any endomorphism of an
> irreducible finite-dimensional module that commutes with the `g`-action is a
> scalar.

## The Module View

The adjoint representation is the first example:

```text
ad:g -> gl(g),     ad X(Y) = [X,Y].
```

The Jacobi identity is precisely the statement that `ad` preserves brackets:

```text
ad[X,Y] = [ad X, ad Y].
```

For matrix Lie algebras already sitting inside `gl_n(F)`, the inclusion is the
standard representation on `F^n`. The same algebra can have many different
representations, and they need not share the same decomposition behavior.

## Worked Example: Natural `sl_2` Module

Let `V = F^2` with basis `v_1,v_2`, and let `sl_2` act by the standard matrices:

```text
E v_1 = 0,     E v_2 = v_1,
F v_1 = v_2,   F v_2 = 0,
H v_1 = v_1,   H v_2 = -v_2.
```

No nonzero proper line is invariant under all three operators. The line
`F v_1 = span(v_2)` is moved by `E` back to `v_1`, and the line `span(v_1)` is
moved by `F` to `v_2`. Thus the standard module is irreducible.

## Schur's Lemma Route

Suppose `V` is irreducible over an algebraically closed field and
`T:V -> V` commutes with every `rho(X)`. Pick an eigenvalue `lambda` of `T`.
The eigenspace `ker(T-lambda I)` is stable under `g`, so irreducibility makes
it all of `V`. Hence `T=lambda I`.

Use Schur's lemma to control maps between irreducibles, not to prove a module
is irreducible. Irreducibility must already be known or separately checked.

## Complete Reducibility

For semisimple Lie algebras in characteristic zero, finite-dimensional modules
are completely reducible. This means every submodule has an invariant
complement, so the module is a direct sum of irreducibles. This is false for
arbitrary Lie algebras. The `2 x 2` upper triangular algebra acts on `F^2` with
the line `span(e_1)` stable, but no invariant complement in the natural
indecomposable action.

## Route Choices

Use this chapter when the task asks about invariant subspaces, module maps, or
decomposition. Move to Chapter 6 when `H`-eigenvalues and raising/lowering
operators appear. Move to Chapter 10 when the trace of representation matrices
is the main invariant.

## Exercises

1. Verify that the adjoint action is a representation.
2. Show directly that the standard `sl_2` module is irreducible.
3. Give an upper triangular action on `F^2` with a stable line and no stable
   complement.
4. Prove the Schur lemma argument stated above.
5. Decide whether a problem about a character value belongs here or in the Weyl
   formula chapter.

## Source Notes

- Primary index: `docs/lie-theory-source-notes.md`.
- Source cache family: `sources/lie-theory/`.
- Rights posture: clean-room representation calculations.

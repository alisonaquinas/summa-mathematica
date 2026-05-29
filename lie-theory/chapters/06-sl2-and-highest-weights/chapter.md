---
title: SL2 And Highest Weights
status: drafted
sources:
  - lie-theory-source-notes section-sl2-and-highest-weights
kg_deps: []
exports:
  - def:lie-theory-sl2-and-highest-weights
  - thm:lie-theory-sl2-and-highest-weights
---

<!-- markdownlint-disable MD028 -->

## Question

Why does `sl_2` control so much representation theory, and how do highest
weights turn matrices into finite lists?

## Learning Targets

- Use the relations `[H,E]=2E`, `[H,F]=-2F`, and `[E,F]=H`.
- Decompose finite-dimensional modules into `H`-weight spaces.
- Interpret `E` as a raising operator and `F` as a lowering operator.
- Construct the irreducible module with highest weight `m`.
- Recognize `sl_2` strings inside larger semisimple Lie algebras.

## Prerequisites

Use the `sl_2` basis and representation vocabulary from earlier chapters.
Source use remains bounded by the Lie-theory source notes.

## Motivation

The algebra `sl_2` is small enough for complete calculation and large enough to
display the main mechanism of semisimple representation theory. The element
`H` measures weights. The operator `E` raises weights by `2`; `F` lowers them
by `2`. Finite-dimensionality forces the raising process to stop, producing a
highest-weight vector.

## Core Definitions

> [!def] SL2 And Highest Weights Core Object {#def:lie-theory-sl2-and-highest-weights}
> For an `sl_2`-module `V`, a vector `v` has weight `lambda` when
> `H v = lambda v`. A highest-weight vector is a nonzero weight vector `v` with
> `E v = 0`. The module it generates is controlled by repeated applications of
> `F`.

> [!thm] SL2 And Highest Weights Working Test {#thm:lie-theory-sl2-and-highest-weights}
> Every finite-dimensional irreducible complex `sl_2`-module has a highest
> weight `m` in `Z_{\ge 0}`, weights `m,m-2,...,-m`, and dimension `m+1`.

## Raising And Lowering

If `H v = lambda v`, then

```text
H(Ev) = EH v + [H,E]v = (lambda + 2) Ev,
H(Fv) = FH v + [H,F]v = (lambda - 2) Fv.
```

So `E` raises the `H`-weight by `2` and `F` lowers it by `2`. If the module is
finite-dimensional, weights cannot continue upward forever. A maximal weight
exists, and its vector is killed by `E`.

## Worked Construction: Highest Weight `m`

Start with a vector `v_0` such that

```text
E v_0 = 0,     H v_0 = m v_0.
```

Define `v_k = F^k v_0`. Then `v_k` has weight `m - 2k`. The commutator
relations imply

```text
E v_k = k(m-k+1) v_(k-1).
```

For the representation to stop after `m+1` vectors, impose `v_(m+1)=0`. Then
the basis `v_0,...,v_m` gives the irreducible module of highest weight `m`.

For `m=2`, the weights are `2,0,-2`. In the basis `v_0,v_1,v_2`,

```text
H = diag(2,0,-2),
F v_0 = v_1,     F v_1 = v_2,     F v_2 = 0,
E v_0 = 0,       E v_1 = 2v_0,    E v_2 = 2v_1.
```

## Conceptual Route

The computation has a clear sequence:

1. Find eigenvectors of `H`.
2. Use `E` and `F` to move between weight spaces.
3. Find a vector killed by `E`.
4. Generate the module downward with `F`.
5. Check where the string stops.

This sequence is the prototype for root strings and highest-weight theory in
larger semisimple Lie algebras.

## Boundary Cases

Infinite-dimensional modules may have highest weights that do not force a
finite string. Nonsemisimple actions may fail to diagonalize `H`. In those
cases the clean finite-dimensional classification does not apply.

## Exercises

1. Prove the raising and lowering formulas from the commutator relations.
2. Construct the highest-weight `1` module and identify it with the standard
   two-dimensional module.
3. Write the matrices for `E,F,H` in the highest-weight `2` module.
4. Show that weights in a finite-dimensional irreducible `sl_2` module are
   symmetric around `0`.
5. Explain how an `sl_2` computation previews root strings in Chapter 7.

## Source Notes

- Primary index: `docs/lie-theory-source-notes.md`.
- Source cache family: `sources/lie-theory/`.
- Rights posture: standard `sl_2` highest-weight calculation.

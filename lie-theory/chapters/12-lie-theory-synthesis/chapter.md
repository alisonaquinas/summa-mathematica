---
title: Lie Theory Synthesis
status: drafted
sources:
  - lie-theory-source-notes section-lie-theory-synthesis
kg_deps: []
exports:
  - def:lie-theory-lie-theory-synthesis
  - thm:lie-theory-lie-theory-synthesis
---

<!-- markdownlint-disable MD028 -->

## Question

How should a student choose between group, algebra, representation, root, and
classification routes in a Lie theory problem?

## Learning Targets

- Use the group-algebra dictionary without erasing global issues.
- Pick a representation route when invariant subspaces, weights, or traces are
  central.
- Pick a structure route when solvable, nilpotent, or semisimple behavior is
  central.
- Pick a root or Dynkin route only after the semisimple hypotheses are visible.
- Recognize continuation routes into compact harmonic analysis, real forms, and
  Kac-Moody theory.

## Prerequisites

Use all earlier chapters. This synthesis is a routing and integration chapter,
not a new source of independent theorems.

## Motivation

Lie theory is powerful because one object has several faithful shadows:
matrices, tangent vectors, brackets, flows, modules, roots, diagrams, and
characters. The hard part for a learner is not memorizing the shadows. It is
choosing the right one for the question.

## Core Definitions

> [!def] Lie Theory Synthesis Core Object {#def:lie-theory-lie-theory-synthesis}
> The group-algebra dictionary sends local group motion near the identity to a
> Lie algebra with bracket, sends homomorphisms to bracket-preserving
> differentials, and sends representations to compatible linear actions.

> [!thm] Lie Theory Synthesis Working Test {#thm:lie-theory-lie-theory-synthesis}
> A Lie theory problem should be routed by its load-bearing operation: multiply
> and conjugate in the group, bracket in the algebra, exponentiate for local
> flows, decompose modules for representations, reflect roots for semisimple
> structure, and integrate characters for compact class functions.

## Route Map

Use the matrix group route when equations define the object:

```text
A^T A = I,     det A = 1,     A^* A = I.
```

Use the Lie algebra route when derivatives or brackets define the task:

```text
X^T + X = 0,     tr X = 0,     [X,Y] = XY - YX.
```

Use the exponential route when the question asks for motion:

```text
X -> exp(tX).
```

Use the representation route when the question asks how the algebra acts:

```text
rho([X,Y]) = [rho(X),rho(Y)].
```

Use the root route when the adjoint action of a Cartan subalgebra decomposes a
semisimple algebra into weight-like spaces. Use the Dynkin route when the root
system has been reduced to simple-root Cartan data.

## Worked Synthesis: `SL_2`

Start globally:

```text
SL_2(R) = {A : det A = 1}.
```

Differentiate to get

```text
sl_2(R) = {X : tr X = 0}.
```

Choose basis `E,F,H` with relations

```text
[H,E]=2E,     [H,F]=-2F,     [E,F]=H.
```

For representation theory, diagonalize `H`, use `E` and `F` as raising and
lowering operators, and obtain highest-weight strings. For complex semisimple
structure, this is root system `A_1`. For compact character theory of `SU(2)`,
the same highest weights produce the characters

```text
chi_m(theta)=sin((m+1)theta)/sin(theta).
```

One object has supplied all routes, but each route answered a different kind of
question.

## Decision Checklist

1. What is the primary operation: multiplication, bracket, action, reflection,
   or integration?
2. Is the problem local near the identity or global on the group?
3. Is compactness used, or would averaging be invalid?
4. Is semisimplicity proved, assumed, or absent?
5. Are roots being computed, classified, or used in a formula?

If an answer skips one of these checks, it may be solving a nearby problem
rather than the one asked.

## Continuation Map

After this book, natural continuations split by method:

- Differential geometry: abstract Lie groups, homogeneous spaces, connections.
- Algebra: complex semisimple Lie algebras, enveloping algebras, category `O`.
- Analysis: compact and noncompact harmonic analysis.
- Representation theory: algebraic groups, real reductive groups, automorphic
  representations.
- Generalization: Kac-Moody algebras and quantum groups.

## Exercises

1. Route five tasks: identify a matrix group, compute a tangent algebra, compute
   an exponential, decompose a module, and identify a Dynkin type.
2. Explain why `SO(3)` and `SU(2)` can have closely related Lie algebras but
   different global groups.
3. For `sl_3`, move from diagonal Cartan subalgebra to roots to the `A_2`
   diagram.
4. For `SU(2)`, connect maximal torus, Weyl group, highest weights, and
   characters in one paragraph.
5. Give a noncompact example where compact averaging would be the wrong route.

## Source Notes

- Primary index: `docs/lie-theory-source-notes.md`.
- Source cache family: `sources/lie-theory/`.
- Rights posture: clean-room synthesis of routes already developed.

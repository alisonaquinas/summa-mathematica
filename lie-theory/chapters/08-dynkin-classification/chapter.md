---
title: Dynkin Classification
status: drafted
sources:
  - lie-theory-source-notes section-dynkin-classification
kg_deps: []
exports:
  - def:lie-theory-dynkin-classification
  - thm:lie-theory-dynkin-classification
---

<!-- markdownlint-disable MD028 -->

## Question

How does the geometry of simple roots become the finite list of Dynkin
diagrams?

## Learning Targets

- Build a Cartan matrix from simple roots.
- Translate Cartan matrix entries into Dynkin diagram edges.
- Recognize the classical families `A_n`, `B_n`, `C_n`, and `D_n`.
- Understand where exceptional types enter.
- Use classification as an output of root data, not as a memorized list.

## Prerequisites

Use root systems, simple roots, coroot pairings, reflections, and finite graph
notation. Source use follows the source notes only.

## Motivation

Root systems still contain geometry. Dynkin diagrams compress that geometry
into graphs without losing the data needed to recover a complex semisimple Lie
algebra up to isomorphism. The classification theorem is powerful because it
reduces many structural questions to finite graph possibilities.

## Core Definitions

> [!def] Dynkin Classification Core Object {#def:lie-theory-dynkin-classification}
> Given simple roots `alpha_1,...,alpha_r`, the Cartan matrix is
> `a_ij = 2(alpha_i,alpha_j)/(alpha_j,alpha_j)`. Its diagonal entries are `2`;
> its off-diagonal entries are nonpositive integers encoding angles and relative
> root lengths.

> [!thm] Dynkin Classification Working Test {#thm:lie-theory-dynkin-classification}
> Connected finite Dynkin diagrams classify complex simple Lie algebras into
> the infinite families `A_n`, `B_n`, `C_n`, `D_n` and the exceptional types
> `E_6`, `E_7`, `E_8`, `F_4`, and `G_2`.

## Worked Example: `A_2`

For `sl_3`, choose simple roots

```text
alpha_1 = epsilon_1 - epsilon_2,
alpha_2 = epsilon_2 - epsilon_3.
```

They have equal length and angle `120` degrees, so

```text
a_11 = 2,     a_22 = 2,
a_12 = -1,    a_21 = -1.
```

Thus

```text
A = [  2  -1 ]
    [ -1   2 ].
```

The Dynkin diagram is two nodes joined by one edge:

```text
o---o
```

This diagram is type `A_2`, matching `sl_3`.

## Reading Edges

No edge means orthogonal simple roots. One edge means angle `120` degrees and
equal reflected interaction. Multiple edges occur when root lengths differ. The
arrow, when drawn, points toward the shorter root.

This graph language is compact but not decorative. It encodes the integers
needed to reconstruct the Chevalley-Serre presentation and the corresponding
root system.

## Classical Families

`A_n` corresponds to `sl_(n+1)`. Its diagram is a chain of `n` nodes. `B_n` and
`C_n` are chains with one double edge, distinguished by root-length direction.
`D_n` has a fork at one end. These families cover the classical matrix sources:
special linear, orthogonal, and symplectic behavior.

The exceptional diagrams are not anomalies in the proof; they are the remaining
finite possibilities allowed by the Cartan matrix restrictions.

## Route Choices

Use this chapter when the task starts from a root system and asks for type,
classification, or diagram data. Use Chapter 7 when the roots themselves still
need to be computed. Use Chapter 10 when the diagram data is being fed into a
character or dimension formula.

## Exercises

1. Compute the Cartan matrix of `A_1 x A_1`.
2. Derive the `A_2` Cartan matrix from the six roots of `sl_3`.
3. Explain why a disconnected Dynkin diagram corresponds to a direct sum, not a
   simple Lie algebra.
4. Identify the diagram type of a chain of three simply-laced nodes.
5. State what extra information an arrow conveys on a multiple edge.

## Source Notes

- Primary index: `docs/lie-theory-source-notes.md`.
- Source cache family: `sources/lie-theory/`.
- Rights posture: clean-room classification summary using standard notation.

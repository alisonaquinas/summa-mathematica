---
title: Solvable Nilpotent Semisimple
status: drafted
sources:
  - lie-theory-source-notes section-solvable-nilpotent-semisimple
kg_deps: []
exports:
  - def:lie-theory-solvable-nilpotent-semisimple
  - thm:lie-theory-solvable-nilpotent-semisimple
---

<!-- markdownlint-disable MD028 -->

## Question

How do derived series, lower central series, and Killing-form tests separate
triangular behavior from semisimple behavior?

## Learning Targets

- Compute derived and lower central series in small matrix Lie algebras.
- Distinguish solvable from nilpotent.
- Use Engel-style reasoning for nilpotent adjoint actions.
- Use the Killing form as a semisimplicity diagnostic in finite dimension.
- Know when structure theory, rather than direct matrix calculation, is needed.

## Prerequisites

Use ideals, quotients, adjoint maps `ad X(Y)=[X,Y]`, trace of linear operators,
and the `sl_2` relations. Source use follows the indexed source notes only.

## Motivation

Some Lie algebras behave like upper triangular matrices: repeated commutators
eventually lose information. Others, such as `sl_2`, keep regenerating
themselves under brackets. The solvable, nilpotent, and semisimple labels are
not adjectives; they are tests for which proof tools are available.

## Core Definitions

> [!def] Solvable Nilpotent Semisimple Core Object {#def:lie-theory-solvable-nilpotent-semisimple}
> The derived series is `g^(0)=g`, `g^(k+1)=[g^(k),g^(k)]`. The lower central
> series is `g_1=g`, `g_(k+1)=[g,g_k]`. A Lie algebra is solvable if its derived
> series reaches `0`, nilpotent if its lower central series reaches `0`, and
> semisimple if it has no nonzero solvable ideals.

> [!thm] Solvable Nilpotent Semisimple Working Test {#thm:lie-theory-solvable-nilpotent-semisimple}
> In characteristic zero, finite-dimensional semisimplicity is detected by
> nondegeneracy of the Killing form `B(X,Y)=tr(ad X ad Y)`. Nilpotent and
> solvable behavior is detected by collapse of commutator series.

## Worked Example: Upper Triangular `2 x 2`

Let `b` be the trace-zero upper triangular algebra with basis

```text
H = [ 1   0 ]   E = [ 0  1 ]
    [ 0  -1 ],      [ 0  0 ].
```

The bracket is `[H,E]=2E`. Therefore

```text
b^(1) = [b,b] = span(E),
b^(2) = [span(E),span(E)] = 0.
```

So `b` is solvable. But its lower central series is

```text
b_2 = [b,b] = span(E),
b_3 = [b,span(E)] = span(E),
```

and it never reaches `0`. Thus `b` is solvable but not nilpotent.

## Worked Example: Strictly Upper Triangular `3 x 3`

Let `n` be spanned by `E_12`, `E_23`, and `E_13`. The only new bracket is
`[E_12,E_23]=E_13`; brackets with `E_13` vanish. Hence

```text
n_2 = span(E_13),     n_3 = 0.
```

So `n` is nilpotent. Nilpotent implies solvable, but the previous example shows
the converse fails.

## Semisimple Diagnostic: `sl_2`

For `sl_2`, the adjoint action of the basis `E,F,H` does not collapse into a
nonzero solvable ideal. The Killing form is nondegenerate; one normalization
gives

```text
B(H,H)=8,     B(E,F)=4,     B(E,E)=B(F,F)=0.
```

The matrix of `B` in the basis `E,F,H` is invertible. This is the first
computational sign that `sl_2` belongs to semisimple structure theory rather
than triangular theory.

## Route Choices

Compute series first when the algebra is small or triangular. Use the Killing
form when a finite-dimensional characteristic-zero algebra might be semisimple.
Move to roots and Dynkin diagrams only after a Cartan subalgebra and
semisimple hypothesis are in place.

## Exercises

1. Compute the derived series of all upper triangular `3 x 3` matrices.
2. Compute the lower central series of strictly upper triangular `4 x 4`
   matrices.
3. Show that a one-dimensional Lie algebra is both nilpotent and solvable.
4. Verify that `span(E)` is not an ideal of `sl_2`.
5. Explain why nondegenerate Killing form is a structural test, not merely a
   convenient inner product.

## Source Notes

- Primary index: `docs/lie-theory-source-notes.md`.
- Source cache family: `sources/lie-theory/`.
- Rights posture: standard finite-dimensional structure diagnostics.

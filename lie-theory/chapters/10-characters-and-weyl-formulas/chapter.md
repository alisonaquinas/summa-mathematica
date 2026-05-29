---
title: Characters And Weyl Formulas
status: drafted
sources:
  - lie-theory-source-notes section-characters-and-weyl-formulas
kg_deps: []
exports:
  - def:lie-theory-characters-and-weyl-formulas
  - thm:lie-theory-characters-and-weyl-formulas
---

<!-- markdownlint-disable MD028 -->

## Question

How do traces of representations become computable formulas on a maximal torus?

## Learning Targets

- Treat characters as class functions, not just traces.
- Use Weyl integration as a torus reduction with a denominator correction.
- Compute `SU(2)` characters from highest weights.
- Interpret the Weyl denominator as an alternating root product.
- Route dimension and multiplicity questions through weight data.

## Prerequisites

Use compact groups, maximal tori, Weyl groups, roots, weights, and traces of
linear maps. Source posture follows the book source notes.

## Motivation

A representation `rho` gives a function

```text
chi(g) = tr(rho(g)).
```

Since trace is invariant under conjugation, `chi` is a class function. For a
compact connected Lie group, class functions are controlled by their restriction
to a maximal torus. Weyl formulas say exactly how the root system corrects this
restriction.

## Core Definitions

> [!def] Characters And Weyl Formulas Core Object {#def:lie-theory-characters-and-weyl-formulas}
> The character of a finite-dimensional representation is the trace function
> `chi_V(g)=tr(rho_V(g))`. On compact connected groups, irreducible characters
> are organized by dominant highest weights.

> [!thm] Characters And Weyl Formulas Working Test {#thm:lie-theory-characters-and-weyl-formulas}
> Weyl character theory computes irreducible characters by an alternating Weyl
> group numerator divided by the Weyl denominator. Weyl integration computes
> integrals of class functions by integrating over a maximal torus with the
> squared denominator factor.

## Worked Example: `SU(2)` Characters

Let the maximal torus be

```text
t(theta) = diag(exp(i theta), exp(-i theta)).
```

The irreducible representation of highest weight `m` has weights
`m,m-2,...,-m`. Therefore its character on the torus is

```text
chi_m(theta) =
  exp(im theta) + exp(i(m-2)theta) + ... + exp(-im theta).
```

Equivalently,

```text
chi_m(theta) = sin((m+1)theta) / sin(theta)
```

where the quotient is interpreted by continuity at the zeros of `sin(theta)`.
This formula already displays the denominator phenomenon.

## Weyl Denominator

For positive roots `R^+`, the denominator is the alternating product

```text
Delta = product_(alpha in R^+) (e^(alpha/2) - e^(-alpha/2)).
```

In rank one, this is `e^(i theta) - e^(-i theta) = 2i sin(theta)`. The numerator
for highest weight `m` shifts by the Weyl vector and alternates under the Weyl
group. The quotient is symmetric, hence a class function.

## Weyl Integration Route

For a compact connected group `G` with maximal torus `T` and Weyl group `W`,
the integral of a class function reduces to an integral over `T`, corrected by
`|Delta(t)|^2` and divided by `|W|` after normalization choices. The exact
normalization depends on the Haar measure convention, but the route is stable:
group integral, restrict to torus, multiply by Weyl correction, divide by Weyl
symmetry.

## Common Failure Modes

- Treating a character as an arbitrary trace without checking conjugacy
  invariance.
- Forgetting the denominator zeros are removable in the final character.
- Applying compact character orthogonality to noncompact groups without a new
  analytic framework.
- Using a highest weight that is not dominant integral.

## Exercises

1. Compute `chi_0`, `chi_1`, and `chi_2` for `SU(2)`.
2. Show that `chi_1(theta)^2 = chi_2(theta) + chi_0(theta)`.
3. Identify the Weyl group action in the `SU(2)` character formula.
4. State which part of Weyl integration corrects for conjugacy redundancy.
5. Explain why character formulas belong after roots and compact tori.

## Source Notes

- Primary index: `docs/lie-theory-source-notes.md`.
- Source cache family: `sources/lie-theory/`.
- Rights posture: standard compact character calculations.

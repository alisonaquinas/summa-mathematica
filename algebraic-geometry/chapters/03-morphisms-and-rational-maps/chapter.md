---
title: Morphisms And Rational Maps
status: drafted
sources:
  - algebraic-geometry-source-notes section-morphisms-and-rational-maps
kg_deps: []
exports:
  - def:algebraic-geometry-morphisms-and-rational-maps
  - thm:algebraic-geometry-morphisms-and-rational-maps
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

When is a formula between varieties an everywhere-defined morphism, and when is it only a rational map?

## Objections

One objection says any tuple of formulas should define a map.

Another objection says ignoring a lower-dimensional bad set should not change geometry.

## On The Contrary

Regularity is local and denominator-sensitive. Rational maps are useful exactly because they remember where formulas are allowed to fail.

## Main Answer

> [!def] Morphisms And Rational Maps Core Object {#def:algebraic-geometry-morphisms-and-rational-maps}
> This chapter studies regular maps, rational maps, birational equivalence. The objects are chosen so equations, functions, local data, and route choices remain visible in the same proof.
> Regular maps are everywhere-defined morphisms compatible with regular functions.
> Rational maps are dense-open equivalence classes of regular maps.
> The domain of definition is part of the data to check, even when notation suppresses it.
> Birational varieties have isomorphic function fields under mild irreducibility hypotheses.

> [!thm] Morphisms And Rational Maps Working Test {#thm:algebraic-geometry-morphisms-and-rational-maps}
> A formula defines a morphism only after denominators are invertible on the whole source and target equations are satisfied. If this holds only on a dense open set, the formula defines a rational map.
> [!proof]
> The listed hypotheses are exactly the data used by the chapter methods. If one is missing, the conclusion either weakens or routes to another chapter.

### Core Route

A regular map between affine varieties `f:X -> Y` is a map whose coordinate functions are regular functions on `X` and whose values satisfy the equations of `Y`. Algebraically, it corresponds contravariantly to a `k`-algebra homomorphism `k[Y] -> k[X]`.
A rational map `X dashrightarrow Y` is represented by regular data on some nonempty open subset of `X`, with two representatives equivalent when they agree on a smaller nonempty open subset. It is not automatically defined at every point.
The indeterminacy locus is the place where every chosen formula fails or choices disagree. For projective formulas, all homogeneous coordinate functions vanishing at once is a common source of indeterminacy.
Birational equivalence means there are rational maps in both directions whose composites are the identity on dense open subsets. It compares function fields, not point sets point-by-point.

### Proof And Computation Pattern

1. For affine morphisms, pull back coordinate functions and verify target relations.
2. For rational maps, write the open set where denominators do not vanish.
3. For projective formulas, require homogeneous components of the same degree and not all zero at any source point in the claimed domain.
4. For birationality, build inverse rational formulas and check composites on dense opens.

### Worked Examples

> [!example] Show `A^1 -> V(y-x^2)` by `t -> (t,t^2)` is a morphism. {#ex:ag-morphism-parabola-param}
> **Problem.** Show `A^1 -> V(y-x^2)` by `t -> (t,t^2)` is a morphism.
> **Setup.** Target is the affine parabola.
> **Steps.**
> 1. Coordinate functions `t` and `t^2` are regular on `A^1`.
> 2. They satisfy `y-x^2=t^2-t^2=0`.
> 3. The pullback sends `x -> t`, `y -> t^2`.
> **Answer.** The formula is a regular morphism.
> **Check.** The inverse projection to `x` is also regular.

> [!example] Classify `A^1 dashrightarrow A^1` given by `t -> 1/t`. {#ex:ag-rational-inverse-line}
> **Problem.** Classify `A^1 dashrightarrow A^1` given by `t -> 1/t`.
> **Setup.** The expression has denominator `t`.
> **Steps.**
> 1. It is defined on `D(t)=A^1-{0}`.
> 2. It is regular on that open subset.
> 3. It has no value at `0` inside affine line.
> **Answer.** It is a rational map, not a morphism `A^1 -> A^1`.
> **Check.** Restricting the source to `G_m` makes it a morphism.

> [!example] Parametrize the conic `X: y=x^2` birationally. {#ex:ag-birational-line-conic}
> **Problem.** Parametrize the conic `X: y=x^2` birationally.
> **Setup.** Use projection to the `x`-coordinate.
> **Steps.**
> 1. Map `A^1 -> X` by `t -> (t,t^2)`.
> 2. Map `X -> A^1` by `(x,y) -> x`.
> 3. The composites are identities everywhere.
> **Answer.** This conic is isomorphic to `A^1`, hence birational to `A^1`.
> **Check.** Not every birational equivalence is everywhere an isomorphism.

## Common Failure Modes

- Forgetting to state where denominators vanish.
- Calling a rational map a morphism because it works generically.
- Ignoring target equations.
- Checking inverse formulas only symbolically, without naming dense open domains.

## Practice Directions

- Does `(x,y) -> x+y` define a morphism `A^2 -> A^1`?
- Does `t -> 1/(t-1)` define a morphism `A^1 -> A^1`?
- Show affine morphisms `X -> A^1` are the same as elements of `k[X]`.
- Find the indeterminacy of `[X:Y:Z] -> [X:Y]` from `P^2 dashrightarrow P^1`.
- Explain why birational equivalence is weaker than isomorphism.

## Replies

To the first objection: the chapter language is needed when the named data changes valid arguments, not when it is decorative.

To the second objection: the concrete calculation remains central, but the route records which hypotheses make it legitimate.

## Source Notes

- Primary index: `docs/algebraic-geometry-source-notes.md`.
- Source cache family: `sources/algebraic-geometry/`.
- Rights posture: clean-room synthesis only; no restricted source prose copied.

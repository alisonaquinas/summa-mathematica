---
title: Projective Varieties
status: drafted
sources:
  - algebraic-geometry-source-notes section-projective-varieties
kg_deps: []
exports:
  - def:algebraic-geometry-projective-varieties
  - thm:algebraic-geometry-projective-varieties
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does adding points at infinity make algebraic geometry less dependent on accidental affine charts?

## Objections

One objection says projective coordinates are ordinary coordinates with an extra variable.

Another objection says points at infinity are artificial bookkeeping.

## On The Contrary

Projective space records lines through the origin. Homogeneous equations make incidence and intersection counts stable under change of chart.

## Main Answer

> [!def] Projective Varieties Core Object {#def:algebraic-geometry-projective-varieties}
> This chapter studies homogeneous coordinates, projective closure, Bezout orientation. The objects are chosen so equations, functions, local data, and route choices remain visible in the same proof.
> Projective coordinates are scalar-equivalence classes of nonzero tuples.
> A projective variety is cut out by homogeneous polynomials.
> Projective closure homogenizes affine equations and includes points at infinity.
> Bezout-style counts require projective space, algebraic closure, no common component, and multiplicity.

> [!thm] Projective Varieties Working Test {#thm:algebraic-geometry-projective-varieties}
> A projective argument is complete when every equation is homogeneous, every coordinate statement respects scaling, and every affine chart claim is checked on the chart where its denominator coordinate is nonzero.
> [!proof]
> The listed hypotheses are exactly the data used by the chapter methods. If one is missing, the conclusion either weakens or routes to another chapter.

### Core Route

Projective space `P^n_k` consists of nonzero vectors `(a_0,...,a_n)` modulo common nonzero scalar multiplication. The notation `[a_0:...:a_n]` names an equivalence class, not a list of absolute coordinates.
A polynomial defines a projective zero set only when it is homogeneous. If `F` has degree `d`, then `F(lambda a)=lambda^d F(a)`, so the condition `F(a)=0` is well-defined on projective points.
The projective closure of an affine variety is obtained by homogenizing its defining equations and then taking the projective zero set. Dehomogenizing on the chart `x_0 != 0` returns the original affine picture, while the hyperplane `x_0=0` records points at infinity.
Bezout orientation: two plane projective curves of degrees `m` and `n`, with no common component and counted with multiplicity over algebraically closed `k`, meet in `mn` points. This chapter uses that as a routing principle, not as a full intersection-theory replacement.

### Proof And Computation Pattern

1. Check homogeneity before forming `V(F) subset P^n`.
2. Choose an affine chart only after naming which coordinate is nonzero.
3. Homogenize affine equations with a new variable, then inspect `x_0=0` for added points.
4. Use Bezout only after ruling out common components.

### Worked Examples

> [!example] Describe the affine chart `U_0` of `P^1_k`. {#ex:ag-projective-line-chart}
> **Problem.** Describe the affine chart `U_0` of `P^1_k`.
> **Setup.** `U_0` consists of `[x_0:x_1]` with `x_0 != 0`.
> **Steps.**
> 1. Scale by `x_0^{-1}`.
> 2. Every point has form `[1:t]`.
> 3. The missing point is `[0:1]`.
> **Answer.** `U_0 congruent A^1_k`, and `P^1_k` is affine line plus one point at infinity.
> **Check.** The coordinate `t=x_1/x_0` is chart-dependent.

> [!example] Find the projective closure of `y=x^2` in `A^2_k`. {#ex:ag-projective-closure-parabola}
> **Problem.** Find the projective closure of `y=x^2` in `A^2_k`.
> **Setup.** Use coordinates `[Z:X:Y]` with affine chart `Z=1`.
> **Steps.**
> 1. Rewrite as `Y Z = X^2`.
> 2. On `Z=1`, this gives `Y=X^2`.
> 3. At infinity set `Z=0`, so `X=0` and the point is `[0:0:1]`.
> **Answer.** The closure is `V(YZ-X^2) subset P^2_k`, with one point at infinity.
> **Check.** Homogenizing by degree prevents the invalid equation `Y=X^2` in projective space.

> [!example] Predict intersections of a line and a smooth conic in `P^2_k`. {#ex:ag-projective-bezout-line-conic}
> **Problem.** Predict intersections of a line and a smooth conic in `P^2_k`.
> **Setup.** Degrees are `1` and `2`, with no shared component.
> **Steps.**
> 1. Bezout orientation predicts `2` intersections counted with multiplicity.
> 2. A tangent line gives one geometric point with multiplicity `2`.
> 3. A secant gives two geometric points with multiplicity `1` each.
> **Answer.** The stable count is two.
> **Check.** Affine charts may hide one intersection at infinity.

## Common Failure Modes

- Writing nonhomogeneous equations in projective space.
- Dividing by a coordinate without restricting to its nonzero chart.
- Counting affine intersections and missing infinity.
- Using Bezout when curves share a component.

## Practice Directions

- Which of `X^2+YZ` and `X+Y^2` defines a projective plane curve?
- Homogenize `y=x+1` in coordinates `[Z:X:Y]`.
- Find points at infinity of `xy=1`.
- Explain why `[1:2]` and `[2:4]` are the same point in `P^1`.
- State why a naive affine intersection count can disagree with Bezout.

## Replies

To the first objection: the chapter language is needed when the named data changes valid arguments, not when it is decorative.

To the second objection: the concrete calculation remains central, but the route records which hypotheses make it legitimate.

## Source Notes

- Primary index: `docs/algebraic-geometry-source-notes.md`.
- Source cache family: `sources/algebraic-geometry/`.
- Rights posture: clean-room synthesis only; no restricted source prose copied.

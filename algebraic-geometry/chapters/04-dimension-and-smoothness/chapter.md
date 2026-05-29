---
title: Dimension And Smoothness
status: drafted
sources:
  - algebraic-geometry-source-notes section-dimension-and-smoothness
kg_deps: []
exports:
  - def:algebraic-geometry-dimension-and-smoothness
  - thm:algebraic-geometry-dimension-and-smoothness
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do dimension and smoothness become algebraic tests instead of pictures?

## Objections

One objection says dimension is visually obvious from equations.

Another objection says singular means only sharp corners or self-crossings.

## On The Contrary

Dimension is measured by chains of prime ideals, and smoothness is tested infinitesimally by tangent spaces and local rings.

## Main Answer

> [!def] Dimension And Smoothness Core Object {#def:algebraic-geometry-dimension-and-smoothness}
> This chapter studies Krull dimension, tangent spaces, singular loci. The objects are chosen so equations, functions, local data, and route choices remain visible in the same proof.
> Krull dimension counts prime chains.
> The Zariski tangent space is the linearized solution space at a point.
> Smoothness compares tangent dimension with local dimension.
> The singular locus is the set of nonsmooth points, often computed by Jacobian rank conditions.

> [!thm] Dimension And Smoothness Working Test {#thm:algebraic-geometry-dimension-and-smoothness}
> A dimension-smoothness solution is complete only after it states the coordinate ring or local ring, computes expected dimension, computes tangent data, and compares them.
> [!proof]
> The listed hypotheses are exactly the data used by the chapter methods. If one is missing, the conclusion either weakens or routes to another chapter.

### Core Route

For an affine variety `X` with coordinate ring `A`, its dimension is the Krull dimension of `A`: the supremum length of chains of prime ideals. In classical affine space, a nonzero hypersurface usually has dimension one less than the ambient space.
At a point `p` cut out by polynomials `f_1,...,f_r`, the Zariski tangent space is the solution space of the linear equations `sum_j (partial f_i/partial x_j)(p) v_j=0`. It captures first-order directions allowed by the equations.
A point is smooth when tangent dimension equals local dimension. For a hypersurface, singular points are exactly points where the equation and all first partial derivatives vanish.
The singular locus is algebraic: add the relevant minors of the Jacobian matrix to the defining ideal. Computation becomes an ideal problem, not a drawing problem.

### Proof And Computation Pattern

1. For hypersurface singularities, solve `f=0` and all first partials equal `0`.
2. For complete intersections, compute Jacobian rank and compare with expected codimension.
3. For dimension, use coordinate rings, prime ideals, or known dimension theorems rather than drawings.
4. For boundary cases, check reducible and nonreduced examples separately.

### Worked Examples

> [!example] Check smoothness of `X=V(y-x^2)`. {#ex:ag-smooth-parabola-jacobian}
> **Problem.** Check smoothness of `X=V(y-x^2)`.
> **Setup.** Use `f=y-x^2` in `A^2`.
> **Steps.**
> 1. Compute partials: `f_x=-2x`, `f_y=1`.
> 2. They never vanish simultaneously because `f_y=1`.
> 3. A plane hypersurface point is singular only if all partials vanish.
> **Answer.** The parabola is smooth.
> **Check.** No picture is needed.

> [!example] Find singular points of `V(y^2-x^2-x^3)`. {#ex:ag-node-singularity}
> **Problem.** Find singular points of `V(y^2-x^2-x^3)`.
> **Setup.** `f=y^2-x^2-x^3`.
> **Steps.**
> 1. Compute `f_x=-2x-3x^2`, `f_y=2y`.
> 2. Solve `f=f_x=f_y=0`.
> 3. `y=0`; `x(2+3x)=0`; checking `f=0` leaves `x=0`.
> **Answer.** The origin is singular.
> **Check.** The extra critical candidate `x=-2/3` is not on the curve.

> [!example] Find singular points of the cusp `V(y^2-x^3)`. {#ex:ag-cusp-singularity}
> **Problem.** Find singular points of the cusp `V(y^2-x^3)`.
> **Setup.** `f=y^2-x^3`.
> **Steps.**
> 1. Partials are `f_x=-3x^2`, `f_y=2y`.
> 2. Both vanish only at `(0,0)`.
> 3. The point lies on `f=0`.
> **Answer.** The cusp is singular at the origin and smooth elsewhere.
> **Check.** Tangent space at the origin is all of `A^2`, larger than curve dimension `1`.

## Common Failure Modes

- Using a drawing as a proof of dimension.
- Forgetting to impose the original equation when solving derivative equations.
- Confusing ambient tangent space with tangent space to the variety.
- Assuming reduced and irreducible behavior without checking the ideal.

## Practice Directions

- Find singular points of `V(xy) subset A^2`.
- What is the tangent space to `A^n` at any point?
- Check smoothness of `V(x^2+y^2-1)` over a field of characteristic not `2`.
- Why can tangent dimension detect singularity?
- Explain when this chapter should route to commutative algebra.

## Replies

To the first objection: the chapter language is needed when the named data changes valid arguments, not when it is decorative.

To the second objection: the concrete calculation remains central, but the route records which hypotheses make it legitimate.

## Source Notes

- Primary index: `docs/algebraic-geometry-source-notes.md`.
- Source cache family: `sources/algebraic-geometry/`.
- Rights posture: clean-room synthesis only; no restricted source prose copied.

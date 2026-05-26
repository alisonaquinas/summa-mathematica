---
title: Elliptic Curves
status: tested
sources:
  - number-theory-repo-derived section 1
kg_deps:
  def:number-theory-elliptic-curves: []
  def:number-theory-weierstrass-curve:
    - def:number-theory-elliptic-curves
  def:number-theory-elliptic-group-law:
    - def:number-theory-weierstrass-curve
  def:number-theory-ec-arithmetic-contexts:
    - def:number-theory-elliptic-group-law
  thm:number-theory-elliptic-curves-test:
    - def:number-theory-elliptic-group-law
  thm:number-theory-hasse-bound:
    - def:number-theory-ec-arithmetic-contexts
  thm:number-theory-scalar-multiplication:
    - def:number-theory-elliptic-group-law
exports:
  - def:number-theory-elliptic-curves
  - def:number-theory-weierstrass-curve
  - def:number-theory-elliptic-group-law
  - def:number-theory-ec-arithmetic-contexts
  - thm:number-theory-elliptic-curves-test
  - thm:number-theory-hasse-bound
  - thm:number-theory-scalar-multiplication
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does a nonsingular cubic become an arithmetic group?

## Objections

One objection says the affine addition formulas are the whole theory. Another says finite-field examples are enough. A third says cryptographic use can be treated as ordinary curve arithmetic.

## On The Contrary

An elliptic curve is a nonsingular genus-one curve with a chosen point at infinity. The group law is arithmetic, but its meaning changes over `Q`, finite fields, local fields, and protocol settings.

## Main Answer

> [!def] Elliptic Curve {#def:number-theory-elliptic-curves}
> Over a field, an elliptic curve is a nonsingular projective genus-one curve with a specified base point. In short Weierstrass form over characteristic not `2` or `3`, it can be written `y^2=x^3+ax+b` with nonzero discriminant.

> [!def] Weierstrass Curve and Discriminant {#def:number-theory-weierstrass-curve}
> For `E: y^2=x^3+ax+b`, the discriminant is `Delta=-16(4a^3+27b^2)`. If `Delta=0`, the cubic is singular and the elliptic-curve group law does not apply.

> [!def] Group Law {#def:number-theory-elliptic-group-law}
> The point at infinity `O` is the identity. A line through `P` and `Q` meets the cubic in a third point; reflecting that third point gives `P+Q`.

> [!def] Arithmetic Contexts {#def:number-theory-ec-arithmetic-contexts}
> Over `Q`, torsion, rank, heights, and descent are central. Over finite fields, group order, scalar multiplication, and discrete logarithms are central. Over local fields, reduction and valuations are central.

> [!thm] Affine Addition Formula {#thm:number-theory-elliptic-curves-test}
> For `P=(x_1,y_1)` and `Q=(x_2,y_2)` with `P != Q`, slope `m=(y_2-y_1)/(x_2-x_1)` gives `x_3=m^2-x_1-x_2`, `y_3=m(x_1-x_3)-y_1`, and `P+Q=(x_3,y_3)`. For doubling, use `m=(3x_1^2+a)/(2y_1)` when the denominator is nonzero.
> [!proof]
> Substitute the line equation into the cubic. Vieta's relation gives the sum of intersection `x`-coordinates, and reflection across the `x`-axis gives the group sum. Associativity is deeper than the formula and is normally proved geometrically or algebraically.

> [!thm] Hasse Bound {#thm:number-theory-hasse-bound}
> For an elliptic curve over `F_q`, `|#E(F_q)-(q+1)| <= 2sqrt(q)`.

> [!thm] Scalar Multiplication {#thm:number-theory-scalar-multiplication}
> Repeated doubling and addition computes `[n]P` with `O(log n)` group operations.

## Worked Examples

> [!example] Routine computation {ex:10-elliptic-curves-routine}
> **Problem.** On `E: y^2=x^3+2x+2` over `F_17`, add `P=(5,1)` and `Q=(6,3)`.
>
> **Setup.** Use finite-field slope arithmetic.
>
> **Steps.**
>
> 1. `m=(3-1)/(6-5)=2`.
> 2. `x_3=2^2-5-6 == 10 (mod 17)`.
> 3. `y_3=2*(5-10)-1 == 6 (mod 17)`.
>
> **Answer.** `P+Q=(10,6)`.
>
> **Check.** `6^2 == 10^3+2*10+2 (mod 17)`.

> [!example] Conceptual boundary {ex:10-elliptic-curves-boundary}
> **Problem.** Why is `y^2=x^3` not an elliptic curve in short Weierstrass form?
>
> **Setup.** Test the discriminant.
>
> **Steps.**
>
> 1. Here `a=0` and `b=0`.
> 2. `Delta=-16(4a^3+27b^2)=0`.
> 3. The curve has a singular point, so the elliptic-curve group theorem is unavailable.
>
> **Answer.** It is a singular cubic, not an elliptic curve.
>
> **Check.** Do not apply elliptic addition formulas when nonsingularity fails.

> [!example] Source-backed continuation {ex:10-elliptic-curves-continuation}
> **Problem.** Count points on `E: y^2=x^3+x+1` over `F_5` and route the result.
>
> **Setup.** Squares modulo `5` are `0,1,4`.
>
> **Steps.**
>
> 1. For `x=0`, right side is `1`: two points.
> 2. For `x=1`, right side is `3`: no points.
> 3. For `x=2,3,4`, right sides are `1,1,4`: two points each.
> 4. Add `O`.
>
> **Answer.** `#E(F_5)=9`.
>
> **Source route.** Finite-field point counting and DLP route to the Washington and Silverman elliptic-curve files; rational points and modularity route to the Milne and Husemoller files.

## Visible Practice Flow

1. `exr:10-elliptic-curves-routine`: add two finite-field points.
2. `exr:10-elliptic-curves-conceptual`: identify why singular curves are excluded.
3. `exr:10-elliptic-curves-derivation`: derive one affine addition coordinate.
4. `exr:10-elliptic-curves-synthesis`: count small finite-field points.
5. `exr:10-elliptic-curves-error-diagnosis`: reject unchecked protocol points.

## Working Method

1. State the field and characteristic.
2. Check nonsingularity and identify `O`.
3. Choose the arithmetic context: `Q`, finite field, local field, complex torus, or cryptographic subgroup.
4. Verify with curve membership, denominator checks, subgroup conditions, point counts, or source-lane route.

## Common Failure Mode

Do not treat every cubic equation as an elliptic curve. Nonsingularity and the point at infinity are structural, not cosmetic.

## Replies

To the first objection: affine formulas are a computational face of a projective group law. To the second: finite-field examples do not cover rational rank or local reduction. To the third: cryptographic use adds validation and threat-model conditions outside pure arithmetic.

---
title: Multiple Integrals
status: tested
sources:
  - calculus-sequence-repo-derived §14
kg_deps:
  def:calculus-sequence-iterated-integral:
    - def:calculus-sequence-multiple-integrals
  def:calculus-sequence-region-setup:
    - def:calculus-sequence-multiple-integrals
  def:calculus-sequence-jacobian-factor:
    - def:calculus-sequence-region-setup
  def:calculus-sequence-coordinate-multiple-integrals:
    - def:calculus-sequence-jacobian-factor
  def:calculus-sequence-multiple-integral-application:
    - def:calculus-sequence-multiple-integrals
  thm:calculus-sequence-multiple-integrals-test:
    - def:calculus-sequence-iterated-integral
    - def:calculus-sequence-region-setup
    - def:calculus-sequence-jacobian-factor
    - def:calculus-sequence-coordinate-multiple-integrals
    - def:calculus-sequence-multiple-integral-application
exports:
  - def:calculus-sequence-multiple-integrals
  - def:calculus-sequence-iterated-integral
  - def:calculus-sequence-region-setup
  - def:calculus-sequence-jacobian-factor
  - def:calculus-sequence-coordinate-multiple-integrals
  - def:calculus-sequence-multiple-integral-application
  - thm:calculus-sequence-multiple-integrals-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does one set up and use a multiple integral so that the bounds,
differential, and coordinate system describe the same region?

## Objections

One objection says that a double integral is just an antiderivative problem
done twice, so the region can be handled after the calculation starts. Another
says that polar, cylindrical, and spherical coordinates are only notation
changes. A third says that applications such as mass and center of mass are
separate formulas rather than interpretations of the same accumulation idea.

## On The Contrary

A multiple integral accumulates small area or volume pieces. The calculation is
valid only when the integrand, region, order of integration, and area or volume
factor all describe those pieces consistently.

## Main Answer

> [!def] Multiple integral {#def:calculus-sequence-multiple-integrals}
> A multiple integral accumulates a scalar quantity over a planar region or a
> solid region by adding contributions from small area or volume elements.

For a planar region `R`, the notation

$$\iint_R f(x,y)\,dA$$

means that each small area element contributes approximately
`f(x,y) Delta A`. For a solid region `E`,

$$\iiint_E f(x,y,z)\,dV$$

means that each small volume element contributes approximately
`f(x,y,z) Delta V`. If `f` is height, the double integral gives volume under a
surface. If `f` is density, the integral gives mass. If `f=1`, the integral
measures the region itself: area in two variables or volume in three variables.

> [!def] Iterated integral {#def:calculus-sequence-iterated-integral}
> An iterated integral is a multiple integral written as repeated
> one-variable integrals whose bounds describe slices of the region.

The order of the differentials tells which variable is integrated first. For

$$\int_a^b\int_{g_1(x)}^{g_2(x)} f(x,y)\,dy\,dx,$$

the inner integral moves vertically through a slice at fixed `x`, and the outer
integral moves the slice from `x=a` to `x=b`. For continuous functions on the
bounded regions used in this course, Fubini's theorem justifies evaluating a
multiple integral by iterated integrals and changing order when the same region
is described correctly. Tonelli's theorem has a simpler calculus-level lesson:
when the integrand is nonnegative, changing the order does not rely on hidden
cancellation. In this chapter, that intuition is used to check setups, not to
replace the need for correct bounds.

> [!def] Region-first setup {#def:calculus-sequence-region-setup}
> A region-first setup describes the geometric region before writing the
> integral, then chooses an order of integration whose bounds match the chosen
> slices.

Use this sequence.

1. Name the target quantity: area, volume, mass, average value, moment, or a
   general accumulated quantity.
2. Describe the region with inequalities.
3. Choose the outer variable range.
4. For a typical outer-variable value, write the inner-variable bounds.
5. Attach the correct differential: `dA`, `dV`, `dy dx`, `dz dy dx`, or a
   transformed factor such as `r dr dtheta`.
6. Check units and boundary curves before evaluating.

For example, the triangular region below can be read in two orders.

| Region description | Iterated form |
|---|---|
| `0 <= x <= 1`, `x^2 <= y <= 1` | `int_0^1 int_{x^2}^1 f(x,y) dy dx` |
| `0 <= y <= 1`, `0 <= x <= sqrt(y)` | `int_0^1 int_0^{sqrt(y)} f(x,y) dx dy` |

Both rows describe the same set of points. They are not two different
problems; they are two slice descriptions of one region.

### Double And Triple Integrals

Double integrals over rectangles have constant bounds:

$$\int_a^b\int_c^d f(x,y)\,dy\,dx.$$

General planar regions have at least one variable bound depending on the other
variable. A type-I description has `a <= x <= b` and
`g_1(x) <= y <= g_2(x)`. A type-II description has `c <= y <= d` and
`h_1(y) <= x <= h_2(y)`.

Triple integrals add one more slicing decision. A solid may be described by
vertical columns,

$$\iint_D\int_{z_1(x,y)}^{z_2(x,y)} f(x,y,z)\,dz\,dA,$$

or by fully iterated bounds such as

$$\int_a^b\int_{g_1(x)}^{g_2(x)}
  \int_{z_1(x,y)}^{z_2(x,y)} f(x,y,z)\,dz\,dy\,dx.$$

The same discipline applies: the bounds must describe the solid, and the
innermost integral moves through the innermost variable while the other
variables are held fixed.

> [!def] Jacobian factor {#def:calculus-sequence-jacobian-factor}
> A Jacobian factor is the absolute value of the determinant that converts
> area or volume elements from new coordinates back to the original
> coordinates.

For a change of variables

$$x=x(u,v),\qquad y=y(u,v),$$

the area element changes by

$$dA =
\left|\det
\begin{pmatrix}
x_u & x_v\\
y_u & y_v
\end{pmatrix}\right|\,du\,dv.$$

The absolute value is used because area and volume are nonnegative. Orientation
may change the sign of the determinant, but the ordinary multiple integral
counts size unless an oriented integral is being studied.

> [!def] Coordinate multiple integrals {#def:calculus-sequence-coordinate-multiple-integrals}
> Coordinate multiple integrals use a coordinate system whose level curves or
> level surfaces fit the region, together with the matching area or volume
> factor.

The standard factors are:

| Coordinates | Transformation | Element |
|---|---|---|
| Polar | `x=r cos theta`, `y=r sin theta` | `dA = r dr dtheta` |
| Cylindrical | `x=r cos theta`, `y=r sin theta`, `z=z` | `dV = r dz dr dtheta` in the listed order |
| Spherical | `x=rho sin phi cos theta`, `y=rho sin phi sin theta`, `z=rho cos phi` | `dV = rho^2 sin phi d rho d phi dtheta` in the listed order |

The factor is part of the integral, not an optional correction. Polar
coordinates fit disks, annuli, sectors, and circular boundaries. Cylindrical
coordinates fit solids with circular horizontal slices. Spherical coordinates
fit balls, shells, cones through the origin, and regions whose distance from
the origin is central.

> [!def] Multiple-integral application model {#def:calculus-sequence-multiple-integral-application}
> A multiple-integral application model chooses an integrand whose units
> express the local contribution and integrates it over the region where the
> contribution is present.

Common models include:

| Quantity | Setup |
|---|---|
| Area of `R` | `iint_R 1 dA` |
| Volume of `E` | `iiint_E 1 dV` |
| Mass of a lamina | `M = iint_R rho(x,y) dA` |
| Average value on `R` | `(1/area(R)) iint_R f dA` |
| First moment about the `yz`-plane | `iiint_E x rho(x,y,z) dV` |
| Center of mass coordinate | `bar x = (1/M) iiint_E x rho dV` |

The integrand carries the physical meaning. The region carries where that
meaning applies. The differential and coordinate factor carry the size of each
small piece.

> [!example] Double integral over a triangular region {#ex:multiple-integral-triangle}
> **Problem.** Compute `iint_R (x+2y) dA`, where `R` is the triangle
> `0 <= x <= 1`, `0 <= y <= 1-x`.
> **Setup.** Use vertical slices: for each fixed `x`, `y` runs from `0` to
> `1-x`.
> **Steps.**
> 1. Write the iterated integral as `int_0^1 int_0^{1-x} (x+2y) dy dx`.
> 2. The inner integral is `x(1-x)+(1-x)^2`.
> 3. Simplify the inner result to `1-x`.
> 4. Integrate `int_0^1 (1-x) dx = 1/2`.
> **Answer.** The accumulated value is `1/2`.
> **Check.** The integrand is positive on the region, so a positive answer
> with the same scale as the triangular area is reasonable.

> [!example] Reversing order without changing the region {#ex:order-change-region}
> **Problem.** Rewrite `int_0^1 int_{x^2}^1 f(x,y) dy dx` with `dx` first.
> **Setup.** The original bounds say `0 <= x <= 1` and `x^2 <= y <= 1`.
> **Steps.**
> 1. The lowest possible `y` is `0`; the highest is `1`.
> 2. For a fixed `y` between `0` and `1`, the condition `x^2 <= y` gives `0 <= x <= sqrt(y)`.
> 3. Write the reversed order as `int_0^1 int_0^{sqrt(y)} f(x,y) dx dy`.
> **Answer.** The equivalent setup is
> `int_0^1 int_0^{sqrt(y)} f(x,y) dx dy`.
> **Check.** A test point such as `(1/2,1/4)` lies on the boundary in both
> descriptions, and `(1/2,1/2)` lies inside both.

> [!example] Polar coordinate setup {#ex:polar-quarter-annulus}
> **Problem.** Integrate `x^2+y^2` over the quarter annulus
> `1 <= x^2+y^2 <= 4` in the first quadrant.
> **Setup.** In polar coordinates, `x^2+y^2=r^2`, the region is
> `1 <= r <= 2`, `0 <= theta <= pi/2`, and `dA=r dr dtheta`.
> **Steps.**
> 1. Rewrite the integral as `int_0^{pi/2} int_1^2 r^2 r dr dtheta`.
> 2. Integrate in `r`: `int_1^2 r^3 dr = (16-1)/4 = 15/4`.
> 3. Multiply by the angular width `pi/2`.
> **Answer.** The value is `15 pi / 8`.
> **Check.** The extra factor `r` appears because area sectors widen as
> distance from the origin increases.

> [!example] Spherical volume check {#ex:spherical-ball-volume}
> **Problem.** Use spherical coordinates to compute the volume of a ball of
> radius `a`.
> **Setup.** Use `0 <= rho <= a`, `0 <= phi <= pi`, `0 <= theta <= 2pi`, and
> `dV=rho^2 sin(phi) d rho d phi dtheta`.
> **Steps.**
> 1. Write `int_0^{2pi} int_0^pi int_0^a rho^2 sin(phi) d rho d phi dtheta`.
> 2. The `rho` integral gives `a^3/3`.
> 3. The `phi` integral gives `2`.
> 4. The `theta` integral gives `2pi`.
> **Answer.** The volume is `4 pi a^3 / 3`.
> **Check.** The result matches the known scaling law for a ball: volume is
> proportional to the cube of the radius.

> [!thm] Multiple Integrals Test {#thm:calculus-sequence-multiple-integrals-test}
> A multiple-integral solution is complete when it names the accumulated
> quantity, describes the region before calculating, chooses bounds that match
> the chosen slices, includes the correct differential or Jacobian factor, and
> checks the result by units, sign, region containment, or a simple special
> case.
> [!proof]
> Naming the quantity fixes the units of the integrand. Describing the region
> first prevents the bounds from becoming a memorized pattern. Slice-matched
> bounds make the iterated integral describe exactly the intended points.
> Coordinate changes replace one family of small pieces by another, so the
> Jacobian factor is required for area or volume. The final check compares the
> answer to the original geometry and model, which catches wrong order,
> missing factors, and region errors.

## Common Failure Modes

The most common failure is writing bounds before deciding what a typical slice
looks like. The repair is to draw or tabulate the region with inequalities
first. Another common failure is dropping the polar or cylindrical factor `r`,
or the spherical factor `rho^2 sin(phi)`. The repair is to write the
differential at the same time as the coordinate transformation. A third failure
is treating mass, average value, and center of mass as disconnected formulas.
The repair is to identify the local contribution and then integrate that
contribution over the appropriate region.

## Practice

1. Set up and evaluate a double integral over a rectangle.
2. Rewrite a double integral over a general region in the opposite order.
3. Choose polar coordinates for a circular region and include the factor `r`.
4. Set up a triple integral for a solid between two surfaces.
5. Choose cylindrical or spherical coordinates for a solid with symmetry.
6. Model mass, average value, or center of mass from a density function.
7. Diagnose an error where the bounds describe the wrong region or a Jacobian
   factor is missing.

## Replies

To the first objection: repeated antiderivatives are the computation, but the
region determines which repeated antiderivatives are valid. To the second:
coordinate systems change the size of small pieces, so the Jacobian factor is
part of the setup. To the third: applications differ in integrand and units,
but they share the same accumulation structure.

---
title: Applications Of Integrals
status: tested
sources:
  - calculus-sequence-repo-derived §8
kg_deps:
  def:calculus-sequence-integral-application-model:
    - def:calculus-sequence-applications-of-integrals
  def:calculus-sequence-volume-model:
    - def:calculus-sequence-integral-application-model
  def:calculus-sequence-arc-length-surface-area-model:
    - def:calculus-sequence-integral-application-model
  def:calculus-sequence-average-value-model:
    - def:calculus-sequence-integral-application-model
  def:calculus-sequence-physical-accumulation:
    - def:calculus-sequence-integral-application-model
  thm:calculus-sequence-applications-of-integrals-test:
    - def:calculus-sequence-integral-application-model
    - def:calculus-sequence-volume-model
    - def:calculus-sequence-arc-length-surface-area-model
    - def:calculus-sequence-average-value-model
    - def:calculus-sequence-physical-accumulation
exports:
  - def:calculus-sequence-applications-of-integrals
  - def:calculus-sequence-integral-application-model
  - def:calculus-sequence-volume-model
  - def:calculus-sequence-arc-length-surface-area-model
  - def:calculus-sequence-average-value-model
  - def:calculus-sequence-physical-accumulation
  - thm:calculus-sequence-applications-of-integrals-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner turn a geometric or physical question into a definite
integral without treating the chapter as a bag of formulas?

## Learning Targets

- Translate a diagram, verbal model, or physical situation into a definite
  integral with a named variable, bounds, and units.
- Choose between top-minus-bottom, right-minus-left, washers, shells, slicing,
  arc length, surface area, average value, work, mass, and moments.
- Decide when an integral should be signed and when an absolute or positive
  geometric quantity is required.
- Check an answer by dimensions, limiting cases, sign, and agreement with a
  simple model.

## Prerequisites

This chapter assumes definite integrals, antiderivatives, substitution, basic
graph intersection, and the Fundamental Theorem of Calculus. It also assumes
that a learner can read a small diagram: horizontal and vertical slices mean
different variables, different bounds, and different units.

## Objections

One objection says that applications of integrals are mostly formulas: area is
top minus bottom, washers are outer radius squared minus inner radius squared,
and work is force times distance. A second objection says that the drawing
already contains the answer, so the integral is only a transcription task.

## On The Contrary

A definite integral is a limit of small contributions. The formula is correct
only after the contribution, the slice thickness, the bounds, and the units
have all been named.

## Main Answer

> [!def] Applications Of Integrals {#def:calculus-sequence-applications-of-integrals}
> An application of integrals is a model in which a total quantity is obtained
> by adding many small pieces. Each piece has a local size, a thickness or
> change variable, and a unit. The integral records the limiting total after the
> pieces are made arbitrarily thin.

The guiding question is not "Which formula looks familiar?" The guiding
question is "What small piece am I adding?" Once the piece is known, the
integral usually writes itself.

| Quantity | Small piece | Typical integral | Unit check |
|----------|-------------|------------------|------------|
| Area between curves | height times width | $\int_a^b(\text{top}-\text{bottom})\,dx$ | length squared |
| Volume by slicing | cross-section area times thickness | $\int_a^b A(x)\,dx$ | length cubed |
| Washer volume | annular area times thickness | $\pi\int_a^b(R^2-r^2)\,dx$ | length cubed |
| Shell volume | circumference times height times thickness | $2\pi\int_a^b(\text{radius})(\text{height})\,dx$ | length cubed |
| Average value | total divided by interval length | $\frac{1}{b-a}\int_a^b f(x)\,dx$ | same as $f$ |
| Work | force times displacement | $\int_a^b F(x)\,dx$ | force-distance |
| Mass | density times length, area, or volume element | $\int \rho\,dL$, $\int \rho\,dA$, or $\int \rho\,dV$ | mass |
| Moment | distance from axis times mass element | $\int x\,dm$ or $\int y\,dm$ | mass-length |

> [!def] Integral Application Model {#def:calculus-sequence-integral-application-model}
> An integral application model is a four-part description: the accumulated
> quantity, the representative small piece, the interval or region over which
> pieces are added, and the interpretation of the final sign and units.

The model must be written before computation. A vertical slice through a planar
region has width $dx$ and height measured in the $y$-direction. If the region is
bounded above by $g(x)$ and below by $f(x)$ on $[a,b]$, its area is

$$
\int_a^b (g(x)-f(x))\,dx.
$$

The integrand must be nonnegative on the chosen interval for a literal area
calculation. If the two curves cross inside the interval, split the interval at
the crossing or integrate the absolute difference. A signed integral can be
useful for net change; it is not automatically the same as geometric area.

> [!example] Area Between Curves {#ex:applications-integrals-area-between-curves}
> **Problem.** Find the area enclosed by $y=2x$ and $y=x^2$.
> **Setup.** The curves meet where $2x=x^2$, so $x=0$ and $x=2$. On this
> interval $2x\ge x^2$, so the vertical-slice height is $2x-x^2$.
> **Steps.**
> 1. Name the piece: rectangle height $(2x-x^2)$ and width $dx$.
> 2. Use the intersection points as bounds.
> 3. Integrate the positive height: $\int_0^2(2x-x^2)\,dx$.
> **Answer.** The area is $\left[x^2-\frac{x^3}{3}\right]_0^2=\frac{4}{3}$ square units.
> **Check.** The integrand is nonnegative on $[0,2]$, and area has square-unit
> dimensions.

## Volumes

> [!def] Volume Model {#def:calculus-sequence-volume-model}
> A volume model is an integral in which each small contribution is a
> cross-sectional area or a thin cylindrical shell multiplied by a thickness.
> The slice direction determines the variable, the bounds, and the radius or
> height functions.

The general slicing method is the least mysterious:

$$
V=\int_a^b A(x)\,dx,
$$

where $A(x)$ is the area of the cross-section perpendicular to the $x$-axis.
Washers and disks are special cases of slicing. If rotating around a horizontal
axis with vertical slices, the cross-section is a disk or annulus:

$$
V=\pi\int_a^b\left(R(x)^2-r(x)^2\right)\,dx.
$$

Shells use slices parallel to the axis of rotation. A shell has circumference
$2\pi(\text{radius})$, height, and thickness:

$$
V=2\pi\int_a^b(\text{radius})(\text{height})\,dx.
$$

The washer and shell methods often both work. The better choice is the one that
makes radius, height, and bounds simple in the variable being integrated.

> [!example] Washer And Shell Choice {#ex:applications-integrals-volume-choice}
> **Problem.** The region under $y=\sqrt{x}$ on $0\le x\le4$ is rotated about
> the $x$-axis. Set up the volume.
> **Setup.** Vertical slices are perpendicular to the axis of rotation and
> produce disks of radius $\sqrt{x}$.
> **Steps.**
> 1. The disk area is $\pi(\sqrt{x})^2=\pi x$.
> 2. The thickness is $dx$ and the bounds are $0$ to $4$.
> 3. The volume is $\pi\int_0^4 x\,dx$.
> **Answer.** $V=8\pi$ cubic units.
> **Check.** The radius has length units, so $\pi r^2\,dx$ has cubic units.

> [!example] Shells versus washers {#ex:applications-integrals-shell-washer-contrast}
> **Problem.** The region bounded by $y=x$ and $y=x^2$ is rotated about the
> $y$-axis. Set up a shell integral and a washer integral for the volume.
> **Setup.** The curves meet at $x=0$ and $x=1$. Vertical slices are parallel
> to the axis, so they form shells. Horizontal slices are perpendicular to the
> axis, so they form washers.
> **Steps.**
> 1. Shells: radius $x$, height $x-x^2$, bounds $0\le x\le1$.
> 2. The shell setup is $V=2\pi\int_0^1 x(x-x^2)\,dx$.
> 3. Washers require solving for $x$: right radius $\sqrt{y}$ and inner radius
>    $y$, for $0\le y\le1$.
> 4. The washer setup is $V=\pi\int_0^1((\sqrt{y})^2-y^2)\,dy$.
> **Answer.** Both integrals compute the same volume; shells avoid solving for
> both inverse curves.
> **Check.** Shell bounds are $x$-values and washer bounds are $y$-values.

> [!def] Arc Length And Surface Area Model {#def:calculus-sequence-arc-length-surface-area-model}
> Arc length and surface area of revolution accumulate local geometric pieces
> whose size is set by the curve's differential length, not by a rectangular
> slice alone.

For arc length, the small piece is not a rectangle. A small change $dx$
combined with a vertical change $dy=f'(x)\,dx$ gives a small segment length

$$
ds=\sqrt{1+(f'(x))^2}\,dx.
$$

Thus the arc length of $y=f(x)$ on $[a,b]$ is

$$
L=\int_a^b\sqrt{1+(f'(x))^2}\,dx.
$$

If this curve is revolved around the $x$-axis and $f(x)\ge0$, the surface area
piece is circumference times arc-length element:

$$
S=2\pi\int_a^b f(x)\sqrt{1+(f'(x))^2}\,dx.
$$

The radius must be a distance from the axis, not merely the displayed function.
For another axis, replace $f(x)$ with the appropriate distance to that axis.

> [!example] Arc length {#ex:applications-integrals-arc-length}
> **Problem.** Find the length of $y=\frac{2}{3}x^{3/2}$ on $0\le x\le1$.
> **Setup.** Use $L=\int_a^b\sqrt{1+(f'(x))^2}\,dx$.
> **Steps.**
> 1. $f'(x)=\sqrt{x}$.
> 2. The length integral is $\int_0^1\sqrt{1+x}\,dx$.
> 3. Integrate: $\left.\frac{2}{3}(1+x)^{3/2}\right|_0^1$.
> **Answer.** $L=\frac{2}{3}(2^{3/2}-1)$.
> **Check.** The answer is greater than the horizontal distance $1$, as it
> should be for a nonhorizontal curve.

> [!example] Surface area of revolution {#ex:applications-integrals-surface-area}
> **Problem.** Rotate $y=x$ on $0\le x\le2$ about the $x$-axis. Find the
> surface area.
> **Setup.** Radius is $y=x$, and $ds=\sqrt{1+(1)^2}\,dx=\sqrt{2}\,dx$.
> **Steps.**
> 1. Use $S=2\pi\int_0^2 x\sqrt{2}\,dx$.
> 2. Compute $2\pi\sqrt{2}\left[x^2/2\right]_0^2$.
> **Answer.** $S=4\pi\sqrt{2}$.
> **Check.** This matches the lateral area of a cone with radius $2$ and slant
> height $2\sqrt{2}$.

## Average Value And Physical Accumulation

> [!def] Average Value Model {#def:calculus-sequence-average-value-model}
> The average value of a continuous function on $[a,b]$ is the constant height
> with the same signed accumulated area over that interval.

The average value of a continuous function on $[a,b]$ is

$$
f_{\text{avg}}=\frac{1}{b-a}\int_a^b f(x)\,dx.
$$

This is not the average of endpoints. It is the constant height whose rectangle
over $[a,b]$ has the same signed area as the graph. If $f$ is a temperature
function, the answer has temperature units; if $f$ is velocity, the answer has
velocity units.

> [!def] Physical Accumulation {#def:calculus-sequence-physical-accumulation}
> A physical accumulation integral adds local physical contributions such as
> force times displacement, density times size element, or distance from an axis
> times mass element. The differential must carry the physical unit that makes
> the product meaningful.

For work done by a variable force along a line,

$$
W=\int_a^b F(x)\,dx.
$$

The sign records whether the force acts with or against the positive direction
of motion. If the problem asks for energy expended while direction changes, the
model may need $|F(x)|$ or a piecewise description. Units expose mistakes:
newtons times meters give joules, and pounds times feet give foot-pounds.

For a rod on $[a,b]$ with linear density $\rho(x)$,

$$
m=\int_a^b\rho(x)\,dx,\qquad
M_y=\int_a^b x\rho(x)\,dx,\qquad
\bar{x}=\frac{M_y}{m}.
$$

Mass is total density times length. Moment is mass weighted by distance from an
axis. The center of mass is the balance point, so it must lie in the convex
hull of the object when density is nonnegative.

> [!example] Work With Units {#ex:applications-integrals-work-units}
> **Problem.** A spring requires force $F(x)=12x$ newtons to stretch it $x$
> meters from equilibrium. Find the work to stretch it from $0.1$ m to $0.4$ m.
> **Setup.** Work is force times displacement. The force varies with $x$, so add
> thin pieces $F(x)\,dx$.
> **Steps.**
> 1. Use bounds that match the displacement variable: $0.1\le x\le0.4$.
> 2. Write $W=\int_{0.1}^{0.4}12x\,dx$.
> 3. Compute $6x^2\big|_{0.1}^{0.4}$.
> **Answer.** $W=6(0.16-0.01)=0.9$ joules.
> **Check.** Newtons times meters are joules, and the positive answer matches a
> stretching force acting in the direction of displacement.

> [!example] Mass and center of mass {#ex:applications-integrals-center-of-mass}
> **Problem.** A rod on $0\le x\le2$ has density $\rho(x)=1+x$ kg/m. Find its
> mass and center of mass.
> **Setup.** Use $m=\int_0^2\rho(x)\,dx$ and
> $\bar{x}=\frac{1}{m}\int_0^2x\rho(x)\,dx$.
> **Steps.**
> 1. $m=\int_0^2(1+x)\,dx=\left[x+x^2/2\right]_0^2=4$ kg.
> 2. $M_y=\int_0^2x(1+x)\,dx=\int_0^2(x+x^2)\,dx=2+8/3=14/3$ kg-m.
> 3. $\bar{x}=M_y/m=(14/3)/4=7/6$ m.
> **Answer.** The center of mass is at $x=7/6$.
> **Check.** Since density is larger near $x=2$, the balance point lies to the
> right of the midpoint $1$.

> [!example] Signed versus total accumulation {#ex:applications-integrals-signed-total}
> **Problem.** A particle has velocity $v(t)=t-1$ on $0\le t\le2$. Find
> displacement and total distance.
> **Setup.** Displacement uses signed velocity. Total distance uses speed
> $|v(t)|$ and must split at $t=1$.
> **Steps.**
> 1. Displacement is $\int_0^2(t-1)\,dt=0$.
> 2. Distance is $\int_0^1(1-t)\,dt+\int_1^2(t-1)\,dt=1/2+1/2=1$.
> **Answer.** Displacement is `0`; total distance is `1`.
> **Check.** Cancellation is intended for displacement but not for distance.

## Model Checks

> [!thm] Applications Of Integrals Test {#thm:calculus-sequence-applications-of-integrals-test}
> A proposed integral application is complete when it identifies the small
> piece being accumulated, uses bounds in the same variable as the
> differential, preserves the intended sign or absolute interpretation, and
> passes a unit or limiting-case check.
> [!proof]
> The small piece determines the integrand. The differential determines the
> variable and therefore the bounds. The sign convention determines whether the
> integral represents net change, geometric size, work with direction, or total
> magnitude. A unit or limiting-case check confirms that the model still answers
> the original question.

Use the following checks before trusting a numerical answer.

1. **Slice check.** Is the slice vertical, horizontal, perpendicular to the
   axis, or parallel to it?
2. **Bounds check.** Are the bounds values of the integration variable?
3. **Sign check.** Is the problem asking for net signed accumulation or total
   positive size?
4. **Unit check.** Does the integrand times the differential have the requested
   unit?
5. **Simple-model check.** If the function is constant, linear, or symmetric,
   does the integral reduce to the expected elementary formula?

## Practice Directions

- For every area problem, draw or describe one representative slice before
  writing the integral.
- For every volume problem, state the axis, slice direction, radius, height,
  and bounds.
- For every physical problem, attach units to the integrand and to the final
  answer.
- For every signed quantity, say whether cancellation is intended.

## Replies

To the first objection: formulas are useful, but each formula is a compressed
record of a small-piece model. Using the formula without reconstructing the
piece hides the choice of variable, bounds, sign, and units.

To the second objection: a drawing helps only after it has been translated into
slices. The same drawn region can lead to different integrals when the slice
direction or axis of rotation changes.

---
title: Parametric And Polar
status: tested
sources:
  - calculus-sequence-repo-derived §11
kg_deps:
  def:calculus-sequence-parametric-curve:
    - def:calculus-sequence-parametric-and-polar
  def:calculus-sequence-parametric-speed:
    - def:calculus-sequence-parametric-curve
  def:calculus-sequence-parametric-acceleration-geometry:
    - def:calculus-sequence-parametric-speed
  def:calculus-sequence-polar-coordinate-model:
    - def:calculus-sequence-parametric-and-polar
  def:calculus-sequence-polar-area-model:
    - def:calculus-sequence-polar-coordinate-model
  def:calculus-sequence-polar-arc-length-model:
    - def:calculus-sequence-polar-coordinate-model
    - def:calculus-sequence-parametric-speed
  def:calculus-sequence-polar-conic-model:
    - def:calculus-sequence-polar-coordinate-model
  thm:calculus-sequence-parametric-and-polar-test:
    - def:calculus-sequence-parametric-curve
    - def:calculus-sequence-parametric-speed
    - def:calculus-sequence-parametric-acceleration-geometry
    - def:calculus-sequence-polar-coordinate-model
    - def:calculus-sequence-polar-area-model
    - def:calculus-sequence-polar-arc-length-model
    - def:calculus-sequence-polar-conic-model
exports:
  - def:calculus-sequence-parametric-and-polar
  - def:calculus-sequence-parametric-curve
  - def:calculus-sequence-parametric-speed
  - def:calculus-sequence-parametric-acceleration-geometry
  - def:calculus-sequence-polar-coordinate-model
  - def:calculus-sequence-polar-area-model
  - def:calculus-sequence-polar-arc-length-model
  - def:calculus-sequence-polar-conic-model
  - thm:calculus-sequence-parametric-and-polar-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner do calculus with parametric and polar curves without
erasing the representation that makes the curve understandable?

## Learning Targets

- Interpret a parametric curve as motion or tracing, including direction,
  repeated points, and the role of the parameter interval.
- Compute parametric slope, second derivative behavior, speed, and arc length
  while tracking where $dx/dt$ or $dy/dt$ vanishes.
- Interpret polar coordinates, polar graph tracing, symmetry tests, polar
  slope, tangent behavior, and polar area bounds.
- Recognize common polar conic forms and avoid sign, interval, and
  double-tracing mistakes.

## Prerequisites

This chapter assumes derivative rules, definite integrals, inverse
trigonometric and trigonometric identities, curve sketching, and basic conic
vocabulary. The new habit is representational: a point may be described by
$(x(t),y(t))$ or by $(r,\theta)$, and calculus must respect that description
before converting to Cartesian form.

## Objections

One objection says that every parametric or polar curve can be converted to an
$x$-$y$ equation, so the chapter should be ordinary Cartesian calculus with an
extra algebra step. A second objection says that polar formulas are mostly
mnemonics, so tracing direction, angle intervals, and repeated points are
secondary details.

## On The Contrary

Parametric and polar representations carry information that a Cartesian
equation may hide: order of tracing, speed, orientation, radial sign, and the
amount of curve swept out.

## Main Answer

> [!def] Parametric And Polar {#def:calculus-sequence-parametric-and-polar}
> Parametric and polar calculus studies curves given by a non-Cartesian
> representation. The calculation must preserve the representation's data:
> parameter or angle interval, tracing direction, velocity or radial change,
> and the possibility that the same point is reached more than once.

The central rule is simple: do not simplify away the variable that describes
the curve unless the question only asks for the set of points. A Cartesian
equation such as $x^2+y^2=1$ gives a circle. The parametric curve
$(x(t),y(t))=(\cos t,\sin t)$ on $0\le t\le 2\pi$ gives a once-around
counterclockwise tracing of that circle at constant speed. The set is the same;
the calculus data are not.

| Representation | Local data to preserve | Typical calculus question |
|----------------|------------------------|---------------------------|
| $x=x(t), y=y(t)$ | interval for $t$, velocity, speed, direction | slope, tangent, arc length, motion |
| $r=f(\theta)$ | angle interval, radial sign, symmetry, repeats | area, tangent, curve interpretation |
| polar conic | focus, eccentricity, directrix orientation | classify shape and locate vertices |

## Parametric Curves

> [!def] Parametric Curve {#def:calculus-sequence-parametric-curve}
> A parametric curve is a map $t\mapsto (x(t),y(t))$ on a stated interval.
> The parameter $t$ orders the tracing. Its derivative data are
> $\frac{dx}{dt}$ and $\frac{dy}{dt}$, not a single derivative with respect to
> $x$ until division by $\frac{dx}{dt}$ is justified.

When $dx/dt\ne0$, the slope of the tangent is

$$
\frac{dy}{dx}=\frac{dy/dt}{dx/dt}.
$$

This formula is not a cancellation trick. It is the chain rule:
$dy/dt=(dy/dx)(dx/dt)$. If $dx/dt=0$ and $dy/dt\ne0$, the tangent is vertical.
If both derivatives vanish, the usual slope formula is silent; the point may be
a cusp, a pause, or a place where higher-order terms decide the tangent.

For concavity, differentiate the slope with respect to $x$, not directly with
respect to $t$:

$$
\frac{d^2y}{dx^2}=
\frac{\frac{d}{dt}\left(\frac{dy}{dx}\right)}{dx/dt},
\qquad dx/dt\ne0.
$$

> [!example] Parametric Slope And Speed {#ex:parametric-polar-parametric-slope-speed}
> **Problem.** For $x=t^2-1$ and $y=t^3-3t$ at $t=1$, find the tangent slope
> and speed.
> **Setup.** The derivatives are $dx/dt=2t$ and $dy/dt=3t^2-3$.
> **Steps.**
> 1. At $t=1$, $dx/dt=2$ and $dy/dt=0$.
> 2. Since $dx/dt\ne0$, the slope is $(dy/dt)/(dx/dt)=0$.
> 3. The speed is $\sqrt{(dx/dt)^2+(dy/dt)^2}=2$.
> **Answer.** The tangent is horizontal at the point $(0,-2)$, and the point is
> moving with speed $2$.
> **Check.** The slope calculation uses the parameter derivative only after
> checking $dx/dt\ne0$.

> [!def] Parametric Speed And Arc Length {#def:calculus-sequence-parametric-speed}
> The speed of a differentiable parametric curve is
> $\sqrt{(dx/dt)^2+(dy/dt)^2}$. Its arc length on $a\le t\le b$ is
> $L=\int_a^b\sqrt{(dx/dt)^2+(dy/dt)^2}\,dt$, provided the integral is finite.

The square root comes from the small displacement
$(dx,dy)\approx (x'(t),y'(t))\,dt$. Arc length adds lengths of small motion
steps, not signed horizontal or vertical changes. A curve that stops briefly
can still have a well-defined length, but a curve traced twice counts the
length twice unless the question asks for geometric length of the image.

> [!def] Parametric Acceleration And Curve Geometry {#def:calculus-sequence-parametric-acceleration-geometry}
> For a motion curve $\mathbf r(t)=\langle x(t),y(t)\rangle$, velocity is
> $\mathbf v(t)=\mathbf r'(t)$ and acceleration is
> $\mathbf a(t)=\mathbf r''(t)$. The tangent direction comes from velocity
> when $\mathbf v(t)\ne\mathbf0$. Curvature measures how quickly the unit
> tangent changes per unit arclength.

Velocity points along the instantaneous tracing direction. Acceleration does
not have to point along the curve; it measures how velocity changes. In first
calculus work, this distinction is enough for most curve-geometry questions:
speed gives how fast the curve is traced, velocity gives tangent direction,
and acceleration detects turning or speed change. When a plane parametric
curve has nonzero velocity, one common curvature check is

$$
\kappa(t)=\frac{|x'(t)y''(t)-y'(t)x''(t)|}
{\left((x'(t))^2+(y'(t))^2\right)^{3/2}}.
$$

This formula is a bridge, not a replacement for the representation checks
above. It should be used only after the parameter interval and tangent
behavior are clear.

> [!example] Velocity, Acceleration, And Curvature Bridge {#ex:parametric-polar-velocity-acceleration-curvature}
> **Problem.** For $\mathbf r(t)=\langle t,t^2\rangle$ at $t=1$, find the
> velocity, acceleration, speed, and curvature.
> **Setup.** Differentiate the vector-valued function component by component.
> **Steps.**
> 1. $\mathbf v(t)=\langle1,2t\rangle$, so $\mathbf v(1)=\langle1,2\rangle$.
> 2. $\mathbf a(t)=\langle0,2\rangle$, so $\mathbf a(1)=\langle0,2\rangle$.
> 3. Speed at $t=1$ is $\sqrt{1^2+2^2}=\sqrt5$.
> 4. Curvature is
> $\kappa(1)=|1\cdot2-(2)(0)|/(1+4)^{3/2}=2/(5\sqrt5)$.
> **Answer.** The tangent points in direction $\langle1,2\rangle$, speed is
> $\sqrt5$, acceleration is upward, and curvature is $2/(5\sqrt5)$.
> **Check.** The tangent is read from velocity, while acceleration records
> change in velocity; they answer different geometry questions.

> [!example] Parametric Arc Length Evaluation {#ex:parametric-polar-arc-length-evaluation}
> **Problem.** Find the length of $\mathbf r(t)=\langle3t,4t\rangle$ for
> $0\le t\le2$.
> **Setup.** Use speed before integrating length.
> **Steps.**
> 1. $\mathbf r'(t)=\langle3,4\rangle$.
> 2. Speed is $\sqrt{3^2+4^2}=5$.
> 3. Length is $\int_0^2 5\,dt=10$.
> **Answer.** The curve segment has length $10$.
> **Check.** The image is the straight segment from $(0,0)$ to $(6,8)$, whose
> distance is also $\sqrt{6^2+8^2}=10$.

## Polar Coordinates

> [!def] Polar Coordinate Model {#def:calculus-sequence-polar-coordinate-model}
> A polar description gives points by $x=r\cos\theta$ and $y=r\sin\theta$.
> The angle $\theta$ gives direction from the pole, while $r$ gives signed
> radial distance. A negative $r$ places the point in the opposite direction
> from the displayed angle.

Polar graphing begins with an angle interval. Symmetry tests help sketching,
but they are not substitutes for interval control:

- If replacing $\theta$ by $-\theta$ leaves the equation unchanged, expect
  symmetry about the polar axis.
- If replacing $\theta$ by $\pi-\theta$ leaves it unchanged, expect symmetry
  about the vertical line through the pole.
- If replacing $r$ by $-r$ or $\theta$ by $\theta+\pi$ leaves it unchanged,
  expect symmetry about the pole.

These tests can fail to detect symmetry, and they can also suggest symmetry
that still needs interval verification. The safer graphing routine is to make a
small table of angles, mark zeros of $r$, note where $r$ is negative, and track
the direction of tracing.

For a polar curve $r=f(\theta)$, the Cartesian parameterization is

$$
x(\theta)=r(\theta)\cos\theta,\qquad
y(\theta)=r(\theta)\sin\theta.
$$

Thus polar slope is another parametric slope:

$$
\frac{dy}{dx}
=
\frac{r'(\theta)\sin\theta+r(\theta)\cos\theta}
{r'(\theta)\cos\theta-r(\theta)\sin\theta},
$$

when the denominator is not zero. A horizontal tangent occurs when the numerator
is zero and the denominator is nonzero. A vertical tangent occurs when the
denominator is zero and the numerator is nonzero. If both vanish, inspect the
local tracing; many polar curves pass through the pole with a tangent direction
set by the angle of approach.

> [!example] Polar Slope And Tangent Behavior {#ex:parametric-polar-slope-tangent}
> **Problem.** For $r=2\cos\theta$, find the slope at $\theta=\pi/4$ and
> identify the curve.
> **Setup.** Here $r'= -2\sin\theta$. The equation is also
> $r^2=2r\cos\theta$, so $x^2+y^2=2x$, a circle centered at $(1,0)$.
> **Steps.**
> 1. At $\theta=\pi/4$, $r=\sqrt2$ and $r'=-\sqrt2$.
> 2. The numerator is $r'\sin\theta+r\cos\theta=-1+1=0$.
> 3. The denominator is $r'\cos\theta-r\sin\theta=-1-1=-2$.
> **Answer.** The tangent slope is $0$, so the tangent is horizontal.
> **Check.** The Cartesian circle confirms the point is the top of the circle,
> but the slope was obtained from the polar representation.

> [!def] Polar Arc Length Model {#def:calculus-sequence-polar-arc-length-model}
> A polar curve $r=f(\theta)$ has arclength
> $L=\int_\alpha^\beta\sqrt{r(\theta)^2+(r'(\theta))^2}\,d\theta$ on an
> interval that traces the intended curve once.

This is the parametric arclength formula applied to
$x=r\cos\theta$ and $y=r\sin\theta$. The derivative terms combine to
$r^2+(r')^2$ after cancellation. The same warning remains: if the angle
interval traces a loop twice, the integral counts twice.

> [!example] Polar Arc Length {#ex:parametric-polar-polar-arc-length}
> **Problem.** Set up and evaluate the arclength of $r=2$ from
> $0\le\theta\le\pi/2$.
> **Setup.** Here $r'=0$, so the polar speed factor is
> $\sqrt{r^2+(r')^2}=2$.
> **Steps.**
> 1. Use $L=\int_0^{\pi/2}\sqrt{2^2+0^2}\,d\theta$.
> 2. This becomes $\int_0^{\pi/2}2\,d\theta$.
> 3. The value is $\pi$.
> **Answer.** The quarter-circle has arclength $\pi$.
> **Check.** A circle of radius $2$ has circumference $4\pi$, so one quarter
> has length $\pi$.

## Polar Area

> [!def] Polar Area Model {#def:calculus-sequence-polar-area-model}
> The area swept by $r=f(\theta)$ from $\alpha$ to $\beta$ is
> $A=\frac12\int_\alpha^\beta r(\theta)^2\,d\theta$, provided the interval
> traces the intended region once.

The factor $\frac12r^2$ is the area of a thin sector of angle $d\theta$. Because
$r^2$ is nonnegative, the integral can add area even while $r$ is negative.
That is useful only when the angle interval matches the intended sweep. The
main polar-area errors are using too long an interval, failing to find
intersection angles, and forgetting that two different angles may name the same
point.

> [!example] One Loop Area {#ex:parametric-polar-one-loop-area}
> **Problem.** Find the area of one loop of $r=2\sin(2\theta)$.
> **Setup.** One loop is traced while $r\ge0$ between consecutive zeros:
> $0\le\theta\le\pi/2$.
> **Steps.**
> 1. Use the polar area formula on one loop only.
> 2. Write $A=\frac12\int_0^{\pi/2}4\sin^2(2\theta)\,d\theta$.
> 3. Since $\sin^2(2\theta)=\frac12(1-\cos4\theta)$, the area is $2\int_0^{\pi/2}\sin^2(2\theta)\,d\theta=\pi/2$.
> **Answer.** One loop has area $\pi/2$.
> **Check.** Integrating over $0\le\theta\le2\pi$ would count all four loops,
> not one loop.

## Polar Conics

> [!def] Polar Conic Model {#def:calculus-sequence-polar-conic-model}
> A polar conic with focus at the pole has a form such as
> $r=\frac{ed}{1\pm e\cos\theta}$ or
> $r=\frac{ed}{1\pm e\sin\theta}$, where $e$ is eccentricity and $d$ is the
> distance from the focus to the directrix. The cosine or sine term indicates
> the directrix orientation.

The classification is set by eccentricity: $0<e<1$ gives an ellipse, $e=1$ a
parabola, and $e>1$ a hyperbola. The denominator controls which direction the
nearest vertex faces. Before classifying, put the equation in standard form
without accidentally changing signs; for instance,
$r=\frac{6}{2+\cos\theta}=\frac{3}{1+\frac12\cos\theta}$ has
$e=\frac12$, so it is an ellipse.

Conic work in polar form has two common pitfalls. First, a learner may treat
$r$ as always positive and lose points reached with negative radius. Second,
the learner may multiply by $r$ and convert to Cartesian form, then forget the
original angle interval or focus-directrix meaning. Conversion is allowed, but
it is not allowed to discard the information the problem asked about.

## Representation Test

> [!thm] Parametric And Polar Test {#thm:calculus-sequence-parametric-and-polar-test}
> A solution involving a parametric or polar curve is complete when it states
> the representation and interval, computes derivatives or integrals in the
> representation's own variable, handles zero denominators and repeated
> tracing, and checks the result against the intended geometric question.
> [!proof]
> The representation and interval determine which part of the curve is being
> traced and how often. Derivatives in the representation's variable preserve
> the curve's local motion before slope is interpreted. Integral bounds decide
> what area or length is counted. Zero denominators, negative radii, and
> repeated points are exactly the cases where blind Cartesian conversion changes
> the problem. Therefore the stated checks are necessary for a complete answer.

Use this checklist before accepting a final result.

1. **Interval check.** Is the stated $t$ or $\theta$ interval exactly the part
   of the curve requested?
2. **Tracing check.** Is the curve traced once, multiple times, or with a
   reversal caused by negative radius or repeated parameter values?
3. **Derivative check.** Were $dx/dt$, $dy/dt$, or the polar numerator and
   denominator examined before declaring a tangent?
4. **Integral check.** Do arc length and area bounds match the intended curve
   segment or polar region?
5. **Interpretation check.** Does the answer describe motion, slope, area, or
   conic geometry rather than only an algebraic equation?

## Practice Directions

- For parametric problems, write $dx/dt$, $dy/dt$, speed, and the parameter
  interval before eliminating the parameter.
- For polar graphing, make a short angle table and mark zeros of $r$ before
  applying a formula.
- For polar area, identify the first interval that traces the requested region
  once.
- For polar conics, classify by eccentricity and record the directrix
  orientation before converting to Cartesian form.

## Replies

To the first objection: conversion can be useful, but it preserves only the set
of points unless the parameter or angle data are also carried along. Slope,
speed, length, and swept area depend on that data.

To the second objection: polar formulas are compressed geometric statements.
They become reliable only when the learner controls the angle interval,
negative radius convention, and possible double tracing.

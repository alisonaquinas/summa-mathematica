---
title: Vector Fields
status: tested
sources:
  - calculus-sequence-repo-derived §15
kg_deps:
  def:calculus-sequence-vector-fields:
    - def:calculus-sequence-vector-field
  def:calculus-sequence-vector-field:
    - def:calculus-sequence-parametric-curve
    - def:calculus-sequence-gradient
  def:calculus-sequence-vector-field-pattern:
    - def:calculus-sequence-vector-field
  def:calculus-sequence-flow-line:
    - def:calculus-sequence-vector-field
  def:calculus-sequence-gradient-field:
    - def:calculus-sequence-gradient
    - def:calculus-sequence-vector-field
  def:calculus-sequence-conservative-field:
    - def:calculus-sequence-gradient-field
  def:calculus-sequence-vector-field-region-test:
    - def:calculus-sequence-conservative-field
  def:calculus-sequence-divergence:
    - def:calculus-sequence-vector-field
  def:calculus-sequence-curl:
    - def:calculus-sequence-vector-field
  thm:calculus-sequence-vector-fields-test:
    - def:calculus-sequence-flow-line
    - def:calculus-sequence-conservative-field
    - def:calculus-sequence-vector-field-region-test
    - def:calculus-sequence-divergence
    - def:calculus-sequence-curl
exports:
  - def:calculus-sequence-vector-fields
  - def:calculus-sequence-vector-field
  - def:calculus-sequence-vector-field-pattern
  - def:calculus-sequence-flow-line
  - def:calculus-sequence-gradient-field
  - def:calculus-sequence-conservative-field
  - def:calculus-sequence-vector-field-region-test
  - def:calculus-sequence-divergence
  - def:calculus-sequence-curl
  - thm:calculus-sequence-vector-fields-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner read a vector field as a function, a motion rule, and a
local source or rotation measurement?

## Objections

One objection says that a vector field is only a picture of arrows, so its
main purpose is visual. Another says that conservative fields are merely a
shortcut for line integrals. Another says that divergence and curl are
formulas whose meaning can be postponed until the integral theorems.

## On The Contrary

A vector field assigns a vector to each input point. Its arrows, flows,
potentials, divergence, and curl are different tests of that one assignment.

## Main Answer

> [!def] Vector field {#def:calculus-sequence-vector-field}
> A vector field is a function whose input is a point in a region of space and
> whose output is a vector based at that point.

> [!def] Vector fields {#def:calculus-sequence-vector-fields}
> Vector fields are studied as point-to-vector functions together with their
> flow, potential, divergence, and curl behavior.

In the plane a vector field often has the form
`F(x,y)=<P(x,y),Q(x,y)>`. In space it often has the form
`F(x,y,z)=<P(x,y,z),Q(x,y,z),R(x,y,z)>`. The input point says where the arrow
is attached. The output vector says the local direction and size of the
quantity being modeled.

This distinction matters. A scalar function such as temperature assigns one
number to each point. A vector field such as wind velocity assigns a direction
and a magnitude to each point. The graph of a scalar function is usually a
surface or level set; the display of a vector field is a sample of arrows.

> [!def] Vector Field Pattern {#def:calculus-sequence-vector-field-pattern}
> A vector-field pattern is a qualitative reading of sampled arrows:
> direction, relative magnitude, source or sink behavior, rotation, and any
> region where the field is undefined.

Use a small table before relying on a picture. The table is not decoration; it
forces the same checks a sketch should show.

| Field | Arrow pattern | Divergence | Plane curl | Region warning |
|---|---|---:|---:|---|
| `F=<x,y>` | outward radial, larger far away | `2` | `0` | none |
| `F=<-x,-y>` | inward radial sink | `-2` | `0` | none |
| `F=<-y,x>` | counterclockwise rotation | `0` | `2` | none |
| `F=<x,-y>` | stretch right or left, squeeze down or up | `0` | `0` | not a rotation field |
| `F=<-y/(x^2+y^2),x/(x^2+y^2)>` | circulates around origin | `0` away from origin | `0` away from origin | origin removed |

> [!def] Flow line {#def:calculus-sequence-flow-line}
> A flow line of a vector field is a path `r(t)` whose velocity is the field
> value at its current point: `r'(t)=F(r(t))`.

Flow interpretation reads the vector field as a motion rule. If
`F(x,y)=<1,0>`, every flow line moves horizontally at unit speed. If
`F(x,y)=<x,y>`, a point away from the origin moves outward faster as its
distance from the origin grows. A field sketch should therefore preserve two
features: direction and relative magnitude.

> [!example] Flow-Line Setup {#ex:flow-line-setup}
> **Problem.** Find flow lines for `F(x,y)=<1,y>`.
> **Setup.** A flow line `r(t)=<x(t),y(t)>` must satisfy
> `x'(t)=1` and `y'(t)=y(t)`.
> **Steps.**
> 1. Integrate `x'(t)=1` to get `x=t+C_1`.
> 2. Solve `y'(t)=y(t)` to get `y=C_2e^t`.
> 3. Since `t=x-C_1`, the path relation is `y=Ke^x` for a constant `K`.
> **Answer.** Flow lines are exponential curves `y=Ke^x`, traced to the right
> as time increases.
> **Check.** The vertical velocity grows in proportion to the current height,
> while horizontal velocity stays constant.

> [!def] Gradient field {#def:calculus-sequence-gradient-field}
> A gradient field is a vector field of the form `grad f` for some scalar
> potential function `f`.

For `f(x,y)=x^2+y^2`, the gradient field is `grad f=<2x,2y>`. The arrows are
normal to the level curves of `f` and point toward increasing values of `f`.
This connects vector fields back to partial derivatives: the vector field is
not an extra drawing, but a derivative object produced by a scalar function.

> [!def] Conservative field {#def:calculus-sequence-conservative-field}
> A conservative vector field is a field that is the gradient of a potential
> function on the region under discussion.

If `F=grad f`, then line integrals of `F` depend only on the endpoints, not on
the path. In a simply connected plane region, a continuously differentiable
field `F=<P,Q>` is conservative when `P_y=Q_x`. The region condition is part
of the claim; a curl-free-looking calculation can fail to prove
conservativeness on a region with a hole.

> [!def] Vector Field Region Test {#def:calculus-sequence-vector-field-region-test}
> A conservative-field test must state the region. Local equality
> `P_y=Q_x` on a region with a hole does not by itself prove a global
> potential or path independence.

> [!example] Curl-Free But Not Conservative On A Punctured Region {#ex:punctured-plane-circulation}
> **Problem.** Let
> `F(x,y)=<-y/(x^2+y^2), x/(x^2+y^2)>` on the punctured plane
> `R^2\{(0,0)}`. Explain why local curl tests do not prove a potential.
> **Setup.** The field is undefined at the origin, so the region has a hole.
> **Steps.**
> 1. Away from the origin, direct differentiation gives `Q_x-P_y=0`.
> 2. On the unit circle `r(t)=<cos t,sin t>`, `0<=t<=2pi`, the field equals
>    `<-sin t,cos t>`.
> 3. Also `r'(t)=<-sin t,cos t>`, so `F dot r'(t)=1`.
> 4. The circulation is `int_0^(2pi) 1 dt=2pi`, not zero.
> **Answer.** The field is locally curl-free away from the origin but is not
> conservative on the punctured plane.
> **Check.** Nonzero circulation around a closed curve rules out
> path-independence on that region.

> [!def] Divergence {#def:calculus-sequence-divergence}
> The divergence of `F=<P,Q,R>` is the scalar
> `div F=P_x+Q_y+R_z`.

Divergence measures local spreading. Positive divergence means the field acts
locally like a source, negative divergence like a sink, and zero divergence
like no net local expansion or compression. In the plane use
`div <P,Q>=P_x+Q_y`.

> [!def] Curl {#def:calculus-sequence-curl}
> The curl of a three-dimensional field `F=<P,Q,R>` is
> `curl F=<R_y-Q_z, P_z-R_x, Q_x-P_y>`.

Curl measures local rotation. For a plane field `F=<P,Q>`, the scalar
`Q_x-P_y` is the vertical component of the three-dimensional curl after
viewing the plane field as `<P,Q,0>`. Positive plane curl indicates
counterclockwise local rotation; negative plane curl indicates clockwise local
rotation.

These definitions prepare the later integral theorems. Conservative fields
lead to the fundamental theorem for line integrals. Divergence is the local
quantity accumulated in flux theorems. Curl is the local quantity accumulated
in circulation theorems.

> [!thm] Vector fields test {#thm:calculus-sequence-vector-fields-test}
> A vector-field solution is complete when it identifies the field as a
> point-to-vector function, states the region, distinguishes flow, gradient,
> divergence, and curl claims, checks the needed differentiability and region
> hypotheses, and interprets the answer in the model.
> [!proof]
> The point-to-vector function fixes the object being studied. The region
> controls whether potential and path-independence statements are valid.
> Flow, gradient, divergence, and curl ask different questions about the same
> field, so the requested measurement must be named before a formula is used.
> Differentiability hypotheses justify the partial derivatives. The final
> interpretation prevents a formal answer from being detached from direction,
> source, sink, rotation, or modeling meaning.

> [!example] Flow and source behavior {#ex:radial-field-flow}
> **Problem.** Interpret `F(x,y)=<x,y>` as a vector field.
> **Setup.** Read the field first as a point-to-vector function, then compute
> divergence and curl.
> **Steps.**
> 1. At `(x,y)`, the arrow points directly away from the origin.
> 2. The magnitude is `sqrt(x^2+y^2)`, so arrows grow farther from the origin.
> 3. `div F = partial_x x + partial_y y = 2`.
> 4. The plane curl is `Q_x-P_y = partial_x y - partial_y x = 0`.
> **Answer.** The field is an outward radial flow with a uniform positive
> source measurement and no local rotation.
> **Check.** Direction, magnitude, divergence, and curl all agree with the
> outward-source interpretation.

> [!example] Conservative field and potential {#ex:conservative-potential}
> **Problem.** Decide whether `F(x,y)=<2xy,x^2+3y^2>` is conservative on the
> plane, and find a potential if it is.
> **Setup.** Compare cross partials, then integrate one component.
> **Steps.**
> 1. Here `P=2xy` and `Q=x^2+3y^2`.
> 2. `P_y=2x` and `Q_x=2x`, so the plane test passes on the whole plane.
> 3. Integrate `f_x=2xy` with respect to `x`: `f=x^2y+g(y)`.
> 4. Then `f_y=x^2+g'(y)` must equal `x^2+3y^2`, so `g'(y)=3y^2`.
> 5. Thus `g(y)=y^3+C`.
> **Answer.** A potential is `f(x,y)=x^2y+y^3`.
> **Check.** `grad f=<2xy,x^2+3y^2>`, matching the field.

> [!example] Field modeling choice {#ex:wind-field-model}
> **Problem.** A simple wind model near a flat sensor is
> `W(x,y)=<4-y,1+x>`. Interpret the constant, shear, and rotation features.
> **Setup.** Separate base motion from position-dependent change.
> **Steps.**
> 1. The constant part `<4,1>` gives a steady northeast drift.
> 2. The term `<-y,x>` turns arrows counterclockwise around the origin.
> 3. `div W = partial_x(4-y)+partial_y(1+x)=0`.
> 4. Plane curl is `partial_x(1+x)-partial_y(4-y)=1-(-1)=2`.
> **Answer.** The model has no local source or sink, but it has positive local
> rotation superimposed on steady drift.
> **Check.** The divergence and curl support the physical interpretation.

> [!example] Divergence And Curl Contrast {#ex:divergence-curl-contrast}
> **Problem.** Compare `F=<x,y>` and `G=<-y,x>` at the level of source and
> rotation.
> **Setup.** Compute `div` and plane curl for each field, then interpret.
> **Steps.**
> 1. For `F`, `div F=1+1=2` and curl is `0-0=0`.
> 2. For `G`, `div G=0+0=0` and curl is `1-(-1)=2`.
> 3. `F` spreads outward without local rotation; `G` rotates without local
>    source or sink.
> **Answer.** Equal-looking arrow magnitudes can mean different local
> behavior: source for `F`, circulation for `G`.
> **Check.** The computations match the table: radial outward fields and
> rotational fields have different local measurements.

## Practice

1. For `F(x,y)=<y,-x>`, sketch representative arrows and describe the local
   rotation.
2. For `F(x,y)=<3x^2y,x^3+2y>`, test whether the field is conservative and
   find a potential when possible.
3. Compute divergence and plane curl for `F(x,y)=<x-y,x+y>`, then interpret
   the result as source, sink, rotation, or neither.
4. Write the flow equation for `F(x,y)=<1,y>` and describe what it says about
   horizontal and vertical motion.
5. Build a vector-field model for water moving rightward while draining toward
   the origin. State which term models drift and which term models sink
   behavior.
6. Diagnose the error in this claim: "Since `P_y=Q_x`, the field is
   conservative on every region." Explain which region condition is missing.

## Replies

To the first objection: field pictures are useful only because each arrow is a
sample of a point-to-vector function. To the second: conservative fields are
not just a line-integral shortcut; they identify when a vector field comes
from a scalar potential. To the third: divergence and curl should be
interpreted before the later theorems, because the theorems accumulate these
local source and rotation measurements over regions and boundaries.

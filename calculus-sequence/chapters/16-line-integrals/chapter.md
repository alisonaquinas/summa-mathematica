---
title: Line Integrals
status: tested
sources:
  - calculus-sequence-repo-derived §16
kg_deps:
  def:calculus-sequence-line-integrals:
    - def:calculus-sequence-line-integral-scalar
    - def:calculus-sequence-line-integral-vector
  def:calculus-sequence-line-integral-scalar:
    - def:calculus-sequence-parametric-curve
  def:calculus-sequence-line-integral-vector:
    - def:calculus-sequence-vector-field
  def:calculus-sequence-conservative-field:
    - def:calculus-sequence-line-integral-vector
  thm:calculus-sequence-fundamental-theorem-line-integrals:
    - def:calculus-sequence-conservative-field
  thm:calculus-sequence-line-integrals-test:
    - def:calculus-sequence-line-integrals
exports:
  - def:calculus-sequence-line-integrals
  - def:calculus-sequence-line-integral-scalar
  - def:calculus-sequence-line-integral-vector
  - def:calculus-sequence-conservative-field
  - thm:calculus-sequence-fundamental-theorem-line-integrals
  - thm:calculus-sequence-line-integrals-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does an integral accumulate a quantity along a curve?

## Objections

One objection says that a line integral is just an ordinary integral with a
parameter substituted. Another says that orientation is a notational detail.
Another says that conservative-field tests are shortcuts rather than structural
claims about path independence.

## On The Contrary

A line integral is determined by the curve, the quantity being accumulated,
and whether direction matters.

## Main Answer

> [!def] Scalar line integral {#def:calculus-sequence-line-integral-scalar}
> A scalar line integral accumulates a scalar function along a curve, weighting
> the function by arclength.

> [!def] Line integrals {#def:calculus-sequence-line-integrals}
> Line integrals accumulate scalar quantities or vector-field tangential
> components along parametrized curves.

If a smooth curve is parametrized by `r(t)` for `a <= t <= b`, then

`int_C f ds = int_a^b f(r(t)) |r'(t)| dt`.

The factor `|r'(t)|` converts parameter change into distance along the curve.
This is why a scalar line integral does not change when the same curve is
traversed by another increasing parametrization. It measures weighted length,
mass of a wire, or cost along a path.

> [!def] Vector line integral {#def:calculus-sequence-line-integral-vector}
> A vector line integral accumulates the tangential component of a vector field
> along an oriented curve.

For a vector field `F` and an oriented parametrized curve `r(t)`,

`int_C F dot dr = int_a^b F(r(t)) dot r'(t) dt`.

Here orientation matters. Reversing the path changes `r'(t)` to the opposite
direction and changes the sign of the integral. In physical language this
integral computes work: only the component of the force in the direction of
motion contributes.

> [!def] Conservative field {#def:calculus-sequence-conservative-field}
> A vector field is conservative on a region when it is the gradient of a
> potential function on that region.

If `F = grad phi`, then the vector line integral of `F` depends only on the
endpoints of the curve. This is path independence. The condition is stronger
than a single equality of mixed partials at a point; the field and region must
support a potential on the whole domain being used.

### Choosing The Integral

| Task | Integral | Parameter factor | Orientation |
|------|----------|------------------|-------------|
| Weighted length or wire mass | `int_C f ds` | speed factor | no sign change under reversal |
| Work by a field | `int_C F dot dr` | `r'(t)` | sign changes under reversal |
| Circulation along a closed curve | `oint_C F dot dr` | tangent direction | orientation controls sign |
| Endpoint potential change | `int_C grad phi dot dr` | tangent direction | equals `phi(end)-phi(start)` |

Green's theorem is the first bridge from line integrals to region integrals.
For a positively oriented, simple, closed plane curve `C` bounding a region
`D`, it converts circulation into a double integral:

`oint_C P dx + Q dy = int_int_D (Q_x - P_y) dA`.

Use it when a closed curve and a planar region are both clear. Do not use it
for an open path, a nonplanar curve, or a field with singularities inside the
region unless the hypotheses have been repaired.

> [!thm] Fundamental theorem for line integrals {#thm:calculus-sequence-fundamental-theorem-line-integrals}
> If `F = grad phi` on a region containing a smooth oriented curve from `A` to
> `B`, then `int_C F dot dr = phi(B)-phi(A)`.
> [!proof]
> Write the curve as `r(t)`, with `r(a)=A` and `r(b)=B`. Since
> `F(r(t)) = grad phi(r(t))`, the chain rule gives
> `grad phi(r(t)) dot r'(t) = d/dt phi(r(t))`. Therefore the line integral is
> `int_a^b d/dt phi(r(t)) dt = phi(r(b))-phi(r(a))`.

> [!thm] Line integrals test {#thm:calculus-sequence-line-integrals-test}
> A line-integral setup is complete when it states the curve, parametrization,
> scalar or vector integrand, differential, interval, and orientation when
> orientation affects the answer.
> [!proof]
> These data determine the object being integrated, the geometric factor, and
> the sign convention. Omitting one of them changes the problem or leaves the
> integral ambiguous.

> [!example] Work along a curve {#ex:line-integral-work}
> **Problem.** Let `F(x,y)=<y,x>` and let `C` be `r(t)=<t,t^2>` for
> `0 <= t <= 1`. Compute `int_C F dot dr`.
>
> **Setup.** Use the vector line integral because a vector field is being
> paired with an oriented path.
>
> **Steps.**
>
> 1. `r'(t)=<1,2t>`.
> 2. `F(r(t))=<t^2,t>`.
> 3. `F(r(t)) dot r'(t)=t^2+2t^2=3t^2`.
> 4. `int_0^1 3t^2 dt = 1`.
>
> **Answer.** The work along the oriented curve is `1`.
>
> **Check.** The answer used `r'(t)`, not `|r'(t)|`, because work is oriented.

> [!example] Weighted length {#ex:line-integral-scalar}
> **Problem.** Let `f(x,y)=x+y` on the line segment `r(t)=<t,2t>`,
> `0 <= t <= 1`. Compute `int_C f ds`.
>
> **Setup.** This is a scalar line integral, so include the speed.
>
> **Steps.**
>
> 1. `f(r(t))=3t`.
> 2. `r'(t)=<1,2>`, so `|r'(t)|=sqrt(5)`.
> 3. `int_0^1 3t sqrt(5) dt = 3sqrt(5)/2`.
>
> **Answer.** The weighted length is `3sqrt(5)/2`.
>
> **Check.** Reversing the parametrization would not change this scalar line
> integral.

> [!example] Potential function endpoint shortcut {#ex:line-integral-potential-endpoints}
> **Problem.** Compute `int_C F dot dr` from `(0,0)` to `(1,2)` for
> `F(x,y)=<2x+y,x+2y>`.
>
> **Setup.** Check whether `F` is a gradient field.
>
> **Steps.**
>
> 1. Need `phi_x=2x+y`, so `phi=x^2+xy+h(y)`.
> 2. Then `phi_y=x+h'(y)` must equal `x+2y`, so `h'(y)=2y`.
> 3. A potential is `phi=x^2+xy+y^2`.
> 4. The endpoint value is `phi(1,2)-phi(0,0)=1+2+4=7`.
>
> **Answer.** Every path in the domain gives work `7`.
>
> **Check.** The shortcut used a potential on all of `R^2`, not only a mixed
> partial equality at one point.

> [!example] Closed circulation by direct parametrization {#ex:line-integral-closed-circulation}
> **Problem.** Compute the counterclockwise circulation of
> `F(x,y)=<-y,x>` around the unit circle.
>
> **Setup.** Parametrize `r(t)=<cos t,sin t>`, `0<=t<=2pi`.
>
> **Steps.**
>
> 1. `r'(t)=<-sin t,cos t>`.
> 2. `F(r(t))=<-sin t,cos t>`.
> 3. The dot product is `1`.
> 4. The integral is `int_0^(2pi) 1 dt = 2pi`.
>
> **Answer.** The counterclockwise circulation is `2pi`.
>
> **Check.** Reversing orientation would change the sign.

> [!example] Path dependence versus path independence {#ex:line-integral-path-comparison}
> **Problem.** For `F(x,y)=<y,0>`, compare work from `(0,0)` to `(1,1)` along
> the straight line and along the path right then up.
>
> **Setup.** A single endpoint pair may still give different work if the field
> is not conservative.
>
> **Steps.**
>
> 1. Straight line: `r(t)=<t,t>`, so `F(r)=<t,0>` and `r'=<1,1>`.
>    Work is `int_0^1 t dt=1/2`.
> 2. Right then up: on the first segment `y=0`, so work is `0`; on the second
>    segment `dr=<0,dy>`, so `<y,0> dot dr=0`.
> 3. The total work on the broken path is `0`.
>
> **Answer.** The field is path dependent on these paths.
>
> **Check.** Same endpoints but different values rule out a potential on the
> region.

> [!example] Green theorem routing {#ex:line-integral-green-theorem}
> **Problem.** Use Green's theorem to compute the counterclockwise circulation
> of `F=<P,Q>=<-y/2,x/2>` around a simple closed curve enclosing area `A`.
>
> **Setup.** The curve is closed, positively oriented, planar, and the field is
> smooth.
>
> **Steps.**
>
> 1. `Q_x=1/2` and `P_y=-1/2`.
> 2. Thus `Q_x-P_y=1`.
> 3. Green's theorem gives `oint_C P dx+Q dy = int_int_D 1 dA = A`.
>
> **Answer.** The circulation equals the enclosed area.
>
> **Check.** This theorem changed a boundary integral into a region integral
> only because the hypotheses were visible.

## Working Method

1. Decide whether the input is a scalar function or vector field.
2. Parametrize the curve and record the parameter interval.
3. For `ds`, multiply by speed `|r'(t)|`; for `dr`, dot with `r'(t)`.
4. Track orientation when the integral is vector-valued work or circulation.
5. Check whether a conservative-field theorem can replace path calculation.

## Common Failure Mode

The common error is using the scalar formula for a work integral or the work
formula for weighted length. The repair is to write `ds` or `dr` before
substitution. That symbol tells whether speed loses direction or tangent
velocity keeps it.

## Replies

To the first objection: parametrization is only the computational interface;
the curve and accumulated quantity define the integral. To the second:
orientation changes vector line integrals and cannot be treated as decoration.
To the third: conservative-field results are endpoint theorems, not merely
shortcuts for avoiding integration.

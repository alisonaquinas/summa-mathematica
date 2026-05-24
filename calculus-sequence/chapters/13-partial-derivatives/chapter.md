---
title: Partial Derivatives
status: tested
sources:
  - calculus-sequence-repo-derived §13
kg_deps:
  def:calculus-sequence-partial-derivatives:
    - def:calculus-sequence-derivative-at-a-point
  def:calculus-sequence-gradient:
    - def:calculus-sequence-partial-derivatives
  def:calculus-sequence-directional-derivative:
    - def:calculus-sequence-gradient
  def:calculus-sequence-tangent-plane:
    - def:calculus-sequence-partial-derivatives
  def:calculus-sequence-lagrange-multiplier:
    - def:calculus-sequence-gradient
  thm:calculus-sequence-partial-derivatives-test:
    - def:calculus-sequence-gradient
    - def:calculus-sequence-directional-derivative
    - def:calculus-sequence-tangent-plane
    - def:calculus-sequence-lagrange-multiplier
exports:
  - def:calculus-sequence-partial-derivatives
  - def:calculus-sequence-gradient
  - def:calculus-sequence-directional-derivative
  - def:calculus-sequence-tangent-plane
  - def:calculus-sequence-lagrange-multiplier
  - thm:calculus-sequence-partial-derivatives-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does one measure change when a function has several input directions?

## Objections

One objection says that a partial derivative is just an ordinary derivative
with extra letters, so no new interpretation is needed. Another says that the
gradient is only a convenient vector of partial derivatives. Another says that
tangent planes and constrained extrema are formulas to memorize.

## On The Contrary

For a function of several variables, a derivative claim must state the input
point, the direction or variable being varied, and the differentiability
condition that makes linear approximation legitimate.

## Main Answer

> [!def] Partial derivatives {#def:calculus-sequence-partial-derivatives}
> A partial derivative measures the rate of change of a multivariable function
> in one coordinate direction while the other coordinates are held fixed.

For `f(x,y)`, the derivative `f_x(a,b)` changes `x` near `(a,b)` while `y=b`
is held fixed. The derivative `f_y(a,b)` changes `y` while `x=a` is held fixed.
Both are local measurements at a point, not global properties of the surface.

Multivariable limits and continuity are stricter than checking a few paths.
If two paths to a point give different limiting values, the limit does not
exist. If all first partial derivatives exist and are continuous near the
point, the function is differentiable there. That `C^1` condition is a
practical sufficient test; it is not the definition of differentiability.

> [!def] Gradient {#def:calculus-sequence-gradient}
> The gradient of a scalar function is the vector of first partial derivatives.

For `f(x,y,z)`, `grad f = <f_x, f_y, f_z>`. The gradient points in the
direction of greatest increase when the function is differentiable, and it is
normal to level curves or level surfaces.

> [!def] Directional derivative {#def:calculus-sequence-directional-derivative}
> The directional derivative in a unit direction `u` is the rate of change of
> the function as the input moves from the point in direction `u`.

When `f` is differentiable, `D_u f(a) = grad f(a) dot u`. The direction vector
must be normalized; otherwise the dot product measures speed-scaled change
rather than change per unit distance.

> [!def] Tangent plane {#def:calculus-sequence-tangent-plane}
> The tangent plane to `z=f(x,y)` at `(a,b)` is the linear approximation
> `z = f(a,b) + f_x(a,b)(x-a) + f_y(a,b)(y-b)`.

This plane is the multivariable analogue of a tangent line. It is reliable near
the point when the function is differentiable there.

> [!def] Lagrange multiplier {#def:calculus-sequence-lagrange-multiplier}
> A Lagrange multiplier equation `grad f = lambda grad g` expresses a possible
> constrained extremum of `f` subject to `g = c`.

The equation says that, at an interior constrained extremum with regular
constraint, the objective gradient is normal to the constraint curve or surface.

> [!thm] Partial derivatives test {#thm:calculus-sequence-partial-derivatives-test}
> A multivariable derivative solution is complete when it states the evaluation
> point, distinguishes coordinate and directional change, normalizes direction
> vectors, checks differentiability assumptions for linearization, and records
> constraint hypotheses for extrema.
> [!proof]
> The evaluation point fixes the local surface behavior. Coordinate partials
> and directional derivatives answer different questions, so the varying
> direction must be named. The gradient formula for directional derivatives is
> per unit distance, requiring a unit vector. Tangent planes and Lagrange
> multiplier equations depend on differentiability or regularity hypotheses;
> writing those hypotheses prevents a formal calculation from being mistaken
> for a valid local model.

> [!example] Gradient and directional derivative {#ex:gradient-directional}
> **Problem.** Let `f(x,y)=x^2y+3y`. Find the directional derivative at
> `(2,1)` in the direction `<3,4>`.
> **Setup.** Compute the gradient and normalize the direction vector.
> **Steps.**
> 1. `f_x=2xy` and `f_y=x^2+3`.
> 2. At `(2,1)`, `grad f=<4,7>`.
> 3. The unit direction is `<3/5,4/5>`.
> 4. The directional derivative is `<4,7> dot <3/5,4/5> = 40/5 = 8`.
> **Answer.** The function changes at rate `8` per unit distance in that
> direction.
> **Check.** The direction vector was normalized before taking the dot product.

> [!example] Tangent plane setup {#ex:tangent-plane}
> **Problem.** Find the tangent plane to `z=x^2+xy` at `(1,2)`.
> **Setup.** Evaluate the function and first partials at the point.
> **Steps.**
> 1. `f(1,2)=3`.
> 2. `f_x=2x+y`, so `f_x(1,2)=4`.
> 3. `f_y=x`, so `f_y(1,2)=1`.
> **Answer.** The tangent plane is `z=3+4(x-1)+(y-2)`.
> **Check.** The plane uses data at `(1,2)`, not variable partials left
> unevaluated.

> [!example] Multivariable limit path test {#ex:multivariable-limit-path-test}
> **Problem.** Decide whether `lim_((x,y)->(0,0)) xy/(x^2+y^2)` exists.
> **Setup.** Compare two paths approaching the same point.
> **Steps.**
> 1. Along `y=0`, the expression is `0`.
> 2. Along `y=x`, the expression is `x^2/(2x^2)=1/2` for `x != 0`.
> 3. The two path limits differ.
> **Answer.** The limit does not exist.
> **Check.** A single path can disprove a limit only when it disagrees with
> another path or a proposed value.

> [!example] Chain rule along a path {#ex:multivariable-chain-rule}
> **Problem.** Let `z=x^2y+sin(y)`, where `x=t^2` and `y=3t`. Find `dz/dt`
> at `t=1`.
> **Setup.** Use `dz/dt = z_x dx/dt + z_y dy/dt`.
> **Steps.**
> 1. `z_x=2xy` and `z_y=x^2+cos(y)`.
> 2. At `t=1`, `x=1`, `y=3`, `dx/dt=2`, and `dy/dt=3`.
> 3. `dz/dt = (2*1*3)(2) + (1+cos 3)(3)`.
> **Answer.** `dz/dt = 15 + 3cos 3` at `t=1`.
> **Check.** Each partial derivative is evaluated along the path before
> combining rates.

> [!example] Classifying a critical point {#ex:multivariable-second-derivative-test}
> **Problem.** Classify the critical point of `f(x,y)=x^2+4xy+y^2`.
> **Setup.** Solve `grad f=0`, then use the discriminant
> `D=f_xx f_yy-(f_xy)^2`.
> **Steps.**
> 1. `f_x=2x+4y` and `f_y=4x+2y`; both vanish only at `(0,0)`.
> 2. `f_xx=2`, `f_yy=2`, and `f_xy=4`.
> 3. `D=2*2-4^2=-12<0`.
> **Answer.** `(0,0)` is a saddle point.
> **Check.** A critical point is not automatically a maximum or minimum.

> [!example] Lagrange multiplier solution {#ex:lagrange-multiplier-full}
> **Problem.** Maximize and minimize `f(x,y)=xy` subject to `x^2+y^2=1`.
> **Setup.** Use `grad f=lambda grad g` with `g(x,y)=x^2+y^2`.
> **Steps.**
> 1. `grad f=<y,x>` and `grad g=<2x,2y>`.
> 2. The equations are `y=2lambda x`, `x=2lambda y`, and `x^2+y^2=1`.
> 3. Multiplying the first two equations gives `xy=4lambda^2 xy`. If
>    `xy=0`, the equations force both variables zero, impossible on the unit
>    circle.
> 4. Thus `4lambda^2=1`, so `lambda=1/2` gives `x=y`, and `lambda=-1/2`
>    gives `x=-y`.
> 5. With the constraint, the points are `(1/sqrt(2),1/sqrt(2))`,
>    `(-1/sqrt(2),-1/sqrt(2))`, `(1/sqrt(2),-1/sqrt(2))`, and
>    `(-1/sqrt(2),1/sqrt(2))`.
> **Answer.** The maximum value is `1/2`; the minimum value is `-1/2`.
> **Check.** The constraint is compact and smooth, so extrema exist and the
> regular constraint condition holds on the circle.

## Practice

1. Compute partial derivatives and interpret which variable is varying.
2. Compute a directional derivative after normalizing the direction vector.
3. Find a tangent plane and state the point where it approximates the surface.
4. Use the multivariable chain rule for a composite path.
5. Set up a Lagrange multiplier system, including the constraint equation.
6. Diagnose an error where a direction vector is not normalized or partials are
   not evaluated at the stated point.

## Replies

To the first objection: partial derivatives are ordinary one-variable
derivatives along coordinate slices, but the slice and evaluation point are new
data. To the second: the gradient carries geometry: greatest increase and
normal direction to level sets. To the third: tangent planes and constrained
extrema are local linear and normal-vector statements, not bare formulas.

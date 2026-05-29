---
title: Surface Integrals
status: tested
sources:
  - calculus-sequence-repo-derived §17
kg_deps:
  def:calculus-sequence-surface-integrals:
    - def:calculus-sequence-surface-integral-scalar
    - def:calculus-sequence-flux-integral
  def:calculus-sequence-parametric-surface:
    - def:calculus-sequence-vectors-and-space
  def:calculus-sequence-surface-integral-scalar:
    - def:calculus-sequence-parametric-surface
  def:calculus-sequence-flux-integral:
    - def:calculus-sequence-vector-field
  thm:calculus-sequence-surface-integral-test:
    - def:calculus-sequence-surface-integral-scalar
    - def:calculus-sequence-flux-integral
  thm:calculus-sequence-surface-integrals-test:
    - def:calculus-sequence-surface-integrals
exports:
  - def:calculus-sequence-surface-integrals
  - def:calculus-sequence-parametric-surface
  - def:calculus-sequence-surface-integral-scalar
  - def:calculus-sequence-flux-integral
  - thm:calculus-sequence-surface-integral-test
  - thm:calculus-sequence-surface-integrals-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does one accumulate scalar density or vector flow across a surface?

## Objections

One objection says that surface integrals are just double integrals with a
longer formula. Another says that normals are arbitrary, so flux has no stable
meaning. Another says that parametrizing a surface is mechanical and separate
from the calculus idea.

## On The Contrary

A surface integral is a double integral after the surface geometry supplies the
correct area or oriented-area factor.

## Main Answer

> [!def] Parametric surface {#def:calculus-sequence-parametric-surface}
> A parametric surface is a vector-valued map `r(u,v)` whose parameter region
> in the `uv`-plane traces a surface in space.

> [!def] Surface integrals {#def:calculus-sequence-surface-integrals}
> Surface integrals accumulate scalar density over a surface or vector-field
> flux through an oriented surface.

The tangent vectors `r_u` and `r_v` describe how the surface moves in two
parameter directions. Their cross product `r_u x r_v` is perpendicular to the
surface. Its length gives an area-scaling factor, while its direction gives an
orientation.

> [!def] Scalar surface integral {#def:calculus-sequence-surface-integral-scalar}
> A scalar surface integral accumulates a scalar density over a surface.

For a parametrized surface `S` with `r(u,v)` over a region `D`,

`int_S f dS = int_int_D f(r(u,v)) |r_u x r_v| dA`.

This is the surface analogue of `int_C f ds`: the geometric factor converts
parameter area into actual surface area.

> [!def] Flux integral {#def:calculus-sequence-flux-integral}
> A flux integral accumulates the normal component of a vector field through
> an oriented surface.

For an oriented parametrized surface,

`int_S F dot n dS = int_int_D F(r(u,v)) dot (r_u x r_v) dA`.

Changing the orientation changes the sign of the flux. This sign is not a
defect: it records whether the field crosses in the chosen normal direction or
against it.

### Choosing The Surface Integral

| Task | Integral | Geometry factor | Orientation |
|------|----------|-----------------|-------------|
| Surface area | `int_S 1 dS` | cross-product area scale | no sign |
| Surface mass | `int_S rho dS` | cross-product area scale | no sign |
| Flux of a field | `int_S F dot n dS` | `r_u x r_v` | sign matters |
| Graph surface `z=g(x,y)` | `int_int_D f(x,y,g) sqrt(1+g_x^2+g_y^2) dA` | graph area factor | no sign unless flux |

Stokes's theorem and the divergence theorem are routing tools for harder flux
and circulation problems. Stokes converts circulation around a boundary curve
into flux of curl through any oriented surface with that boundary:

`oint_boundary(S) F dot dr = int_S curl(F) dot n dS`.

The divergence theorem converts outward flux through a closed surface into a
triple integral over the enclosed solid:

`int_S F dot n dS = int_int_int_E div(F) dV`.

Use Stokes when the boundary is easier than the surface or vice versa. Use the
divergence theorem only for closed surfaces with outward orientation and a
field smooth on the enclosed solid.

> [!thm] Surface integral test {#thm:calculus-sequence-surface-integral-test}
> A surface-integral setup is complete when it states the surface, parameter
> region, area or oriented-area factor, integrand, and orientation convention
> when flux is involved.
> [!proof]
> The parameter region gives the bounds of integration. The surface map gives
> the geometric conversion from parameter area to surface area. The integrand
> states what is accumulated. For flux, the chosen normal fixes the sign.
> Omitting any one of these data changes the mathematical problem.

> [!thm] Surface integrals test {#thm:calculus-sequence-surface-integrals-test}
> A surface-integral solution is complete when it states the surface,
> parameter region, area or oriented normal factor, integrand, and orientation
> convention for flux.
> [!proof]
> The surface and parameter region determine bounds. The area or normal factor
> converts parameter area into surface geometry. The integrand and orientation
> determine what is accumulated and with which sign.

> [!example] Scalar surface integral on a graph {#ex:surface-integral-graph}
> **Problem.** Find the surface area of the graph `z=x+2y` over
> `0 <= x <= 1`, `0 <= y <= 2`.
>
> **Setup.** Use `f=1` and the graph area factor.
>
> **Steps.**
>
> 1. `g_x=1` and `g_y=2`.
> 2. The area factor is `sqrt(1+1^2+2^2)=sqrt(6)`.
> 3. The parameter region has area `2`.
> 4. `int_int_D sqrt(6) dA = 2sqrt(6)`.
>
> **Answer.** The surface area is `2sqrt(6)`.
>
> **Check.** A tilted plane has area larger than its projection by a constant
> factor, and `sqrt(6)>1`.

> [!example] Flux through a square {#ex:flux-square}
> **Problem.** Let `S` be the square `0 <= x <= 1`, `0 <= y <= 1`, `z=0`,
> oriented upward. Compute the flux of `F(x,y,z)=<x,y,3>` through `S`.
>
> **Setup.** The upward normal is `<0,0,1>`.
>
> **Steps.**
>
> 1. `F dot n = 3`.
> 2. `dS=dA` on the horizontal square.
> 3. `int_0^1 int_0^1 3 dy dx = 3`.
>
> **Answer.** The upward flux is `3`.
>
> **Check.** Reversing the orientation would give `-3`.

> [!example] Parametrized cylinder surface area {#ex:parametric-cylinder-surface}
> **Problem.** Find the lateral surface area of the cylinder `x^2+y^2=4`,
> `0<=z<=3`.
>
> **Setup.** Parametrize the side by `r(theta,z)=<2cos theta,2sin theta,z>`.
>
> **Steps.**
>
> 1. `r_theta=<-2sin theta,2cos theta,0>` and `r_z=<0,0,1>`.
> 2. `|r_theta x r_z|=2`.
> 3. The parameter region is `0<=theta<=2pi`, `0<=z<=3`.
> 4. Surface area is `int_0^3 int_0^(2pi) 2 dtheta dz=12pi`.
>
> **Answer.** The lateral area is `12pi`.
>
> **Check.** This agrees with circumference `4pi` times height `3`.

> [!example] Closed surface flux by direct normals {#ex:closed-surface-flux-direct}
> **Problem.** Find the outward flux of `F=<x,y,z>` through the sphere
> `x^2+y^2+z^2=a^2`.
>
> **Setup.** On the sphere, the outward unit normal is
> `n=<x,y,z>/a`.
>
> **Steps.**
>
> 1. `F dot n = <x,y,z> dot <x,y,z>/a = a`.
> 2. The sphere area is `4pi a^2`.
> 3. Flux is `a(4pi a^2)=4pi a^3`.
>
> **Answer.** The outward flux is `4pi a^3`.
>
> **Check.** The divergence theorem gives the same result because
> `div F=3` and the ball volume is `4pi a^3/3`.

> [!example] Stokes theorem routing {#ex:surface-stokes-routing}
> **Problem.** Let `F=<-y/2,x/2,0>` and let `C` be the unit circle in the
> plane `z=0`, oriented counterclockwise as seen from above. Compute
> `oint_C F dot dr`.
>
> **Setup.** Use the flat disk with upward normal.
>
> **Steps.**
>
> 1. `curl F=<0,0,1>`.
> 2. `curl F dot n=1` on the disk.
> 3. Stokes's theorem gives `int_int_D 1 dA=pi`.
>
> **Answer.** The circulation is `pi`.
>
> **Check.** The boundary orientation matches the upward normal by the
> right-hand rule.

> [!example] Divergence theorem routing {#ex:surface-divergence-routing}
> **Problem.** Compute outward flux of `F=<x,y,z>` through the boundary of the
> box `0<=x<=1`, `0<=y<=2`, `0<=z<=3`.
>
> **Setup.** The surface is closed and outward oriented, so use divergence.
>
> **Steps.**
>
> 1. `div F = 1+1+1=3`.
> 2. The box volume is `1*2*3=6`.
> 3. The flux is `int_int_int_E 3 dV = 18`.
>
> **Answer.** The outward flux is `18`.
>
> **Check.** A closed surface was required; a single face would not qualify for
> the divergence theorem by itself.

## Working Method

1. Describe the surface as a graph, level surface, or parametrized surface.
2. Identify the parameter region.
3. Compute the surface-area factor or oriented normal vector.
4. Use absolute length for scalar accumulation and oriented normal for flux.
5. Check dimensions, bounds, and orientation sign.

## Common Failure Mode

The common failure is forgetting the surface factor and integrating over the
projection as if it were the surface itself. The repair is to compute the
geometric factor before writing the final double integral.

## Replies

To the first objection: a double integral appears only after the surface
geometry has been translated into the integrand. To the second: a chosen
normal fixes flux sign, and changing it deliberately changes the answer. To
the third: parametrization is the mechanism that exposes tangent directions,
area scaling, and orientation.

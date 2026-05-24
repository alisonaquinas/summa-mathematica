---
title: Vectors And Space
status: tested
sources:
  - calculus-sequence-repo-derived §12
kg_deps: {}
exports:
  - def:calculus-sequence-vectors-and-space
  - thm:calculus-sequence-vectors-and-space-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner use vectors to describe plane and space geometry before
using them for multivariable calculus?

## Learning Targets

- Distinguish a point, a position vector, and a displacement vector.
- Compute magnitude, unit vectors, vector sums, scalar multiples, dot products,
  projections, and cross products.
- Write lines and planes from geometric data.
- Use dot and cross products to compute angles, areas, normals, and distances.
- Check orientation, units, and whether an answer is a point, vector, scalar, or
  equation.

## Prerequisites

The chapter assumes coordinate algebra, the Pythagorean theorem, basic
trigonometry, and the single-variable habit of checking a result against its
definition. No derivative or integral is needed yet; the goal is to build the
spatial language used by later limits, partial derivatives, multiple integrals,
and vector fields.

## Objections

One objection says that vectors are only arrows, so formulas for dot and cross
products are enough. Another objection says that three-dimensional geometry is
mostly drawing, so algebraic checks are less important than pictures.

## On The Contrary

Spatial calculus works only when the algebra and geometry name the same object.

## Main Answer

> [!def] Vectors And Space Anchor {#def:calculus-sequence-vectors-and-space}
> A vector is a directed displacement with magnitude and direction. In the
> plane or in space it may be represented by components such as
> $\langle a,b\rangle$ or $\langle a,b,c\rangle$, but it is not the same object
> as the point $(a,b,c)$. A point names a location; a position vector starts at
> the origin and ends at that point; a displacement vector records the change
> from one point to another.

If $P=(p_1,p_2,p_3)$ and $Q=(q_1,q_2,q_3)$, then

$$\overrightarrow{PQ}=\langle q_1-p_1,q_2-p_2,q_3-p_3\rangle.$$

This vector can be slid through space without changing its value, because its
data are displacement and direction, not its drawing location. The point $Q$ is
not $\overrightarrow{PQ}$; rather,

$$Q=P+\overrightarrow{PQ}$$

is shorthand for adding the displacement components to the coordinates of
$P$.

### Operations And Magnitude

For vectors $\mathbf u=\langle u_1,u_2,u_3\rangle$ and
$\mathbf v=\langle v_1,v_2,v_3\rangle$,

$$\mathbf u+\mathbf v=\langle u_1+v_1,u_2+v_2,u_3+v_3\rangle,$$

and

$$c\mathbf u=\langle cu_1,cu_2,cu_3\rangle.$$

Addition places displacements head to tail. Scalar multiplication stretches or
reverses direction. Magnitude is

$$\|\mathbf u\|=\sqrt{u_1^2+u_2^2+u_3^2}.$$

A unit vector in the direction of nonzero $\mathbf u$ is

$$\widehat{\mathbf u}={\mathbf u\over \|\mathbf u\|}.$$

The magnitude check is severe: unit vectors must have length $1$, displacement
vectors have distance units, and position coordinates have the units of the
axes.

### Dot Product, Angles, And Projection

> [!def] Dot product and projection {#def:dot-product-projection}
> The dot product is
> $\mathbf u\cdot\mathbf v=u_1v_1+u_2v_2+u_3v_3$. It also satisfies
> $\mathbf u\cdot\mathbf v=\|\mathbf u\|\|\mathbf v\|\cos\theta$, where
> $\theta$ is the angle between nonzero vectors. The scalar projection of
> $\mathbf v$ onto $\mathbf u$ is
> $\operatorname{comp}_{\mathbf u}\mathbf v=(\mathbf v\cdot\mathbf u)/\|\mathbf u\|$,
> and the vector projection is
> $\operatorname{proj}_{\mathbf u}\mathbf v=((\mathbf v\cdot\mathbf u)/(\mathbf u\cdot\mathbf u))\mathbf u$.

The dot product answers length-along-direction questions. It is positive when
the angle is acute, zero when the vectors are perpendicular, and negative when
the angle is obtuse. Projection is not a new direction; it is the part of one
vector measured along another.

> [!example] Projection with a perpendicular check {#ex:projection-check}
> **Problem.** Decompose $\mathbf v=\langle 5,1\rangle$ into a part parallel to
> $\mathbf u=\langle 2,1\rangle$ and a part perpendicular to $\mathbf u$.
> **Setup.** Compute $\operatorname{proj}_{\mathbf u}\mathbf v$, then subtract
> it from $\mathbf v$.
> **Steps.**
> 1. Compute $\mathbf v\cdot\mathbf u=11$ and $\mathbf u\cdot\mathbf u=5$.
> 2. The parallel part is $(11/5)\langle 2,1\rangle=\langle 22/5,11/5\rangle$.
> 3. The perpendicular part is $\langle 5,1\rangle-\langle 22/5,11/5\rangle=\langle 3/5,-6/5\rangle$.
> **Answer.** $\mathbf v=\langle 22/5,11/5\rangle+\langle 3/5,-6/5\rangle$.
> **Check.** The second vector is perpendicular to $\mathbf u$ because
> $\langle 3/5,-6/5\rangle\cdot\langle 2,1\rangle=0$.

### Cross Product, Normals, And Orientation

> [!def] Cross product {#def:cross-product}
> For three-dimensional vectors, $\mathbf u\times\mathbf v$ is the vector
> perpendicular to both $\mathbf u$ and $\mathbf v$ whose direction follows the
> right-hand rule and whose magnitude is
> $\|\mathbf u\|\|\mathbf v\|\sin\theta$. Its length is the area of the
> parallelogram spanned by $\mathbf u$ and $\mathbf v$.

For $\mathbf u=\langle u_1,u_2,u_3\rangle$ and
$\mathbf v=\langle v_1,v_2,v_3\rangle$,

$$\mathbf u\times\mathbf v=
\langle u_2v_3-u_3v_2,\;u_3v_1-u_1v_3,\;u_1v_2-u_2v_1\rangle.$$

The order matters:

$$\mathbf v\times\mathbf u=-(\mathbf u\times\mathbf v).$$

That sign is not decorative. It records orientation, and later it controls the
orientation of surface normals and flux integrals.

> [!example] Cross product as an area and normal check {#ex:cross-product-area}
> **Problem.** Find a normal vector to the plane through
> $P=(1,0,2)$, $Q=(3,1,2)$, and $R=(2,2,5)$, and find the triangle's area.
> **Setup.** Use two displacement vectors from the same base point:
> $\overrightarrow{PQ}=\langle2,1,0\rangle$ and
> $\overrightarrow{PR}=\langle1,2,3\rangle$.
> **Steps.**
> 1. Compute $\overrightarrow{PQ}\times\overrightarrow{PR}=\langle3,-6,3\rangle$.
> 2. A normal vector is therefore $\mathbf n=\langle3,-6,3\rangle$.
> 3. The parallelogram area is $\|\mathbf n\|=3\sqrt6$.
> 4. The triangle area is half of that, so it is $3\sqrt6/2$.
> **Answer.** A normal is $\langle3,-6,3\rangle$, and the triangle area is
> $3\sqrt6/2$.
> **Check.** The dot products with $\langle2,1,0\rangle$ and
> $\langle1,2,3\rangle$ are both zero, so the proposed normal is perpendicular
> to both edge directions.

### Lines

> [!def] Line in space {#def:line-in-space}
> A line through point $P_0=(x_0,y_0,z_0)$ with nonzero direction vector
> $\mathbf d=\langle a,b,c\rangle$ is the set of points
> $(x,y,z)=P_0+t\mathbf d$, where $t$ ranges over real numbers.

Thus

$$x=x_0+at,\qquad y=y_0+bt,\qquad z=z_0+ct.$$

The direction vector is not a point on the line. It tells how the point changes
when $t$ increases by one. Two lines with direction vectors that are scalar
multiples are parallel; they are the same line only if one line also contains a
point from the other.

### Planes

> [!def] Plane from a point and normal {#def:plane-in-space}
> A plane through $P_0=(x_0,y_0,z_0)$ with nonzero normal vector
> $\mathbf n=\langle A,B,C\rangle$ is the set of points $(x,y,z)$ satisfying
> $$A(x-x_0)+B(y-y_0)+C(z-z_0)=0.$$

The equation says that the displacement from $P_0$ to any point of the plane is
perpendicular to the normal. If two direction vectors lie in the plane, their
cross product supplies a normal unless the directions are parallel.

> [!example] Building a plane from three points {#ex:plane-from-points}
> **Problem.** Find the plane through
> $P=(1,0,2)$, $Q=(3,1,2)$, and $R=(2,2,5)$.
> **Setup.** Reuse the normal
> $\mathbf n=\overrightarrow{PQ}\times\overrightarrow{PR}=\langle3,-6,3\rangle$.
> **Steps.**
> 1. Start with $\mathbf n\cdot\langle x-1,y-0,z-2\rangle=0$.
> 2. Expand to $3(x-1)-6y+3(z-2)=0$.
> 3. Divide by $3$ to get $x-2y+z-3=0$.
> **Answer.** The plane is $x-2y+z=3$.
> **Check.** Substituting $P$, $Q$, and $R$ gives $3$ each time.

### Distances

Distances are shortest lengths, so they come from perpendicular components.
For a point $P$ and a line through $A$ with direction $\mathbf d$, use

$$\operatorname{dist}(P,L)=
{\|\overrightarrow{AP}\times\mathbf d\|\over \|\mathbf d\|}.$$

For a point $P=(x_1,y_1,z_1)$ and a plane
$Ax+By+Cz=D$, use

$$\operatorname{dist}(P,\Pi)=
{|Ax_1+By_1+Cz_1-D|\over \sqrt{A^2+B^2+C^2}}.$$

Both formulas divide by the length of the direction or normal vector, so the
distance is unchanged if the line or plane equation is multiplied by a nonzero
constant.

### Coordinate Systems And Standard Surfaces

Vectors also help describe coordinate systems. In cylindrical coordinates,
$(r,\theta,z)$ means

$$x=r\cos\theta,\qquad y=r\sin\theta,\qquad z=z.$$

In spherical coordinates, one common convention is

$$x=\rho\sin\phi\cos\theta,\qquad
y=\rho\sin\phi\sin\theta,\qquad
z=\rho\cos\phi.$$

Here $\rho$ is distance from the origin, $\theta$ is rotation in the $xy$-plane,
and $\phi$ is angle down from the positive $z$-axis. A cylindrical equation such
as $x^2+y^2=9$ describes all points whose horizontal distance from the $z$-axis
is $3$. A sphere $x^2+y^2+z^2=16$ describes all position vectors of length $4$.
Quadric surfaces such as ellipsoids, cones, paraboloids, and hyperboloids are
recognized by which squared terms appear and which signs they carry. A quick
trace check sets one variable equal to a simple constant and reads the resulting
plane curve.

### Geometry Checks

Use this checklist before accepting an answer.

| Question | Failure it catches |
|---|---|
| Is the answer a point, vector, scalar, or equation? | treating a location as a displacement |
| Does the unit check match the question? | reporting area or distance with the wrong units |
| Is the direction vector nonzero? | writing a line with no direction |
| Is the normal vector perpendicular to the plane directions? | plane equation from a wrong cross product |
| Does a distance stay unchanged after rescaling the equation? | forgetting the denominator length |
| Does reversing a cross product reverse orientation? | losing the sign of a normal |

> [!thm] Vectors And Space Test {#thm:calculus-sequence-vectors-and-space-test}
> A vector-geometry solution is complete when it identifies the object type,
> chooses the operation that matches the geometric question, and checks the
> result by length, perpendicularity, incidence, orientation, or units.
> [!proof]
> Object type prevents confusing points with vectors or scalars. The operation
> then has a specific geometric meaning: dot products measure aligned length,
> cross products produce oriented area and normals, line equations move along a
> direction, and plane equations test perpendicular displacement. The final
> check verifies the original geometry, so an algebraically plausible expression
> cannot pass unless it has the requested length, incidence, orientation, and
> units.

## Common Failure Modes

The common errors are predictable. A student may subtract points in the wrong
order, use a point as a direction vector, forget that projection onto
$\mathbf u$ divides by $\mathbf u\cdot\mathbf u$, reverse a cross product
without noticing the sign, or write a plane from a vector that lies in the plane
instead of a vector normal to it. The repair is always to name the object first
and then run one geometric check.

## Practice Directions

- Given two points, compute the displacement vector, its length, and the unit
  vector in its direction.
- Decompose one vector into components parallel and perpendicular to another.
- Use a cross product to find a triangle area and a plane normal.
- Write parametric equations for a line and test whether a given point lies on
  it.
- Write a plane equation from a point and two directions in the plane.
- Compute a point-to-plane distance and verify that rescaling the plane equation
  does not change the answer.
- Identify a simple quadric surface from its equation and confirm the
  interpretation with two traces.

## Replies

To the first objection: arrows are useful pictures, but the formulas are
reliable only when their geometric meanings are named. To the second: drawings
guide intuition, but algebraic checks decide incidence, perpendicularity,
orientation, and distance in three dimensions.

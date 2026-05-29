---
title: Calculus Synthesis
status: tested
sources:
  - calculus-sequence-repo-derived §18
kg_deps:
  def:calculus-sequence-calculus-synthesis:
    - def:calculus-sequence-calculus-synthesis-map
  def:calculus-sequence-calculus-synthesis-map:
    - def:calculus-sequence-derivative-at-a-point
    - def:calculus-sequence-linearization
    - def:calculus-sequence-critical-number
    - def:calculus-sequence-definite-integral
    - def:calculus-sequence-integral-techniques
    - def:calculus-sequence-convergence-test
    - def:calculus-sequence-power-series
    - def:calculus-sequence-parametric-and-polar
    - def:calculus-sequence-vectors-and-space
    - def:calculus-sequence-gradient
    - def:calculus-sequence-multiple-integrals
    - def:calculus-sequence-vector-field
    - def:calculus-sequence-line-integral-vector
    - def:calculus-sequence-line-integral-scalar
    - def:calculus-sequence-flux-integral
    - def:calculus-sequence-surface-integral-scalar
  def:calculus-sequence-theorem-routing:
    - def:calculus-sequence-calculus-synthesis-map
    - def:calculus-sequence-vector-field
  def:calculus-sequence-verification-ladder:
    - def:calculus-sequence-calculus-synthesis-map
  def:calculus-sequence-differential-equation-diagnostic:
    - def:calculus-sequence-calculus-synthesis-map
  thm:calculus-sequence-calculus-synthesis-test:
    - def:calculus-sequence-calculus-synthesis-map
    - def:calculus-sequence-theorem-routing
    - def:calculus-sequence-verification-ladder
    - def:calculus-sequence-differential-equation-diagnostic
exports:
  - def:calculus-sequence-calculus-synthesis
  - def:calculus-sequence-calculus-synthesis-map
  - def:calculus-sequence-theorem-routing
  - def:calculus-sequence-verification-ladder
  - def:calculus-sequence-differential-equation-diagnostic
  - thm:calculus-sequence-calculus-synthesis-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does a learner decide which calculus object, operation, and verification
test belong to a new problem?

## Objections

One objection says that synthesis is only review, so it adds no new
mathematics. Another says that a formula list is enough because calculus
problems announce their topic. Another says that single-variable and
multivariable techniques are too different to organize under one framework.

## On The Contrary

Calculus is the study of controlled local change and accumulated change; the
problem type is determined by the object being measured.

## Main Answer

> [!def] Calculus synthesis map {#def:calculus-sequence-calculus-synthesis-map}
> A calculus synthesis map is a decision procedure that identifies the object,
> the kind of change or accumulation, the hypotheses, and the check before
> choosing a computational method.

> [!def] Calculus synthesis {#def:calculus-sequence-calculus-synthesis}
> Calculus synthesis is the practice of routing a problem by object,
> operation, hypotheses, representation, and verification rather than by
> memorized topic label.

The whole sequence can be read as one pattern:

| Object | Local question | Accumulation question | Usual check |
|--------|----------------|-----------------------|-------------|
| Function of one variable | derivative, linearization | definite integral | units, endpoints, monotonicity |
| Infinite process | sequence or series behavior | power-series representation | convergence test and interval |
| Parametric or polar curve | velocity, tangent, curvature idea | arclength or area | parameter interval and orientation |
| Function of several variables | gradient, tangent plane, extrema | multiple integral | region, bounds, and variables |
| Vector field | divergence, curl, potential | work, circulation, flux | orientation and hypotheses |

The method follows the object. A scalar field on a region calls for an
ordinary, double, or triple integral. A scalar field on a curve calls for a
line integral with `ds`. A vector field along a curve calls for `F dot dr`. A
vector field through a surface calls for flux. A local approximation calls for
a derivative, gradient, tangent line, or tangent plane.

> [!def] Verification Ladder {#def:calculus-sequence-verification-ladder}
> A verification ladder orders checks from cheap to structural: object type,
> domain or interval, hypotheses, units or dimensions, sign or orientation,
> limiting case, and independent theorem route when available.

The ladder prevents a long computation from hiding an early modeling error.
For example, a work integral should have force times distance units; a polar
area cannot be negative; a flux integral changes sign when orientation
changes; a power-series answer must include its interval of convergence; and a
closed-surface flux shortcut needs a closed surface.

### Choosing A Method

1. Name the object: scalar function, vector field, curve, surface, sequence,
   series, region, or constraint.
2. State the operation: local change, total accumulation, approximation,
   optimization, or limiting behavior.
3. Record hypotheses: continuity, differentiability, convergence, region
   type, domain, orientation, or constraint qualification.
4. Choose coordinates only after the object and region are clear.
5. Verify by units, boundary behavior, sign, orientation, and a simple model.

Coordinates are tools, not the main idea. Rectangular, polar, cylindrical, and
spherical coordinates are different descriptions of a region or object. A good
solution explains why the chosen coordinates simplify the geometry without
changing the problem.

### Theorem And Test Routing

> [!def] Theorem Routing {#def:calculus-sequence-theorem-routing}
> Theorem routing chooses between direct computation and a global theorem by
> matching the operation, object boundary, orientation, smoothness, and region
> hypotheses before any integral is evaluated.

| Situation | First route | Hypotheses to check |
|---|---|---|
| Numerical series with positive terms | comparison, integral, ratio, or root test | positivity, eventual decrease when needed, limit value |
| Alternating series | alternating series test, then absolute test | decreasing magnitudes tending to zero |
| Power series | ratio/root test plus endpoint tests | center, radius, endpoint behavior |
| First-order differential equation | separable or linear form | interval of validity and initial condition |
| Work along a path | direct line integral or potential | curve orientation, field domain, path independence |
| Closed plane circulation | Green's theorem | simple closed curve, positive orientation, smooth field on region |
| Surface flux | direct flux or divergence theorem | chosen normal, closed surface if using divergence |
| Boundary circulation in space | Stokes's theorem | oriented surface, matching boundary orientation, smooth field |

Differential equations appear in the broader calculus source spine even though
this book has no separate chapter for them. The synthesis role is diagnostic:
identify whether an equation is separable, linear first order, or second order
with constant coefficients, and then route it to the appropriate follow-on
book or local supplement. A quick separation model is
`dy/dx=ky`, which becomes `dy/y=k dx` and yields exponential growth or decay
after integration. A solution also needs an initial condition and an interval
where the formula is valid.

> [!def] Differential Equation Diagnostic {#def:calculus-sequence-differential-equation-diagnostic}
> A differential-equation diagnostic identifies the equation type, the
> calculus operation needed to begin, the initial or boundary data, and the
> follow-on topic that should carry the full solution method.

### Single And Multivariable Bridge

Single-variable calculus already contains the synthesis principle. A
derivative is local change; an integral is accumulated change; the fundamental
theorem connects them. Multivariable calculus repeats the same idea with more
geometric objects. Gradients measure local scalar change, multiple integrals
accumulate over regions, line integrals accumulate along curves, and surface
integrals accumulate across surfaces.

> [!thm] Calculus synthesis test {#thm:calculus-sequence-calculus-synthesis-test}
> A calculus solution is replacement-ready when it identifies the mathematical
> object, states the operation, records the needed hypotheses, carries out the
> computation in suitable coordinates, and checks the result against the
> original model.
> [!proof]
> The object determines what kind of expression can answer the question. The
> operation determines which calculus tool is legitimate. The hypotheses make
> the tool applicable. Coordinates and computation produce a candidate answer.
> The final check prevents a correct-looking calculation from answering a
> different problem.

> [!example] Choosing between three integrals {#ex:synthesis-integral-choice}
> **Problem.** A density `rho(x,y,z)` is given in a solid ball, on a wire
> curve, and on a thin surface. Which integrals model total mass?
>
> **Setup.** Total mass is scalar accumulation, but the supporting object
> changes.
>
> **Steps.**
>
> 1. In the solid ball use a triple integral `int_int_int_E rho dV`.
> 2. On the wire use a scalar line integral `int_C rho ds`.
> 3. On the surface use a scalar surface integral `int_S rho dS`.
>
> **Answer.** The same density idea uses different geometric factors because
> the support has different dimension.
>
> **Check.** None of the three models uses orientation, because mass is scalar.

> [!example] Local versus accumulated change {#ex:synthesis-local-global}
> **Problem.** For temperature `T(x,y,z)`, decide whether to use `grad T`,
> `int_C T ds`, or `int_S grad T dot n dS`.
>
> **Setup.** Match each expression to the question it answers.
>
> **Steps.**
>
> 1. Use `grad T` for direction and rate of steepest local temperature
>    increase.
> 2. Use `int_C T ds` for accumulated temperature-weighted length along a
>    path.
> 3. Use `int_S grad T dot n dS` for net outward heat-flow tendency through a
>    surface in the gradient model.
>
> **Answer.** The right tool depends on whether the problem asks for local
> change, curve accumulation, or surface flux.
>
> **Check.** The units differ in the three answers, so they cannot be
> interchangeable formulas.

> [!example] Series test routing {#ex:synthesis-series-routing}
> **Problem.** Classify `sum_(n=1)^infinity (-1)^(n+1)n/(n^2+1)`.
>
> **Setup.** The signs alternate, but absolute convergence must be checked
> separately.
>
> **Steps.**
>
> 1. Magnitudes `n/(n^2+1)` tend to `0` and are eventually decreasing, so the
>    alternating series test gives convergence.
> 2. The absolute series behaves like `sum 1/n` by limit comparison:
>    `lim (n/(n^2+1))/(1/n)=1`.
> 3. Since the harmonic series diverges, absolute convergence fails.
>
> **Answer.** The series converges conditionally.
>
> **Check.** Alternating convergence was not mistaken for absolute convergence.

> [!example] Integral coordinate routing {#ex:synthesis-coordinate-routing}
> **Problem.** Find the volume inside the sphere `x^2+y^2+z^2<=9` and above
> the cone `z=sqrt(x^2+y^2)`.
>
> **Setup.** The sphere and cone are simplest in spherical coordinates.
>
> **Steps.**
>
> 1. The sphere is `rho<=3`.
> 2. The cone `z=r` becomes `phi=pi/4`; above the cone means
>    `0<=phi<=pi/4`.
> 3. The full rotation gives `0<=theta<=2pi`.
> 4. Volume is `int_0^(2pi) int_0^(pi/4) int_0^3 rho^2 sin(phi) d rho d phi d theta`.
>
> **Answer.** The setup is the main synthesis decision; evaluation gives
> `18pi(1-sqrt(2)/2)`.
>
> **Check.** The Jacobian `rho^2 sin(phi)` belongs to the coordinate change,
> not to the sphere itself.

> [!example] Mixed Optimization And Accumulation {#ex:synthesis-optimization-accumulation}
> **Problem.** A rectangular field has one side on a straight river, so only
> three sides need fencing. With `120` meters of fencing, maximize area and
> state the accumulated quantity.
>
> **Setup.** This is an optimization problem before it is an area formula
> problem. Let `x` be each side perpendicular to the river and `y` the side
> parallel to the river.
>
> **Steps.**
>
> 1. Constraint: `2x+y=120`, so `y=120-2x`.
> 2. Area function: `A(x)=xy=x(120-2x)=120x-2x^2`.
> 3. Local change route: `A'(x)=120-4x`, so the critical point is `x=30`.
> 4. Then `y=60`, and `A''(x)=-4<0`, so this gives a maximum.
>
> **Answer.** The maximum area is `30*60=1800` square meters.
>
> **Check.** The derivative selects the dimensions; multiplication then gives
> the accumulated area. The units are square meters, not meters.

> [!example] Vector theorem selection {#ex:synthesis-vector-theorem-selection}
> **Problem.** A field is smooth on a solid ball. The task is outward flux
> through the whole sphere. Should the solution start with a direct surface
> integral, Stokes's theorem, or the divergence theorem?
>
> **Setup.** The object is a closed surface and the operation is outward flux.
>
> **Steps.**
>
> 1. Stokes's theorem is for circulation around a boundary curve, not outward
>    flux through a closed surface.
> 2. A direct flux integral may work, but it requires a surface parametrization
>    and normal.
> 3. The divergence theorem is designed for outward flux through a closed
>    surface when the field is smooth on the enclosed solid.
>
> **Answer.** Start with the divergence theorem.
>
> **Check.** The word "closed" is decisive; without it, divergence theorem
> routing would fail.

> [!example] Orientation Repair In A Plane Theorem {#ex:synthesis-orientation-repair}
> **Problem.** A positively oriented boundary of a plane region is required
> for Green's theorem, but a curve is parametrized clockwise. What changes?
>
> **Setup.** The object and theorem are still correct; only orientation is
> wrong.
>
> **Steps.**
>
> 1. Positive orientation in the plane means counterclockwise traversal.
> 2. A clockwise parametrization computes the negative of the positive
>    circulation.
> 3. Either reverse the parametrization or multiply the clockwise integral by
>    `-1`.
>
> **Answer.** Keep Green's theorem only after correcting the orientation sign.
>
> **Check.** Orientation affects circulation and flux signs, but not scalar
> mass or area integrals.

> [!example] Differential equation diagnostic {#ex:synthesis-differential-equation}
> **Problem.** Solve the initial-value model `dy/dt=0.4y`, `y(0)=5`, and state
> what calculus idea is being used.
>
> **Setup.** The equation is separable and says the instantaneous rate is
> proportional to the current amount.
>
> **Steps.**
>
> 1. Separate: `dy/y=0.4 dt`.
> 2. Integrate: `ln|y|=0.4t+C`.
> 3. Exponentiate: `y=Ae^(0.4t)`.
> 4. Use `y(0)=5` to get `A=5`.
>
> **Answer.** `y=5e^(0.4t)`.
>
> **Check.** The derivative relation was converted into an accumulated
> integral relation before solving.

## Common Failure Mode

The common failure is choosing a formula from a remembered topic label instead
of from the object. The repair is to write one sentence before calculation:
`This is a [object] question asking for [operation] under [hypotheses].`

## Practice Directions

- For each problem, classify the object before naming a formula.
- State whether orientation affects the answer.
- Include one units check or limiting-case check.
- Rework one problem in a different coordinate system and explain what stayed
  invariant.

## Replies

To the first objection: synthesis adds the decision procedure that connects
the chapters. To the second: formulas answer only after the object and
hypotheses are fixed. To the third: single-variable and multivariable calculus
share the local-change and accumulated-change structure, but apply it to
different geometric objects.

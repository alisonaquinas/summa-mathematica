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
    - def:calculus-sequence-definite-integral
    - def:calculus-sequence-gradient
    - def:calculus-sequence-line-integral-vector
    - def:calculus-sequence-flux-integral
  thm:calculus-sequence-calculus-synthesis-test:
    - def:calculus-sequence-calculus-synthesis-map
exports:
  - def:calculus-sequence-calculus-synthesis
  - def:calculus-sequence-calculus-synthesis-map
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

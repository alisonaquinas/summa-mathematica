---
title: Differential Forms
status: drafted
sources:
  - differential-geometry-source-notes section-differential-forms
kg_deps: []
exports:
  - def:differential-geometry-differential-forms
  - thm:differential-geometry-differential-forms
---

<!-- markdownlint-disable MD028 -->

## Question

Why are differential forms the natural objects for pullback and integration?

## Learning Targets

- Use exterior algebra as a load-bearing idea in examples and checks.
- Use exterior derivative as a load-bearing idea in examples and checks.
- Use pullback as a load-bearing idea in examples and checks.
- Connect coordinate computations to geometric meaning.
- Diagnose one boundary case where the chapter tool does not apply.

## Prerequisites

Use the book prerequisites: calculus, linear algebra, and topology. The prose is clean-room synthesis from the indexed source lane and does not use restricted source caches.

## Motivation

A k-form eats k tangent vectors and is alternating. This sign rule encodes oriented length, area, volume, and flux-like measurements. Forms pull back naturally along smooth maps, which is why integration over parametrized domains is clean.

## Core Definitions

> [!def] Differential Forms Core Object {#def:differential-geometry-differential-forms}
> A differential k-form is a smooth section of Lambda^k T*M. The wedge product is graded alternating. The exterior derivative d raises degree by one, has d^2=0, and satisfies the graded product rule. Pullback replaces coordinates by their composites with a smooth map.

> [!thm] Differential Forms Working Test {#thm:differential-geometry-differential-forms}
> Compute forms in a coordinate coframe using wedge signs, d(f dx^I)=df wedge dx^I, and pullback by substituting the map's coordinate functions and differentiating.

## Working Method

1. Identify the degree of the form.
2. Expand in a coordinate coframe.
3. Use antisymmetry to simplify repeated factors.
4. Apply d with the product rule.
5. For pullback, substitute coordinate functions before simplifying.

## Worked Example

> [!ex] Polar Exterior Derivative {#ex:differential-geometry-differential-forms}
> Problem: Compute d(r^2 dtheta) on the punctured plane.
> Setup: Use polar coordinates x=r cos theta and y=r sin theta.
> Steps:
> 1. Apply d(f beta)=df wedge beta+f d beta.
> 2. Since d(dtheta)=0, d(r^2 dtheta)=d(r^2) wedge dtheta.
> 3. Compute d(r^2)=2r dr.
> 4. Use dx wedge dy=r dr wedge dtheta.
> Answer: d(r^2 dtheta)=2r dr wedge dtheta=2 dx wedge dy.
> Check: theta is not a global smooth function on the punctured plane, so use local angle charts or the global 1-form dtheta.

## Second Example

For F(t)=(t,t^2) and beta=x dy-y dx, F^*beta=t(2t dt)-t^2 dt=t^2 dt. A line integral on the parabola becomes an ordinary integral in t.

## Teaching Details

The polar example teaches three habits. First, keep the degree visible: r^2 dtheta is a 1-form, so its exterior derivative is a 2-form. Second, use the product rule with wedge signs. Third, translate back to a geometric form, here the area form dx wedge dy.

Pullback is the operational advantage of forms. For a parametrized curve or surface, replace x, y, dx, and dy by their expressions in the parameters. The result lives on the parameter domain and can be integrated there. This is cleaner than trying to push an integral forward through a parametrization.

The warning about theta is not pedantry. A locally defined coordinate can give valid local formulas while failing globally. The punctured plane has no single-valued smooth angle function, but it has a globally defined closed 1-form represented locally by dtheta. This distinction prepares de Rham cohomology.

Routing check: if orientation, pullback, or integration over parametrized domains is central, use forms. If the problem asks for length or angle, a metric is also needed.

## Nonexamples And Failure Modes

dx wedge dx is zero and dx wedge dy=-dy wedge dx. A vector field does not pull back naturally along arbitrary maps; forms do.

## Study Routine

A reliable way to study this chapter is to keep three columns on the page. In the first column, write the geometric object and the base point or domain. In the second column, write the coordinate expression or algebraic test. In the third column, write the invariant conclusion. For this chapter the three recurring entries are `exterior algebra`, `exterior derivative`, and `pullback`. The point of the table is to stop formulas from floating away from the geometry they represent.

When reading a proof, underline the exact hypothesis that permits the main theorem or construction. If the proof uses `exterior algebra`, identify where it is introduced. If it uses `exterior derivative`, identify the computation that verifies it. If it uses `pullback`, state whether it is a definition, a theorem output, or a continuation structure. This habit catches most false applications.

When solving exercises, finish with a one-sentence diagnostic: what would break if the main hypothesis were removed? This diagnostic is often more valuable than the computation itself, because it tells the learner why the chapter exists.

## Exercises

1. Compute d(x dy) on R^2.
2. Compute d(x dy wedge dz) on R^3.
3. Pull back dx wedge dy along F(u,v)=(u,uv).
4. Show d(df)=0 for f=x^2y.
5. Explain how reversing orientation changes a top-degree form integral.

## Source Notes

Source lane: `differential-geometry-source-notes section-differential-forms`. This chapter uses the lane for topic boundaries only and gives independent worked mathematics.

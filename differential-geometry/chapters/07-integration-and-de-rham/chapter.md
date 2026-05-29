---
title: Integration And De Rham
status: drafted
sources:
  - differential-geometry-source-notes section-integration-and-de-rham
kg_deps: []
exports:
  - def:differential-geometry-integration-and-de-rham
  - thm:differential-geometry-integration-and-de-rham
---

<!-- markdownlint-disable MD028 -->

## Question

How do orientation and boundary signs turn exterior derivatives into global information?

## Learning Targets

- Use orientation as a load-bearing idea in examples and checks.
- Use Stokes theorem as a load-bearing idea in examples and checks.
- Use de Rham cohomology as a load-bearing idea in examples and checks.
- Connect coordinate computations to geometric meaning.
- Diagnose one boundary case where the chapter tool does not apply.

## Prerequisites

Use the book prerequisites: calculus, linear algebra, and topology. The prose is clean-room synthesis from the indexed source lane and does not use restricted source caches.

## Motivation

Stokes theorem is the common source of the fundamental theorem of calculus, Green's theorem, and the divergence theorem. De Rham cohomology begins with d^2=0 and asks when closed forms are globally exact.

## Core Definitions

> [!def] Integration And De Rham Core Object {#def:differential-geometry-integration-and-de-rham}
> An orientation is a consistent positive choice of bases or top forms. A form is closed when d omega=0 and exact when omega=d eta. H^k_dR is closed k-forms modulo exact k-forms.

> [!thm] Integration And De Rham Working Test {#thm:differential-geometry-integration-and-de-rham}
> For an oriented compact manifold with boundary, integral_M d omega equals integral_boundary M omega with induced boundary orientation. Exact forms integrate to zero over cycles.

## Working Method

1. State orientation before integrating.
2. Pull forms back to parameter domains.
3. Compute d before the interior integral.
4. Use induced boundary orientation.
5. For cohomology, test closedness then global exactness.

## Worked Example

> [!ex] Stokes On A Rectangle {#ex:differential-geometry-integration-and-de-rham}
> Problem: Verify Stokes theorem for alpha=x dy on [0,a]x[0,b].
> Setup: Orient the rectangle by dx wedge dy and the boundary counterclockwise.
> Steps:
> 1. Compute d alpha=dx wedge dy.
> 2. The interior integral is ab.
> 3. On the boundary, only the right edge contributes: x=a and y runs 0 to b.
> 4. The boundary integral is also ab.
> Answer: Both sides of Stokes theorem equal ab.
> Check: Reversing orientation changes both signs.

## Second Example

On the punctured plane, omega=(-y dx+x dy)/(x^2+y^2) pulls back to dt on the unit circle, so its integral is 2 pi. If omega were exact, the integral over every closed curve would be zero. The hole is detected by H^1.

## Teaching Details

The rectangle computation is deliberately elementary because it exposes the signs. The interior integral sees the oriented area form dx wedge dy. The boundary integral sees the induced counterclockwise orientation. The top, bottom, left, and right edges are not interchangeable; each edge inherits a direction.

This example is the two-dimensional version of the fundamental theorem of calculus. The exterior derivative is the interior change; the boundary integral is the accumulated edge contribution. Stokes theorem says these are the same when orientation is handled correctly.

The punctured-plane example explains why cohomology is not just formal algebra. The form dtheta is closed, but its integral around the unit circle is nonzero. Exact forms integrate to zero around closed loops, so this closed form cannot be exact. The obstruction is global: the hole prevents a single-valued primitive.

Routing check: use Stokes when a derivative over a region should become a boundary integral. Use de Rham language when closed-versus-exact behavior depends on global topology.

## Nonexamples And Failure Modes

Closed does not always mean exact. A local angle function is not a global primitive on the punctured plane. Boundary orientation errors flip signs.

## Study Routine

A reliable way to study this chapter is to keep three columns on the page. In the first column, write the geometric object and the base point or domain. In the second column, write the coordinate expression or algebraic test. In the third column, write the invariant conclusion. For this chapter the three recurring entries are `orientation`, `Stokes theorem`, and `de Rham cohomology`. The point of the table is to stop formulas from floating away from the geometry they represent.

When reading a proof, underline the exact hypothesis that permits the main theorem or construction. If the proof uses `orientation`, identify where it is introduced. If it uses `Stokes theorem`, identify the computation that verifies it. If it uses `de Rham cohomology`, state whether it is a definition, a theorem output, or a continuation structure. This habit catches most false applications.

When solving exercises, finish with a one-sentence diagnostic: what would break if the main hypothesis were removed? This diagnostic is often more valuable than the computation itself, because it tells the learner why the chapter exists.

## Exercises

1. Verify Stokes for alpha=y dx on a rectangle.
2. Pull back dx wedge dy to a parametrized triangle.
3. Prove every exact form is closed.
4. Compute the integral of dtheta around the circle twice.
5. Explain why H^0 records locally constant functions.

## Source Notes

Source lane: `differential-geometry-source-notes section-integration-and-de-rham`. This chapter uses the lane for topic boundaries only and gives independent worked mathematics.

---
title: Tangent Spaces
status: drafted
sources:
  - differential-geometry-source-notes section-tangent-spaces
kg_deps: []
exports:
  - def:differential-geometry-tangent-spaces
  - thm:differential-geometry-tangent-spaces
---

<!-- markdownlint-disable MD028 -->

## Question

What is a tangent vector when the manifold itself is not a vector space?

## Learning Targets

- Use derivations as a load-bearing idea in examples and checks.
- Use curves as a load-bearing idea in examples and checks.
- Use differentials as a load-bearing idea in examples and checks.
- Connect coordinate computations to geometric meaning.
- Diagnose one boundary case where the chapter tool does not apply.

## Prerequisites

Use the book prerequisites: calculus, linear algebra, and topology. The prose is clean-room synthesis from the indexed source lane and does not use restricted source caches.

## Motivation

A tangent vector can be seen as a curve velocity or as a derivation on smooth functions. Coordinates give components, but the base point is part of the data. The differential of a map is the linear map induced on these attached vector spaces.

## Core Definitions

> [!def] Tangent Spaces Core Object {#def:differential-geometry-tangent-spaces}
> T_pM is the vector space of tangent vectors at p, represented by curve velocities or derivations. For F:M->N, dF_p sends c'(0) to (F o c)'(0). Cotangent vectors are linear functionals on T_pM.

> [!thm] Tangent Spaces Working Test {#thm:differential-geometry-tangent-spaces}
> In a chart, each tangent vector is uniquely sum v^i partial_i at p. For a regular level set F^{-1}(a), the tangent space is ker dF_p.

## Working Method

1. Name the base point first.
2. Choose curves for constraints, derivations for functions, or coordinates for matrices.
3. Compute components or a kernel.
4. Apply differentials by the chain rule.
5. Use cotangent vectors as objects that eat tangent vectors.

## Worked Example

> [!ex] Tangent Space To The Sphere {#ex:differential-geometry-tangent-spaces}
> Problem: Compute T_pS^n for p on the unit sphere.
> Setup: Use curves c(t) in S^n with c(0)=p and velocity v=c'(0).
> Steps:
> 1. Differentiate ||c(t)||^2=1 at t=0.
> 2. Obtain 2 p dot v=0.
> 3. So every tangent vector lies in p-perp.
> 4. For v in p-perp, normalize p+tv to build a curve with initial velocity v.
> Answer: T_pS^n is {v in R^{n+1}: p dot v=0}.
> Check: The vector p is normal, not tangent, because p dot p=1.

## Second Example

For F(x,y)=(x^2-y,xy), the Jacobian at (1,2) is [[2,-1],[2,1]]. The tangent vector (a,b) maps to (2a-b,2a+b). The differential is linear between tangent spaces at specified base points.

## Teaching Details

The sphere computation shows why tangent vectors are based objects. The vector v is not merely an arrow in R^{n+1}; it is an allowable velocity at p. The equation p dot v=0 depends on p. Moving the base point rotates the allowable hyperplane.

The curve model is usually the easiest way to find necessary conditions. If c(t) stays on S^n, then every identity true on S^n remains true after substituting c(t). Differentiating the identity ||c(t)||^2=1 forces p dot c'(0)=0. The converse direction is just as important for teaching: normalizing p+tv shows every vector satisfying the condition is genuinely realized by a curve.

The derivation model explains why this is intrinsic. A tangent vector acts on functions by directional differentiation. Coordinates give a basis partial_i, but a different chart changes the components by the Jacobian. The vector is the operator, not the list of numbers.

Routing check: if a problem asks for first-order behavior of a map, use dF_p. If it asks for comparing vectors at different points, tangent spaces alone are not enough; a connection or ambient identification is being assumed.

## Nonexamples And Failure Modes

A vector in the ambient R^n is not automatically tangent to a submanifold. Tangent spaces at different points are not canonically the same unless extra structure identifies them.

## Study Routine

A reliable way to study this chapter is to keep three columns on the page. In the first column, write the geometric object and the base point or domain. In the second column, write the coordinate expression or algebraic test. In the third column, write the invariant conclusion. For this chapter the three recurring entries are `derivations`, `curves`, and `differentials`. The point of the table is to stop formulas from floating away from the geometry they represent.

When reading a proof, underline the exact hypothesis that permits the main theorem or construction. If the proof uses `derivations`, identify where it is introduced. If it uses `curves`, identify the computation that verifies it. If it uses `differentials`, state whether it is a definition, a theorem output, or a continuation structure. This habit catches most false applications.

When solving exercises, finish with a one-sentence diagnostic: what would break if the main hypothesis were removed? This diagnostic is often more valuable than the computation itself, because it tells the learner why the chapter exists.

## Exercises

1. Compute T_pS^2 at p=(0,0,1).
2. Find the tangent plane to x^2+y^2-z=0 at (1,0,1).
3. Prove d(G o F)_p=dG_{F(p)} o dF_p using curves.
4. Evaluate a partial_x+b partial_y on f=x^2y at (1,3).
5. Explain why df_p=0 means p is critical for f.

## Source Notes

Source lane: `differential-geometry-source-notes section-tangent-spaces`. This chapter uses the lane for topic boundaries only and gives independent worked mathematics.

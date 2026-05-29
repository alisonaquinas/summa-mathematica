---
title: Submanifolds And Regular Values
status: drafted
sources:
  - differential-geometry-source-notes section-submanifolds-and-regular-values
kg_deps: []
exports:
  - def:differential-geometry-submanifolds-and-regular-values
  - thm:differential-geometry-submanifolds-and-regular-values
---

<!-- markdownlint-disable MD028 -->

## Question

How can a rank computation prove that a constraint set is a smooth manifold?

## Learning Targets

- Use immersions as a load-bearing idea in examples and checks.
- Use submersions as a load-bearing idea in examples and checks.
- Use regular value theorem as a load-bearing idea in examples and checks.
- Connect coordinate computations to geometric meaning.
- Diagnose one boundary case where the chapter tool does not apply.

## Prerequisites

Use the book prerequisites: calculus, linear algebra, and topology. The prose is clean-room synthesis from the indexed source lane and does not use restricted source caches.

## Motivation

Submanifolds often arrive as equations or parametrizations. Rank tests prevent visual guesses from being mistaken for smooth structure. Immersions control parametrized objects, submersions control level-set equations, and regular values turn a derivative computation into a manifold theorem.

## Core Definitions

> [!def] Submanifolds And Regular Values Core Object {#def:differential-geometry-submanifolds-and-regular-values}
> An immersion has injective differential, a submersion has surjective differential, and a regular value y of f is one where df_p is surjective for every p in f^{-1}(y). An embedded submanifold is locally a coordinate plane inside the ambient chart.

> [!thm] Submanifolds And Regular Values Working Test {#thm:differential-geometry-submanifolds-and-regular-values}
> If y is a regular value of f:M->N, then f^{-1}(y) is an embedded submanifold of dimension dim M - dim N, with tangent space ker df_p.

## Working Method

1. Decide whether the object is parametrized or cut out by equations.
2. For parametrizations, test injective rank.
3. For level sets, test surjective rank on the level set.
4. Use the dimension count only after the rank test passes.
5. Analyze rank-drop points separately.

## Worked Example

> [!ex] Sphere From A Regular Value {#ex:differential-geometry-submanifolds-and-regular-values}
> Problem: Prove that S^n is a smooth submanifold of R^{n+1}.
> Setup: Let F(x)=||x||^2 and use S^n=F^{-1}(1).
> Steps:
> 1. Compute dF_x(v)=2 x dot v.
> 2. For x in S^n, choose v=x to get dF_x(v)=2.
> 3. Thus dF_x is onto R at every point of the level set.
> 4. Apply the regular value theorem and compute the tangent kernel.
> Answer: S^n is an n-dimensional embedded submanifold and T_xS^n={v: x dot v=0}.
> Check: The value 0 is not regular for F because dF_0=0, so the theorem does not certify that level.

## Second Example

The cusp gamma(t)=(t^2,t^3) has derivative (2t,3t^2), which vanishes at 0. It is not an immersion there. The circle parametrization (cos t,sin t) is an immersion but not an embedding from R because it is periodic.

## Teaching Details

The sphere example should be read as a four-line proof pattern. Choose a defining map, compute its differential, prove surjectivity on the level set, and only then announce the submanifold and its dimension. The tangent-space formula is not an extra trick: it is the kernel part of the same calculation.

For F(x)=||x||^2, the derivative dF_x(v)=2 x dot v is a linear map from R^{n+1} to R. Such a map is surjective exactly when it is not the zero map. On the unit sphere x is nonzero, and v=x proves the derivative is not zero. At x=0 this proof fails for the right reason.

Compare this with parametrized curves. The cusp (t^2,t^3) has a visible point where the derivative vanishes. The regular value theorem catches the same kind of failure for equations rather than parametrizations. The common theme is rank.

Routing check: use this chapter when a subset is being certified as a manifold. Once the manifold is certified and the question is about vectors, forms, length, or curvature, move forward to the later chapter that supplies that structure.

## Nonexamples And Failure Modes

Dimension counting before rank checking is unsafe. The set xy=0 has one equation in R^2, but the origin is singular because the gradient vanishes there.

## Study Routine

A reliable way to study this chapter is to keep three columns on the page. In the first column, write the geometric object and the base point or domain. In the second column, write the coordinate expression or algebraic test. In the third column, write the invariant conclusion. For this chapter the three recurring entries are `immersions`, `submersions`, and `regular value theorem`. The point of the table is to stop formulas from floating away from the geometry they represent.

When reading a proof, underline the exact hypothesis that permits the main theorem or construction. If the proof uses `immersions`, identify where it is introduced. If it uses `submersions`, identify the computation that verifies it. If it uses `regular value theorem`, state whether it is a definition, a theorem output, or a continuation structure. This habit catches most false applications.

When solving exercises, finish with a one-sentence diagnostic: what would break if the main hypothesis were removed? This diagnostic is often more valuable than the computation itself, because it tells the learner why the chapter exists.

## Exercises

1. Prove that x^2+y^2=1 in R^3 is a cylinder submanifold and compute its tangent plane.
2. Find where f(x,y)=x^2-y^2 has 0 as a regular value.
3. Give an immersion that is not an embedding.
4. Explain why rank is local and one-to-one behavior is global.
5. Use det^{-1}(R without 0) to explain why GL(n) is open in matrix space.

## Source Notes

Source lane: `differential-geometry-source-notes section-submanifolds-and-regular-values`. This chapter uses the lane for topic boundaries only and gives independent worked mathematics.

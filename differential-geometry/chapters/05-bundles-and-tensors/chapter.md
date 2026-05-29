---
title: Bundles And Tensors
status: drafted
sources:
  - differential-geometry-source-notes section-bundles-and-tensors
kg_deps: []
exports:
  - def:differential-geometry-bundles-and-tensors
  - thm:differential-geometry-bundles-and-tensors
---

<!-- markdownlint-disable MD028 -->

## Question

How do tangent spaces, cotangent spaces, and multilinear data vary smoothly?

## Learning Targets

- Use vector bundles as a load-bearing idea in examples and checks.
- Use sections as a load-bearing idea in examples and checks.
- Use tensor fields as a load-bearing idea in examples and checks.
- Connect coordinate computations to geometric meaning.
- Diagnose one boundary case where the chapter tool does not apply.

## Prerequisites

Use the book prerequisites: calculus, linear algebra, and topology. The prose is clean-room synthesis from the indexed source lane and does not use restricted source caches.

## Motivation

Bundles package pointwise vector spaces into smooth families. Sections are the smooth choices of one vector in each fiber. Tensor fields, metrics, forms, and vector fields are all sections of suitable bundles, so bundle language prevents pointwise linear algebra from losing its smooth dependence on p.

## Core Definitions

> [!def] Bundles And Tensors Core Object {#def:differential-geometry-bundles-and-tensors}
> A rank r vector bundle pi:E->M has r-dimensional fibers and local trivializations over M. A section s has pi o s=id_M. A tensor field is a smooth section of a tensor bundle built from TM and T*M.

> [!thm] Bundles And Tensors Working Test {#thm:differential-geometry-bundles-and-tensors}
> In a local frame, a section is smooth exactly when its component functions are smooth and transform by the transition functions on overlaps.

## Working Method

1. Identify base, total space, projection, and fiber type.
2. Choose a local frame.
3. Write sections in components.
4. Check component smoothness.
5. Verify the overlap transformation rule.

## Worked Example

> [!ex] Tangent Bundle Of The Circle {#ex:differential-geometry-bundles-and-tensors}
> Problem: Describe TS^1 and a smooth section.
> Setup: For p=(x,y) in S^1 define X_p=(-y,x).
> Steps:
> 1. The fiber over p is T_pS^1={v: p dot v=0}.
> 2. Compute p dot X_p=x(-y)+y x=0.
> 3. Thus X_p lies in the correct fiber for every p.
> 4. Its components are smooth restrictions of polynomial functions.
> Answer: TS^1 is a rank-one vector bundle and X is a nowhere-zero smooth section.
> Check: A local product description does not imply every bundle is globally a product.

## Second Example

On R^2, g=dx tensor dx+dy tensor dy takes v=(a,b), w=(c,d) to ac+bd. The matrix [[1,0],[0,1]] is only a coordinate representation of the tensor.

## Teaching Details

The tangent bundle of S^1 is a simple way to separate fibers from the total space. The fiber over p is one tangent line. The total space is the union of all those lines with their base points remembered. A section does not choose a free-floating vector; it chooses one vector in the correct fiber over each p.

The field X_p=(-y,x) demonstrates the two checks every section needs. First, it lands in the right fiber because p dot X_p=0. Second, it varies smoothly because its ambient coordinate functions are smooth restrictions. Both checks matter. A formula with smooth components is still wrong if it lands in the wrong fiber.

Tensor fields add slot discipline. A covector eats a vector. A metric eats two vectors. A 2-form eats two vectors and changes sign when the inputs swap. Local matrices and component arrays are only representations of these slot operations.

Routing check: use bundles when objects vary over M. Use tensor language when the operation is multilinear at each point. Move to forms when the tensors are alternating and meant for pullback or integration.

## Nonexamples And Failure Modes

Components alone are not tensors unless they transform correctly. Local triviality is not global triviality; the Mobius band is the standard warning.

## Study Routine

A reliable way to study this chapter is to keep three columns on the page. In the first column, write the geometric object and the base point or domain. In the second column, write the coordinate expression or algebraic test. In the third column, write the invariant conclusion. For this chapter the three recurring entries are `vector bundles`, `sections`, and `tensor fields`. The point of the table is to stop formulas from floating away from the geometry they represent.

When reading a proof, underline the exact hypothesis that permits the main theorem or construction. If the proof uses `vector bundles`, identify where it is introduced. If it uses `sections`, identify the computation that verifies it. If it uses `tensor fields`, state whether it is a definition, a theorem output, or a continuation structure. This habit catches most false applications.

When solving exercises, finish with a one-sentence diagnostic: what would break if the main hypothesis were removed? This diagnostic is often more valuable than the computation itself, because it tells the learner why the chapter exists.

## Exercises

1. Write the coordinate frame and coframe on R^n.
2. Show X_p=(-y,x) is nowhere zero on S^1.
3. Evaluate alpha=x dy on 3 partial_x+4 partial_y at (2,5).
4. Explain why a smooth function is a section of M x R.
5. State the slot type of a metric, vector field, and 2-form.

## Source Notes

Source lane: `differential-geometry-source-notes section-bundles-and-tensors`. This chapter uses the lane for topic boundaries only and gives independent worked mathematics.

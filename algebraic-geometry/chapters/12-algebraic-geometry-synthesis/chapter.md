---
title: Algebraic Geometry Synthesis
status: drafted
sources:
  - algebraic-geometry-source-notes section-algebraic-geometry-synthesis
kg_deps: []
exports:
  - def:algebraic-geometry-algebraic-geometry-synthesis
  - thm:algebraic-geometry-algebraic-geometry-synthesis
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How should a learner route an algebraic-geometry problem through varieties, schemes, divisors, cohomology, curves, toric methods, or moduli?

## Objections

One objection says all algebraic geometry problems should start from schemes.

Another objection says concrete variety computations are enough and later language is optional.

## On The Contrary

Good routing is evidence-based. Use the smallest language that preserves the data the problem actually needs.

## Main Answer

> [!def] Algebraic Geometry Synthesis Core Object {#def:algebraic-geometry-algebraic-geometry-synthesis}
> This chapter studies variety-scheme routing, cohomology workflow, continuation map. The objects are chosen so equations, functions, local data, and route choices remain visible in the same proof.
> Variety-scheme routing chooses the language that preserves relevant data.
> A cohomology workflow names sheaf, cover or theorem, degree, and interpretation.
> A continuation map records what theorem, hypothesis, or adjacent subject is needed next.
> A synthesis solution explains why its route is necessary, not just what vocabulary it uses.

> [!thm] Algebraic Geometry Synthesis Working Test {#thm:algebraic-geometry-algebraic-geometry-synthesis}
> A synthesis answer is complete when it names the object, data to preserve, allowed maps, invariant or theorem, boundary case, and continuation route if hypotheses are missing.
> [!proof]
> The listed hypotheses are exactly the data used by the chapter methods. If one is missing, the conclusion either weakens or routes to another chapter.

### Core Route

Start with the data. Polynomial equations over an algebraically closed field with reduced point-set behavior often route to affine or projective varieties. Nilpotents, prime ideals, arithmetic bases, families, and gluing route to schemes.
Next identify the operation. Maps by regular functions route to morphisms; denominator formulas route to rational maps; dimension and singularity questions route to tangent spaces, local rings, and Jacobians.
If codimension-one zeros and poles appear, route to divisors and line bundles. If global sections or obstructions appear, route to sheaf cohomology. If the object is a smooth projective curve, test whether Riemann-Roch converts the problem into a degree-genus computation.
For combinatorial torus actions, route to toric geometry. For parameter spaces, degenerations, and cycle counting, route to Hilbert schemes, moduli, and Chow groups. The continuation map is a list of what extra hypotheses must be learned before using advanced theorems.

### Proof And Computation Pattern

1. Ask whether point sets lose information; if yes, use schemes.
2. Ask whether formulas are global; if no, use rational maps or sheaves.
3. Ask whether local-to-global failure appears; if yes, use cohomology.
4. Ask whether family or degeneration behavior matters; if yes, use moduli language.

### Worked Examples

> [!example] Route the task: compare `k[x]/(x)` and `k[x]/(x^2)` geometrically. {#ex:ag-synthesis-nilpotent-route}
> **Problem.** Route the task: compare `k[x]/(x)` and `k[x]/(x^2)` geometrically.
> **Setup.** Both have the same classical closed point but different rings.
> **Steps.**
> 1. Classical varieties replace ideals by radicals.
> 2. The nilpotent in `k[x]/(x^2)` would disappear.
> 3. Schemes keep the local ring.
> **Answer.** Route to schemes and `Spec`, not classical affine varieties alone.
> **Check.** The deciding evidence is nilpotent structure.

> [!example] Route the task: compute functions on a smooth projective curve with poles bounded by `D`. {#ex:ag-synthesis-curve-divisor-route}
> **Problem.** Route the task: compute functions on a smooth projective curve with poles bounded by `D`.
> **Setup.** The phrase poles bounded by `D` names `L(D)`.
> **Steps.**
> 1. Divisors encode allowed poles.
> 2. Line bundles identify `L(D)=H^0(O(D))`.
> 3. Riemann-Roch may compute the dimension.
> **Answer.** Route through divisors, sheaf cohomology, then curves and Riemann-Roch.
> **Check.** A plane equation alone is not the active tool.

> [!example] Route the task: decide smoothness from a fan. {#ex:ag-synthesis-toric-route}
> **Problem.** Route the task: decide smoothness from a fan.
> **Setup.** Fan and lattice data are explicit.
> **Steps.**
> 1. Identify cones and primitive ray generators.
> 2. Check whether each cone extends to a lattice basis.
> 3. Translate the result back to toric variety smoothness.
> **Answer.** Route to toric varieties with lattice-basis smoothness test.
> **Check.** The computation is combinatorial but the conclusion is geometric.

## Common Failure Modes

- Starting with schemes when classical varieties already solve the problem clearly.
- Staying with varieties after nilpotents or nonclosed points become load-bearing.
- Invoking cohomology without naming a sheaf.
- Using moduli language for a single object with no family or equivalence problem.

## Practice Directions

- Route a problem asking for `V(I)` and `k[x,y]/I(X)` over algebraically closed `k`.
- Route a problem asking for the fiber over prime `(p)` of a scheme over `Spec Z`.
- What must be named before computing sheaf cohomology?
- Route a smooth projective curve problem asking for `dim L(D)`.
- Build a continuation map for a problem about compactifying families of curves.

## Replies

To the first objection: the chapter language is needed when the named data changes valid arguments, not when it is decorative.

To the second objection: the concrete calculation remains central, but the route records which hypotheses make it legitimate.

## Source Notes

- Primary index: `docs/algebraic-geometry-source-notes.md`.
- Source cache family: `sources/algebraic-geometry/`.
- Rights posture: clean-room synthesis only; no restricted source prose copied.

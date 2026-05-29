---
title: Sheaf Cohomology
status: drafted
sources:
  - algebraic-geometry-source-notes section-sheaf-cohomology
kg_deps: []
exports:
  - def:algebraic-geometry-sheaf-cohomology
  - thm:algebraic-geometry-sheaf-cohomology
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does sheaf cohomology measure the gap between local solutions and global objects?

## Objections

One objection says a sheaf is already local-to-global data, so cohomology should be unnecessary.

Another objection says Cech cocycles are only formal symbols.

## On The Contrary

Sheaves can glue local sections only when compatibility obstructions vanish. Cohomology stores those obstructions and their dualities.

## Main Answer

> [!def] Sheaf Cohomology Core Object {#def:algebraic-geometry-sheaf-cohomology}
> This chapter studies Cech cohomology, coherent sheaves, Serre duality. The objects are chosen so equations, functions, local data, and route choices remain visible in the same proof.
> Cech cohomology computes cochains on covers and quotients cocycles by coboundaries.
> Coherent sheaves are locally finitely presented module-like sheaves.
> Affine vanishing is the key computational simplifier for quasi-coherent sheaves.
> Serre duality identifies certain cohomology groups with dual spaces of sections.

> [!thm] Sheaf Cohomology Working Test {#thm:algebraic-geometry-sheaf-cohomology}
> A cohomology solution is complete when it names the sheaf, cover, cochain degree, differential or vanishing theorem, and the geometric meaning of the resulting group.
> [!proof]
> The listed hypotheses are exactly the data used by the chapter methods. If one is missing, the conclusion either weakens or routes to another chapter.

### Core Route

A sheaf assigns data to open sets with restriction maps and a gluing axiom. Cohomology begins when locally compatible data fails to come from one global section.
For an open cover `U_i`, Cech `0`-cochains are sections on each `U_i`; `1`-cochains are sections on overlaps. A `1`-cocycle records compatible overlap data, and a coboundary records data coming from changing local choices.
Coherent sheaves are the algebraic-geometric sheaves locally presented by finite modules. On affine schemes, higher cohomology of quasi-coherent sheaves vanishes, which makes affine covers computationally powerful.
Serre duality, in its curve form, pairs `H^1(C,L)` with the dual of `H^0(C,K tensor L^{-1})`. It turns an obstruction group into a space of differential forms with prescribed twisting.

### Proof And Computation Pattern

1. Choose an affine open cover when possible.
2. Write local sections and overlap restrictions.
3. Identify cocycle and coboundary conditions.
4. Use affine vanishing, long exact sequences, or duality to compute unknown groups.

### Worked Examples

> [!example] Set up Cech cochains for `O` on `P^1` with standard cover `U_0,U_1`. {#ex:ag-cech-p1-cover}
> **Problem.** Set up Cech cochains for `O` on `P^1` with standard cover `U_0,U_1`.
> **Setup.** `U_0` and `U_1` are affine lines; overlap is `G_m`.
> **Steps.**
> 1. `C^0=O(U_0) plus O(U_1)`.
> 2. `C^1=O(U_0 cap U_1)`.
> 3. The differential sends `(s_0,s_1)` to `s_1-s_0` on the overlap.
> **Answer.** The first Cech complex is `O(U_0) plus O(U_1) -> O(G_m)`.
> **Check.** The cover turns sheaf cohomology into algebra on rings of functions.

> [!example] What is `H^1(A^1_k,O)`? {#ex:ag-affine-vanishing}
> **Problem.** What is `H^1(A^1_k,O)`?
> **Setup.** `A^1_k` is affine and `O` is quasi-coherent.
> **Steps.**
> 1. Use affine vanishing.
> 2. Higher cohomology of quasi-coherent sheaves on affine schemes is zero.
> 3. Degree `1` is higher.
> **Answer.** `H^1(A^1_k,O)=0`.
> **Check.** This is a theorem input, not a Cech calculation by guess.

> [!example] Use Serre duality orientation to read `H^1(P^1,O)`. {#ex:ag-serre-duality-p1}
> **Problem.** Use Serre duality orientation to read `H^1(P^1,O)`.
> **Setup.** The canonical bundle on `P^1` is `O(-2)`.
> **Steps.**
> 1. Duality pairs `H^1(O)` with `H^0(K)` dual.
> 2. `K=O(-2)` has no nonzero global sections.
> 3. Therefore the dual vector space is zero.
> **Answer.** `H^1(P^1,O)=0`.
> **Check.** For higher genus curves this group need not vanish.

## Common Failure Modes

- Computing Cech groups without specifying a cover.
- Treating local sections as global sections.
- Using affine vanishing on non-affine schemes.
- Invoking Serre duality without proper smooth hypotheses.

## Practice Directions

- What is a Cech `1`-cochain for a two-open cover?
- State `H^i(Spec A,F)` for `i>0` and quasi-coherent `F`.
- What does a `1`-cocycle measure?
- When should a line-bundle problem route here?
- Use Serre duality orientation to explain why canonical divisors matter on curves.

## Replies

To the first objection: the chapter language is needed when the named data changes valid arguments, not when it is decorative.

To the second objection: the concrete calculation remains central, but the route records which hypotheses make it legitimate.

## Source Notes

- Primary index: `docs/algebraic-geometry-source-notes.md`.
- Source cache family: `sources/algebraic-geometry/`.
- Rights posture: clean-room synthesis only; no restricted source prose copied.

---
title: Planarity
status: tested
sources:
  - graph-theory-combinatorics-repo-derived §9
kg_deps:
  def:graph-theory-combinatorics-planarity: []
  thm:graph-theory-combinatorics-planarity-test:
    - def:graph-theory-combinatorics-planarity
  thm:graph-theory-combinatorics-planarity-method:
    - def:graph-theory-combinatorics-planarity
exports:
  - def:graph-theory-combinatorics-planarity
  - thm:graph-theory-combinatorics-planarity-test
  - thm:graph-theory-combinatorics-planarity-method
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

When can a graph be drawn in the plane without edge crossings, and what can faces prove?

## Objections

1. A crossed drawing can be mistaken for nonplanarity.
2. Euler's formula can be applied without connectedness or face data.
3. Euler edge bounds can be mistaken for complete planarity tests.

## On The Contrary

A reliable solution begins by naming the object, the hypotheses, and the certificate the final line must provide.

## Main Answer

> [!def] Planarity Core Definition {#def:graph-theory-combinatorics-planarity}
> A graph is planar if it has some drawing in the plane with edges meeting only at common endpoints; a plane graph is a particular crossing-free embedding with faces.

> [!thm] Planarity Main Theorem {#thm:graph-theory-combinatorics-planarity-test}
> If a connected plane graph has v vertices, e edges, and f faces, then `v-e+f=2`.
> [!proof]
> Start with a tree embedding, where `e=v-1` and there is one face, so `v-e+f=2`. Adding one edge inside a face creates exactly one new face and increases e by one, leaving `v-e+f` unchanged. Repeat until all edges of the connected plane graph are present.

> [!thm] Planarity Method Check {#thm:graph-theory-combinatorics-planarity-method}
> A method is valid only when its output certificate proves the requested direction.
> [!proof]
> The final certificate must imply the claim. A construction, obstruction, equality, upper bound, lower bound, or existence proof has a specific logical direction; using the wrong type leaves a gap.

Load-bearing ideas:

- Planar means some crossing-free drawing exists.
- Faces belong to a chosen plane embedding.
- For simple planar graphs with `v>=3`, `e<=3v-6`.
- If the graph is triangle-free and planar with `v>=3`, then `e<=2v-4`.
- `K_5` and `K_{3,3}` are the standard early obstructions.

Teaching development:

Euler's formula is a face-counting identity, not just an edge bound. The inequality `e<=3v-6` follows because every face has length at least 3 and each edge borders at most two face-sides.

For disconnected plane graphs with c components, the adjusted formula is `v-e+f=1+c`. A chapter proof should not silently use the connected form on disconnected graphs.

Euler bounds do not decide every case. Some nonplanar graphs pass simple edge-count tests; Kuratowski's theorem supplies a full obstruction statement using subdivisions of `K_5` and `K_{3,3}`.

A structural picture for the workflow:

```mermaid
graph LR
  a((a)) --- b((b)) --- c((c)) --- d((d)) --- a
  a --- c
```

Worked examples:

> [!example] Use Euler's bound on `K_5`. {#ex:09-planarity-planarity-k5}
> **Problem.** Use Euler's bound on `K_5`.
>
> **Setup.** `v=5`, `e=10`; a simple planar graph would need `e<=3v-6=9`.
>
> **Answer.** `K_5` is nonplanar.
>
> **Check.** The edge bound is enough here.

> [!example] Use the triangle-free planar bound on `K_{3,3}`. {#ex:09-planarity-planarity-k33}
> **Problem.** Use the triangle-free planar bound on `K_{3,3}`.
>
> **Setup.** `v=6`, `e=9`; triangle-free planar would need `e<=2v-4=8`.
>
> **Answer.** `K_{3,3}` is nonplanar.
>
> **Check.** Bipartite graphs have no odd cycles, hence no triangles.

> [!example] A connected plane graph has `v=8`, `e=11`. How many faces? {#ex:09-planarity-planarity-faces}
> **Problem.** A connected plane graph has `v=8`, `e=11`. How many faces?
>
> **Setup.** Use `v-e+f=2`.
>
> **Answer.** `f=5`.
>
> **Check.** Connectedness is included.

> [!example] A graph has `v=6`, `e=8`. Is it planar? {#ex:09-planarity-planarity-boundary}
> **Problem.** A graph has `v=6`, `e=8`. Is it planar?
>
> **Setup.** The simple Euler bound gives `8<=12`, so no obstruction.
>
> **Answer.** The bound alone does not decide.
>
> **Check.** Need an embedding or a stronger obstruction.

## Teaching Audit Deepening

The 2026-05-28 teaching audit asked this chapter to move beyond primer coverage. The examples below add one proof certificate and one procedural workflow with the checks a student must learn to perform.

> [!example] Planar edge bound {#ex:09-planarity-audit-proof}
> **Problem.** Prove that a simple connected planar graph with v>=3 has e<=3v-6.
>
> **Setup.** Use Euler formula and face-edge incidence.
>
> **Steps.**
> 1. Every face has length at least 3.
> 2. Thus 3f<=2e.
> 3. Combine with v-e+f=2 and rearrange.
>
> **Answer.** e<=3v-6.
> **Check.** The simple-graph hypothesis prevents length-2 faces.

> [!example] Inconclusive Euler test {#ex:09-planarity-audit-procedure}
> **Problem.** Explain why K_3,3 needs the triangle-free bound.
>
> **Setup.** The ordinary planar bound is too weak.
>
> **Steps.**
> 1. Record v=6 and e=9.
> 2. The bound e<=3v-6 gives 9<=12.
> 3. Use bipartiteness to apply e<=2v-4=8.
>
> **Answer.** K_3,3 is nonplanar because 9>8.
> **Check.** The certificate is an obstruction, not a drawing.

## Working Method

1. Classify the object and the requested certificate.
1. State the hypotheses before using a theorem or formula.
1. Compute or construct with labels, order, and boundary cases visible.
1. Verify that the certificate proves the requested direction.
1. Test a small case or known obstruction.

## Common Failure Mode

The recurring failure is a type mismatch: a computation is correct, but it proves a different claim. Repair it by naming the certificate type before the final line.

## Replies

Formula lists are secondary to object models. Theorem names are useful only with hypotheses. Boundary cases are part of the proof, because they expose hidden assumptions.

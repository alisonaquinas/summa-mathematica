---
title: Scheme Morphisms
status: drafted
sources:
  - algebraic-geometry-source-notes section-scheme-morphisms
kg_deps: []
exports:
  - def:algebraic-geometry-scheme-morphisms
  - thm:algebraic-geometry-scheme-morphisms
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do schemes move relative to a base, and how do fiber products, separatedness, and properness control that movement?

## Objections

One objection says a morphism of schemes is just a continuous map.

Another objection says fiber products are categorical decoration.

## On The Contrary

Scheme morphisms carry topology and local rings. Fiber products are the mechanism for base change, fibers, intersections, and families.

## Main Answer

> [!def] Scheme Morphisms Core Object {#def:algebraic-geometry-scheme-morphisms}
> This chapter studies fiber products, separated maps, proper maps. The objects are chosen so equations, functions, local data, and route choices remain visible in the same proof.
> Scheme morphisms reverse ring maps on affine charts.
> Fiber products encode pullback over a base.
> Separatedness is tested by the diagonal morphism.
> Properness is stable under base change and captures algebraic compactness.

> [!thm] Scheme Morphisms Working Test {#thm:algebraic-geometry-scheme-morphisms}
> A morphism problem is complete when it states the base scheme, computes affine tensor products for fiber products when possible, and checks diagonal or universal closedness hypotheses before using separated or proper language.
> [!proof]
> The listed hypotheses are exactly the data used by the chapter methods. If one is missing, the conclusion either weakens or routes to another chapter.

### Core Route

An affine morphism `Spec B -> Spec A` is induced by a ring map `A -> B`, reversing arrows. General morphisms glue these affine descriptions and include maps of structure sheaves.
Given `X -> S` and `Y -> S`, the fiber product `X x_S Y` represents pairs of compatible points over the same base point. In affine form, `Spec B x_Spec A Spec C = Spec(B tensor_A C)`.
A morphism is separated when the diagonal `X -> X x_S Y` is a closed immersion. This generalizes Hausdorff-like uniqueness.
A morphism is proper when it behaves like a compact map in algebraic geometry: finite type, separated, and universally closed. Projective morphisms are the main first examples.

### Proof And Computation Pattern

1. Reduce to affine charts for explicit fiber products.
2. Use tensor products over the base ring, not over the ground field unless the base is `Spec k`.
3. For separatedness, examine the diagonal.
4. For properness in first examples, route through projective morphisms or finite morphisms.

### Worked Examples

> [!example] Compute `A^1_k x_Spec k A^1_k`. {#ex:ag-fiber-product-affine}
> **Problem.** Compute `A^1_k x_Spec k A^1_k`.
> **Setup.** `A^1_k=Spec k[x]`.
> **Steps.**
> 1. Use affine fiber product.
> 2. Compute `k[x] tensor_k k[y] congruent k[x,y]`.
> 3. Take spectrum.
> **Answer.** The product is `A^2_k`.
> **Check.** The tensor product is over the base ring `k`.

> [!example] Compute the fiber of `A^1_Z -> Spec Z` over `(p)`. {#ex:ag-fiber-over-point}
> **Problem.** Compute the fiber of `A^1_Z -> Spec Z` over `(p)`.
> **Setup.** `A^1_Z=Spec Z[x]` and residue field at `(p)` is `F_p`.
> **Steps.**
> 1. Fiber is `Spec Z[x] x_Spec Z Spec F_p`.
> 2. Tensor gives `Z[x] tensor_Z F_p congruent F_p[x]`.
> 3. Take spectrum.
> **Answer.** The fiber is `A^1_Fp`.
> **Check.** Fibers change the ground field.

> [!example] Why is `P^n_k -> Spec k` treated as proper? {#ex:ag-projective-proper}
> **Problem.** Why is `P^n_k -> Spec k` treated as proper?
> **Setup.** Projective morphisms are standard proper examples.
> **Steps.**
> 1. `P^n_k` is projective over `k`.
> 2. Projective morphisms are proper.
> 3. Properness supplies closed-image and compactness-like behavior.
> **Answer.** `P^n_k` is proper over `k`.
> **Check.** Affine space `A^n_k` is not proper over `k` for `n>0`.

## Common Failure Modes

- Tensoring over the wrong base.
- Forgetting that fibers use residue fields.
- Calling a map proper because the source is familiar.
- Using separatedness without checking the diagonal or a known theorem.

## Practice Directions

- Compute `Spec B x_Spec A Spec C` for rings `A -> B`, `A -> C`.
- Find the fiber of `Spec k[x] -> Spec k[t]` from `t -> x^2` over `t=a`.
- Why is base choice part of a fiber product?
- State the diagonal test for separatedness.
- Explain why properness is the scheme analogue of compactness but not identical to topological compactness.

## Replies

To the first objection: the chapter language is needed when the named data changes valid arguments, not when it is decorative.

To the second objection: the concrete calculation remains central, but the route records which hypotheses make it legitimate.

## Source Notes

- Primary index: `docs/algebraic-geometry-source-notes.md`.
- Source cache family: `sources/algebraic-geometry/`.
- Rights posture: clean-room synthesis only; no restricted source prose copied.

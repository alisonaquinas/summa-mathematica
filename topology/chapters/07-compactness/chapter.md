---
title: Compactness
status: tested
sources:
  - topology-repo-derived compactness lane
kg_deps:
  def:topology-compactness: []
  def:topology-open-cover:
    - def:topology-compactness
  def:topology-limit-point-compact:
    - def:topology-compactness
  def:topology-locally-compact:
    - def:topology-compactness
  def:topology-tychonoff:
    - def:topology-compactness
  thm:topology-closed-subset-compact:
    - def:topology-compactness
    - def:topology-open-cover
    - def:topology-limit-point-compact
    - def:topology-locally-compact
    - def:topology-tychonoff
  thm:topology-compact-image:
    - def:topology-compactness
    - def:topology-open-cover
    - def:topology-limit-point-compact
    - def:topology-locally-compact
    - def:topology-tychonoff
  thm:topology-compact-hausdorff-closed:
    - def:topology-compactness
    - def:topology-open-cover
    - def:topology-limit-point-compact
    - def:topology-locally-compact
    - def:topology-tychonoff
  thm:topology-finite-product-compact:
    - def:topology-compactness
    - def:topology-open-cover
    - def:topology-limit-point-compact
    - def:topology-locally-compact
    - def:topology-tychonoff
exports:
  - def:topology-compactness
  - def:topology-open-cover
  - def:topology-limit-point-compact
  - def:topology-locally-compact
  - def:topology-tychonoff
  - thm:topology-closed-subset-compact
  - thm:topology-compact-image
  - thm:topology-compact-hausdorff-closed
  - thm:topology-finite-product-compact
  - thm:topology-compactness-test

---
<!-- markdownlint-disable MD028 MD029 -->

## Question

How does topology express finite control over arbitrary open covers?

## Objections

One objection says compact means closed and bounded.

Another objection says sequential compactness is always the definition.

## On The Contrary

General compactness is the open-cover property. Metric shortcuts require hypotheses.

## Main Answer

> [!def] Compactness {#def:topology-compactness}
> Every open cover has a finite subcover.

> [!def] Open Cover {#def:topology-open-cover}
> An open cover is a family of open sets whose union contains the space.

> [!def] Limit Point Compact {#def:topology-limit-point-compact}
> Every infinite subset has a limit point in the space.

> [!def] Locally Compact {#def:topology-locally-compact}
> In the convention used here, each point has an open neighborhood whose closure is compact.

> [!def] Tychonoff Context {#def:topology-tychonoff}
> Any product of compact spaces is compact in the product topology; the theorem is not a statement about the box topology.

Compactness means finite extraction from arbitrary open covers. Heine-Borel says closed and bounded works in Euclidean spaces, not in arbitrary topological spaces.

Core theorems make compactness powerful: closed subsets of compact spaces are compact, continuous images of compact spaces are compact, and compact subsets of Hausdorff spaces are closed. Together they imply the compact-Hausdorff homeomorphism theorem.

Sequential compactness and limit-point compactness agree with compactness in many metric settings but are not definitions in general topology. A compact space need not be best studied by sequences unless countability or metric hypotheses are present. Limit-point compactness says every infinite subset accumulates somewhere; sequential compactness says every sequence has a convergent subsequence. Outside metric-like settings these are separate tools.

Local compactness is also convention-sensitive. Some texts ask for a compact neighborhood; in Hausdorff settings this is often equivalent to having a neighborhood basis with compact closures. This book uses the open-neighborhood-with-compact-closure form because it supports one-point compactification and compact-Hausdorff arguments cleanly.

Finite product compactness is elementary; arbitrary product compactness is Tychonoff and belongs to product topology. A compactness proof should name whether it is extracting a finite subcover directly, passing compactness through a continuous map, using Hausdorff closedness, or invoking a product theorem.

Use examples to route the theorem. `(0,1)` is locally compact in the usual topology because each point has a small open interval with compact closed interval closure inside `(0,1)`, but it is not compact because the cover `(1/n,1)` has no finite subcover. In a metric compactness problem, sequences may be allowed after the metric theorem is known; in a general quotient or product problem, return to open covers or named compactness transfer.

### Theorem Tools

> [!thm] Closed Subset Compact {#thm:topology-closed-subset-compact}
> A closed subset of a compact space is compact.
> [!proof]
> Add the open complement to a cover of the closed subset and use compactness of the whole space.

> [!thm] Compact Image {#thm:topology-compact-image}
> Continuous images of compact spaces are compact.
> [!proof]
> Pull the cover back, choose finitely many upstairs, then push the selected cover members down.

> [!thm] Compact Subset Hausdorff Closed {#thm:topology-compact-hausdorff-closed}
> Compact subsets of Hausdorff spaces are closed.
> [!proof]
> Fix `x notin K`. For each `y in K`, choose disjoint neighborhoods `U_y` of `x` and `V_y` of `y`. Compactness gives finitely many `V_y` covering `K`. Intersect the corresponding finitely many `U_y`; this open neighborhood of `x` misses `K`, so the complement of `K` is open.

> [!thm] Finite Product Compact {#thm:topology-finite-product-compact}
> Finite products of compact spaces are compact.
> [!proof]
> Use the tube lemma for two factors and induction.

> [!thm] Compactness Verification Test {#thm:topology-compactness-test}
> A compactness solution is complete only after it states the cover or compactness theorem being used, checks closedness, Hausdorffness, continuity, product topology, or metric hypotheses as needed, and avoids replacing open covers by sequences unless the space permits it.
> [!proof]
> Open-cover compactness is the governing definition. The standard transfer theorems have explicit hypotheses, and sequence-based shortcuts are justified only after metric or countability assumptions are present.

### Worked Examples

> [!example] Closed Subset Compact {#ex:closed-subset-compact}
> **Problem.** Prove closed subsets of compact spaces are compact.
> **Setup.** Use an arbitrary subspace-open cover.
> **Steps.**
> 1. Lift cover members to opens in `X`.
> 2. Add `X-A`.
> 3. Extract a finite cover of `X` and restrict back.
> **Answer.** `A` is compact.
> **Check.** This is open-cover proof craft.

> [!example] Compact Hausdorff Homeomorphism {#ex:compact-hausdorff-homeomorphism}
> **Problem.** Prove continuous bijection compact-to-Hausdorff is a homeomorphism.
> **Setup.** Show it is closed.
> **Steps.**
> 1. Closed subsets of compact domain are compact.
> 2. Their images are compact.
> 3. Compact subsets of Hausdorff codomain are closed.
> **Answer.** The inverse is continuous.
> **Check.** This powers quotient recognition.

> [!example] Noncompact Open Cover {#ex:noncompact-open-cover}
> **Problem.** Show `(0,1)` is not compact.
> **Setup.** Use `U_n=(1/n,1)`.
> **Steps.**
> 1. The sets cover `(0,1)`.
> 2. A finite subfamily has largest `n`.
> 3. It misses every point `x` with `0<x<=1/n`.
> **Answer.** No finite subcover exists.
> **Check.** This is a real open-cover counterexample.

## Common Failure Mode

The common failure is replacing the open-cover definition by a sequence rule in a nonmetric space. Repair it by proving compactness from covers unless a metric theorem has been explicitly established.

## Practice Directions

- Start every compactness proof with an arbitrary open cover.
- Use complements only after naming closedness and ambient compactness.
- For compact-Hausdorff recognition, prove compact domain and Hausdorff target.
- State the local compactness convention being used.
- Treat sequential and limit-point compactness as metric/extra-hypothesis tools, not defaults.

## Replies

To the first objection: finite subcovers are the definition here; sequences are a later metric route.

To the second objection: Tychonoff is powerful but applies to product topology on compact factors, not to arbitrary box products.

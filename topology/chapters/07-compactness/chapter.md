---
title: Compactness
status: tested
sources:
  - topology-repo-derived §7
kg_deps:
  def:topology-compactness: []
  def:topology-open-cover:
    - def:topology-compactness
  def:topology-compact-space:
    - def:topology-compactness
  def:topology-finite-subcover:
    - def:topology-compactness
  def:topology-sequential-compactness:
    - def:topology-compactness
  thm:topology-compactness-test:
    - def:topology-compactness
    - def:topology-open-cover
    - def:topology-compact-space
    - def:topology-finite-subcover
    - def:topology-sequential-compactness
exports:
  - def:topology-compactness
  - def:topology-open-cover
  - def:topology-compact-space
  - def:topology-finite-subcover
  - def:topology-sequential-compactness
  - thm:topology-compactness-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does compactness turn arbitrary open covers into finite information?

## Objections

One objection says compact means closed and bounded.

Another objection says it is enough to check a few familiar covers.

## On The Contrary

Compactness means every open cover has a finite subcover.

## Main Answer

> [!def] Compactness {#def:topology-compactness}
> Compactness are treated here through explicit data, allowed tests, and verification obligations.

> [!def] Open Cover {#def:topology-open-cover}
> An open cover of `X` is a collection of open sets whose union contains `X`.

> [!def] Compact Space {#def:topology-compact-space}
> A space is compact when every open cover has a finite subcover.

> [!def] Finite Subcover {#def:topology-finite-subcover}
> A finite subcover is a finite subcollection that still covers the whole space.

> [!def] Sequential Compactness {#def:topology-sequential-compactness}
> Sequential compactness means every sequence has a convergent subsequence; it is not the general definition of compactness.

The working discipline in this chapter is to state the topology before applying a theorem.

The quantifier is the point: every open cover.

Compactness is preserved by continuous images; in Hausdorff spaces, compact subsets are closed.

Heine-Borel is a Euclidean theorem, not the general definition. Tychonoff uses product topology, not box topology.

### Working Method

1. Start with an arbitrary open cover.
2. Extract finitely many cover elements.
3. For images, pull back the cover.
4. Use Heine-Borel only in Euclidean settings.
5. For products, verify product topology.

> [!thm] Compactness Test {#thm:topology-compactness-test}
> A solution about compactness is complete when it identifies the space and topology, states the relevant definition or construction, checks all hypotheses, performs the required open-set, cover, path, or invariant test, and explains why the conclusion is preserved.
> [!proof]
> The space and topology fix the object. The definition or construction supplies the legal test. Hypothesis checks prevent importing stronger metric, Hausdorff, compactness, or path assumptions. The final verification shows that the conclusion follows from the topology actually present.

> [!example] Finite Space Compact {#ex:finite-space-compact}
> **Problem.** Prove every finite topological space is compact.
> **Setup.** Use any open cover.
> **Steps.**
> 1. List the finitely many points.
> 2. Choose one cover set containing each point.
> 3. The chosen finite subcollection covers the space.
> **Answer.** Every finite topological space is compact.
> **Check.** No metric language was used.

> [!example] Continuous Image Compact {#ex:continuous-image-compact}
> **Problem.** Prove the continuous image of a compact space is compact.
> **Setup.** Pull back an open cover of the image.
> **Steps.**
> 1. Let `{V_a}` cover `f(X)`.
> 2. Then `{f^{-1}(V_a)}` covers `X`.
> 3. Compactness gives finitely many inverse images and hence finitely many `V_a`.
> **Answer.** The image is compact.
> **Check.** The finite subcover downstairs comes from compactness upstairs.

## Common Failure Mode

The common failure is using closed-and-bounded outside Euclidean or metric contexts. Repair it by returning to the exact definition.

## Practice Directions

- Verify a routine example directly from the definition.
- Diagnose a near-miss where one hypothesis fails.
- Build an example in a finite space or a familiar metric space.
- Explain which theorem is legal and which stronger theorem would need more hypotheses.

## Replies

To the first objection: Closed and bounded is a theorem in `R^n`, not the definition.

To the second objection: Selected covers cannot prove a statement quantified over all open covers.

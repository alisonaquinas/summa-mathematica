---
title: Connectedness
status: tested
sources:
  - topology-repo-derived §6
kg_deps:
  def:topology-connectedness: []
  def:topology-separation:
    - def:topology-connectedness
  def:topology-connected-space:
    - def:topology-connectedness
  def:topology-path-connected-space:
    - def:topology-connectedness
  def:topology-component:
    - def:topology-connectedness
  thm:topology-connectedness-test:
    - def:topology-connectedness
    - def:topology-separation
    - def:topology-connected-space
    - def:topology-path-connected-space
    - def:topology-component
exports:
  - def:topology-connectedness
  - def:topology-separation
  - def:topology-connected-space
  - def:topology-path-connected-space
  - def:topology-component
  - thm:topology-connectedness-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does connectedness rule out a space being separated into two open pieces?

## Objections

One objection says connected means path-connected.

Another objection says a connected subset of `R` is obvious from its picture.

## On The Contrary

Connectedness is the absence of a separation; path-connectedness implies connectedness, but not conversely.

## Main Answer

> [!def] Connectedness {#def:topology-connectedness}
> Connectedness are treated here through explicit data, allowed tests, and verification obligations.

> [!def] Separation {#def:topology-separation}
> A separation of `X` is a pair of disjoint nonempty open subsets whose union is `X`.

> [!def] Connected Space {#def:topology-connected-space}
> A space is connected when it has no separation.

> [!def] Path Connected Space {#def:topology-path-connected-space}
> A space is path-connected when every two points can be joined by a continuous path from `[0,1]`.

> [!def] Component {#def:topology-component}
> A connected component is a maximal connected subspace.

The working discipline in this chapter is to state the topology before applying a theorem.

To prove disconnectedness, exhibit a separation.

To prove connectedness, rule out all possible separations or use continuous-image preservation.

In `R`, connected subsets are intervals; that theorem explains intermediate-value behavior.

### Working Method

1. Search for two disjoint nonempty open sets covering the space.
2. Assume a separation and derive contradiction when proving connectedness.
3. Use continuous-image preservation.
4. Distinguish path-connected from connected.
5. Use components to organize maximal connected pieces.

> [!thm] Connectedness Test {#thm:topology-connectedness-test}
> A solution about connectedness is complete when it identifies the space and topology, states the relevant definition or construction, checks all hypotheses, performs the required open-set, cover, path, or invariant test, and explains why the conclusion is preserved.
> [!proof]
> The space and topology fix the object. The definition or construction supplies the legal test. Hypothesis checks prevent importing stronger metric, Hausdorff, compactness, or path assumptions. The final verification shows that the conclusion follows from the topology actually present.

> [!example] Two Intervals Separated {#ex:two-intervals-separated}
> **Problem.** Show `[0,1] union [2,3]` is disconnected as a subspace of `R`.
> **Setup.** Use relatively open pieces.
> **Steps.**
> 1. Let `X=[0,1] union [2,3]`.
> 2. `[0,1]=(-1,1.5) cap X` and `[2,3]=(1.5,4) cap X`.
> 3. They are disjoint, nonempty, open in `X`, and cover `X`.
> **Answer.** `X` is disconnected.
> **Check.** The opens are subspace opens.

> [!example] Path Implies Connected {#ex:path-implies-connected}
> **Problem.** Prove a path-connected space is connected.
> **Setup.** Use images of paths from a fixed basepoint.
> **Steps.**
> 1. Pick `x0`.
> 2. For any `x`, a path from `x0` to `x` has connected image.
> 3. These connected images share `x0` and their union is the whole space.
> **Answer.** The space is connected.
> **Check.** The proof does not claim every connected space has paths.

## Common Failure Mode

The common failure is proving path-connectedness when only connectedness is required, or assuming the converse. Repair it by returning to the exact definition.

## Practice Directions

- Verify a routine example directly from the definition.
- Diagnose a near-miss where one hypothesis fails.
- Build an example in a finite space or a familiar metric space.
- Explain which theorem is legal and which stronger theorem would need more hypotheses.

## Replies

To the first objection: Paths are sufficient for connectedness, not necessary in every topological space.

To the second objection: Pictures must still be translated into separations or interval theorems.

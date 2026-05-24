---
title: Quotient Spaces
status: tested
sources:
  - topology-repo-derived §5
kg_deps:
  def:topology-quotient-spaces: []
  def:topology-quotient-map:
    - def:topology-quotient-spaces
  def:topology-quotient-topology:
    - def:topology-quotient-spaces
  def:topology-saturated-set:
    - def:topology-quotient-spaces
  thm:topology-quotient-spaces-test:
    - def:topology-quotient-spaces
    - def:topology-quotient-map
    - def:topology-quotient-topology
    - def:topology-saturated-set
exports:
  - def:topology-quotient-spaces
  - def:topology-quotient-map
  - def:topology-quotient-topology
  - def:topology-saturated-set
  - thm:topology-quotient-spaces-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does a quotient topology record the result of identifying points without guessing which sets are open?

## Objections

One objection says a quotient space is just a set of equivalence classes.

Another objection says a subset of the quotient should be open whenever its pieces looked open before identification.

## On The Contrary

A set downstairs is open exactly when its full inverse image upstairs is open.

## Main Answer

> [!def] Quotient Spaces {#def:topology-quotient-spaces}
> Quotient spaces are treated here through explicit data, allowed tests, and verification obligations.

> [!def] Quotient Map {#def:topology-quotient-map}
> A surjective map `q:X->Y` is a quotient map when `U` is open in `Y` exactly when `q^{-1}(U)` is open in `X`.

> [!def] Quotient Topology {#def:topology-quotient-topology}
> Given an equivalence relation on `X`, the quotient topology on `X/~` is induced by the projection `q:X->X/~`.

> [!def] Saturated Set {#def:topology-saturated-set}
> A saturated subset is a union of whole equivalence classes, equivalently `A=q^{-1}(q(A))`.

The working discipline in this chapter is to state the topology before applying a theorem.

A quotient topology is not checked one representative at a time.

The universal property says `h:X/~->Z` is continuous exactly when `h o q:X->Z` is continuous.

Examples include gluing interval endpoints, identifying square edges, and collapsing a subspace to a point.

### Working Method

1. State the equivalence relation or surjection.
2. Identify saturated subsets.
3. Pull proposed opens back along `q`.
4. Use the universal property for maps out.
5. Check representative independence.

> [!thm] Quotient Spaces Test {#thm:topology-quotient-spaces-test}
> A solution about quotient spaces is complete when it identifies the space and topology, states the relevant definition or construction, checks all hypotheses, performs the required open-set, cover, path, or invariant test, and explains why the conclusion is preserved.
> [!proof]
> The space and topology fix the object. The definition or construction supplies the legal test. Hypothesis checks prevent importing stronger metric, Hausdorff, compactness, or path assumptions. The final verification shows that the conclusion follows from the topology actually present.

> [!example] Interval Circle Quotient {#ex:interval-circle-quotient}
> **Problem.** Explain why identifying `0` and `1` in `[0,1]` gives circle-like neighborhoods at the glued point.
> **Setup.** Use the quotient map from the interval.
> **Steps.**
> 1. The glued point has inverse image `{0,1}`.
> 2. A neighborhood pulls back to a set containing neighborhoods of both endpoints.
> 3. Thus the two interval ends become adjacent.
> **Answer.** The quotient topology forces neighborhoods to wrap across the identified endpoints.
> **Check.** The full inverse image is used.

> [!example] Quotient Map Test {#ex:quotient-map-test}
> **Problem.** Let `q:X->Y` be quotient and `h:Y->Z`. Give the continuity test for `h`.
> **Setup.** Use the quotient universal property.
> **Steps.**
> 1. Assume `h o q` is continuous.
> 2. Then `q^{-1}(h^{-1}(W))` is open for each open `W` in `Z`.
> 3. By quotientness, `h^{-1}(W)` is open in `Y`.
> **Answer.** `h` is continuous exactly when `h o q` is continuous.
> **Check.** Surjectivity and quotient topology are essential.

## Common Failure Mode

The common failure is checking only representatives instead of whole saturated sets. Repair it by returning to the exact definition.

## Practice Directions

- Verify a routine example directly from the definition.
- Diagnose a near-miss where one hypothesis fails.
- Build an example in a finite space or a familiar metric space.
- Explain which theorem is legal and which stronger theorem would need more hypotheses.

## Replies

To the first objection: Equivalence classes give the set, but quotient topology gives the open sets.

To the second objection: Local pieces must be saturated and must pass the inverse-image test.

---
title: Continuous Maps
status: tested
sources:
  - topology-repo-derived §3
kg_deps:
  def:topology-continuous-maps: []
  def:topology-continuous-map:
    - def:topology-continuous-maps
  def:topology-homeomorphism:
    - def:topology-continuous-maps
  def:topology-topological-invariant:
    - def:topology-continuous-maps
  thm:topology-continuous-maps-test:
    - def:topology-continuous-maps
    - def:topology-continuous-map
    - def:topology-homeomorphism
    - def:topology-topological-invariant
exports:
  - def:topology-continuous-maps
  - def:topology-continuous-map
  - def:topology-homeomorphism
  - def:topology-topological-invariant
  - thm:topology-continuous-maps-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does continuity become an inverse-image condition between topological spaces?

## Objections

One objection says continuity should mean no jumps, so formulas or graphs should be required.

Another objection says it is enough to check images of open sets.

## On The Contrary

Topological continuity is defined by inverse images of open sets.

## Main Answer

> [!def] Continuous Maps {#def:topology-continuous-maps}
> Continuous maps are treated here through explicit data, allowed tests, and verification obligations.

> [!def] Continuous Map {#def:topology-continuous-map}
> A function `f:X->Y` between topological spaces is continuous when `f^{-1}(V)` is open in `X` for every open set `V` in `Y`.

> [!def] Homeomorphism {#def:topology-homeomorphism}
> A homeomorphism is a bijection whose forward map and inverse map are continuous.

> [!def] Topological Invariant {#def:topology-topological-invariant}
> A topological invariant is a property preserved by homeomorphisms.

The working discipline in this chapter is to state the topology before applying a theorem.

The inverse-image direction is forced by logic: inverse images preserve arbitrary unions and finite intersections.

If the codomain has a basis, it is enough to check inverse images of basis elements.

A continuous bijection need not be a homeomorphism unless the inverse is also continuous.

### Working Method

1. State domain and codomain topologies.
2. Choose a codomain basis if available.
3. Compute inverse images.
4. Check openness in the domain.
5. For homeomorphism claims, check the inverse map too.

> [!thm] Continuous Maps Test {#thm:topology-continuous-maps-test}
> A solution about continuous maps is complete when it identifies the space and topology, states the relevant definition or construction, checks all hypotheses, performs the required open-set, cover, path, or invariant test, and explains why the conclusion is preserved.
> [!proof]
> The space and topology fix the object. The definition or construction supplies the legal test. Hypothesis checks prevent importing stronger metric, Hausdorff, compactness, or path assumptions. The final verification shows that the conclusion follows from the topology actually present.

> [!example] Sierpinski Continuity {#ex:sierpinski-continuity}
> **Problem.** Let `X={0,1}` be discrete and `Y={0,1}` have topology `{emptyset,{1},Y}`. Show every function `X->Y` is continuous.
> **Setup.** A discrete domain makes every subset open.
> **Steps.**
> 1. The only codomain opens are `emptyset`, `{1}`, and `Y`.
> 2. Their inverse images are subsets of `X`.
> 3. Every subset of a discrete space is open.
> **Answer.** Every function from this `X` to `Y` is continuous.
> **Check.** The proof used inverse images and the domain topology.

> [!example] Identity Not Homeomorphism {#ex:identity-not-homeomorphism}
> **Problem.** Compare the identity map from discrete `X={0,1}` to indiscrete `X`.
> **Setup.** The underlying function is bijective, but topologies differ.
> **Steps.**
> 1. The map from discrete to indiscrete is continuous.
> 2. The inverse would need `{0}` open in the indiscrete topology.
> 3. That fails.
> **Answer.** It is a continuous bijection in one direction, not a homeomorphism.
> **Check.** Checking the inverse detects the lost open set.

## Common Failure Mode

The common failure is checking images of open sets instead of inverse images. Repair it by returning to the exact definition.

## Practice Directions

- Verify a routine example directly from the definition.
- Diagnose a near-miss where one hypothesis fails.
- Build an example in a finite space or a familiar metric space.
- Explain which theorem is legal and which stronger theorem would need more hypotheses.

## Replies

To the first objection: No-jump intuition is metric intuition; the topological definition is inverse-image openness.

To the second objection: Open maps are a separate concept; continuity does not generally preserve open sets by direct image.

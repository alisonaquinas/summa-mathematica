---
title: Fundamental Group
status: tested
sources:
  - topology-repo-derived §11
kg_deps:
  def:topology-fundamental-group: []
  def:topology-based-loop:
    - def:topology-fundamental-group
  def:topology-fundamental-group:
    - def:topology-fundamental-group
  def:topology-simply-connected:
    - def:topology-fundamental-group
  def:topology-covering-map:
    - def:topology-fundamental-group
  thm:topology-fundamental-group-test:
    - def:topology-fundamental-group
    - def:topology-based-loop
    - def:topology-fundamental-group
    - def:topology-simply-connected
    - def:topology-covering-map
exports:
  - def:topology-fundamental-group
  - def:topology-based-loop
  - def:topology-fundamental-group
  - def:topology-simply-connected
  - def:topology-covering-map
  - thm:topology-fundamental-group-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do loops based at one point become a group that detects holes?

## Objections

One objection says the fundamental group is just the set of loops.

Another objection says the basepoint is cosmetic.

## On The Contrary

The fundamental group uses path-homotopy classes of based loops.

## Main Answer

> [!def] Fundamental Group {#def:topology-fundamental-group}
> Fundamental group are treated here through explicit data, allowed tests, and verification obligations.

> [!def] Based Loop {#def:topology-based-loop}
> A based loop in `X` at `x0` is a continuous path `alpha:[0,1]->X` with `alpha(0)=alpha(1)=x0`.

> [!def] Fundamental Group {#def:topology-fundamental-group}
> `pi_1(X,x0)` is the set of path-homotopy classes of based loops at `x0`, with multiplication by concatenation.

> [!def] Simply Connected {#def:topology-simply-connected}
> A space is simply connected when it is path-connected and has trivial fundamental group.

> [!def] Covering Map {#def:topology-covering-map}
> A covering map `p:E->B` evenly covers neighborhoods in `B` by disjoint open slices in `E`.

The working discipline in this chapter is to state the topology before applying a theorem.

The group operation is concatenation of loop classes.

The basepoint matters; path-connectedness lets basepoints be compared after choosing a path.

Landmark computations include `pi_1(R^n)=0`, `pi_1(S^1)=Z`, and free groups for wedges of circles.

### Working Method

1. Choose the basepoint.
2. Describe based loops and path homotopies.
3. Use concatenation on classes.
4. Check path-connectedness before suppressing basepoint choices.
5. Compute by deformation retracts, covering spaces, or van Kampen when legal.

> [!thm] Fundamental Group Test {#thm:topology-fundamental-group-test}
> A solution about fundamental group is complete when it identifies the space and topology, states the relevant definition or construction, checks all hypotheses, performs the required open-set, cover, path, or invariant test, and explains why the conclusion is preserved.
> [!proof]
> The space and topology fix the object. The definition or construction supplies the legal test. Hypothesis checks prevent importing stronger metric, Hausdorff, compactness, or path assumptions. The final verification shows that the conclusion follows from the topology actually present.

> [!example] Constant Loop Identity {#ex:constant-loop-identity}
> **Problem.** Explain why the constant loop is the identity in `pi_1(X,x0)`.
> **Setup.** Use concatenation and path homotopy classes.
> **Steps.**
> 1. Concatenating with the constant loop changes only speed.
> 2. A reparameterization homotopy fixes endpoints.
> 3. The class is unchanged.
> **Answer.** The constant-loop class is the identity.
> **Check.** This is about classes, not literal parametrized equality.

> [!example] Circle Generator {#ex:circle-generator}
> **Problem.** State what the generator of `pi_1(S^1,1)` represents.
> **Setup.** Use winding once around the circle.
> **Steps.**
> 1. A counterclockwise loop represents `1 in Z`.
> 2. A clockwise loop represents `-1`.
> 3. Concatenation adds winding numbers.
> **Answer.** `pi_1(S^1,1)` is recorded by winding number.
> **Check.** The computation uses based loop classes.

## Common Failure Mode

The common failure is ignoring basepoints or treating raw loops as group elements. Repair it by returning to the exact definition.

## Practice Directions

- Verify a routine example directly from the definition.
- Diagnose a near-miss where one hypothesis fails.
- Build an example in a finite space or a familiar metric space.
- Explain which theorem is legal and which stronger theorem would need more hypotheses.

## Replies

To the first objection: Loops must be identified by path homotopy to make the group law robust.

To the second objection: Basepoints can be moved in path-connected spaces, but only through a chosen path.

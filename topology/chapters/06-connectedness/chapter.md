---
title: Connectedness
status: tested
sources:
  - topology-repo-derived connectedness lane
kg_deps:
  def:topology-connectedness: []
  def:topology-separation:
    - def:topology-connectedness
  def:topology-path-connected:
    - def:topology-connectedness
  def:topology-component:
    - def:topology-connectedness
  def:topology-locally-connected:
    - def:topology-connectedness
  thm:topology-continuous-image-connected:
    - def:topology-connectedness
    - def:topology-separation
    - def:topology-path-connected
    - def:topology-component
    - def:topology-locally-connected
  thm:topology-interval-connected:
    - def:topology-connectedness
    - def:topology-separation
    - def:topology-path-connected
    - def:topology-component
    - def:topology-locally-connected
  thm:topology-path-connected-implies-connected:
    - def:topology-connectedness
    - def:topology-separation
    - def:topology-path-connected
    - def:topology-component
    - def:topology-locally-connected
exports:
  - def:topology-connectedness
  - def:topology-separation
  - def:topology-path-connected
  - def:topology-component
  - def:topology-locally-connected
  - thm:topology-continuous-image-connected
  - thm:topology-interval-connected
  - thm:topology-path-connected-implies-connected
  - thm:topology-connectedness-test

---
<!-- markdownlint-disable MD028 MD029 -->

## Question

How does topology express that a space cannot be split into two separated open pieces?

## Objections

One objection says connected means path-connected.

Another objection says pictures are enough to prove connectedness.

## On The Contrary

Connectedness is a separation condition; path-connectedness is stronger and uses maps from intervals.

## Main Answer

> [!def] Connectedness {#def:topology-connectedness}
> A space is connected when it has no separation into two nonempty disjoint open sets covering it.

> [!def] Separation {#def:topology-separation}
> A separation is `X=U union V` with `U,V` nonempty, disjoint, and open in `X`.

> [!def] Path Connected {#def:topology-path-connected}
> Any two points can be joined by a continuous path from `[0,1]`.

> [!def] Component {#def:topology-component}
> A component is a maximal connected subspace; a path component is maximal path-connected.

> [!def] Locally Connected {#def:topology-locally-connected}
> Each point has a neighborhood basis of connected open sets.

Connectedness forbids a global open split. All open sets are relative to the space: `(0,1) union (2,3)` is disconnected because the two pieces are open in the subspace.

Path-connectedness implies connectedness, but not conversely. The closure of the topologist's sine curve is connected but not path-connected, so curves cannot replace separation arguments.

Components and path components organize spaces. Components are always closed, but need not be open. In locally connected spaces, components of open sets are open. Proof strategies include continuous images, interval characterizations, unions of connected subspaces with a common point, and contradiction from a supposed separation.

To compute components, start at a point and collect every connected subspace containing it; the union is connected because all pieces meet at that point. In a disjoint union `A coproduct B`, the component of a point in `A` stays in `A` if `A` and `B` are separated open pieces. To compute path components, use actual paths. A path component always lies inside a component, and it can be smaller when connectedness is supplied by closure behavior rather than paths.

Local connectedness is a local supply condition. It is not enough that the whole space is connected. Around each point and inside each neighborhood, one must find a connected open neighborhood. The sine-curve warning shows the danger: closure can glue many oscillating pieces into one connected set without producing paths or connected small neighborhoods at the limiting edge.

### Theorem Tools

> [!thm] Continuous Image Connected {#thm:topology-continuous-image-connected}
> A continuous image of a connected space is connected.
> [!proof]
> A separation downstairs pulls back to a separation upstairs.

> [!thm] Connected Subsets Of R {#thm:topology-interval-connected}
> Connected subsets of usual `R` are exactly intervals.
> [!proof]
> A missing between-point creates a left-right separation; a separation of an interval contradicts the least-upper-bound cut argument.

> [!thm] Path Connected Implies Connected {#thm:topology-path-connected-implies-connected}
> Every path-connected space is connected.
> [!proof]
> A path image of `[0,1]` cannot cross a separation.

> [!thm] Connectedness Verification Test {#thm:topology-connectedness-test}
> A connectedness solution is complete only after it either rules out a separation, builds a path, uses a continuous image or union theorem with hypotheses checked, or identifies components and path components separately.
> [!proof]
> Connectedness is a no-separation property, while path-connectedness is a path-building property. Continuous images and union criteria transfer these properties only after their hypotheses are present.

### Worked Examples

> [!example] Connected Image {#ex:connected-image}
> **Problem.** Prove continuous images preserve connectedness.
> **Setup.** Assume a separation of the image.
> **Steps.**
> 1. Pull the separated pieces back.
> 2. The preimages are nonempty disjoint open sets.
> 3. They cover the domain.
> **Answer.** This contradicts connectedness.
> **Check.** This is an invariant proof.

> [!example] Interval Connected Test {#ex:interval-connected-test}
> **Problem.** Show `(0,1) union (1,2)` is disconnected.
> **Setup.** Use subspace opens.
> **Steps.**
> 1. The two intervals are open in the subspace.
> 2. They are disjoint and nonempty.
> 3. They cover the subspace.
> **Answer.** The space is disconnected.
> **Check.** The missing point creates the split.

> [!example] Union With Common Point {#ex:union-with-common-point}
> **Problem.** Show a union of connected subspaces sharing one point is connected.
> **Setup.** Use contradiction.
> **Steps.**
> 1. Put the common point in one side of a supposed separation.
> 2. Each connected subspace must lie wholly on that side.
> 3. The other side is empty.
> **Answer.** The union is connected.
> **Check.** This proves many glued examples.

## Common Failure Mode

The common failure is treating connected, path-connected, and locally connected as the same condition. Repair it by stating which kind of object is being ruled out: separation, missing path, or missing connected local basis.

## Practice Directions

- Try to build a separation first.
- If no separation exists, compute the connected component containing a point.
- Separately compute the path component using actual paths.
- Test local connectedness by looking for connected neighborhoods inside arbitrary neighborhoods.
- Use continuous images only after naming the continuous map.

## Replies

To the first objection: path-connected implies connected, but connected need not imply path-connected.

To the second objection: components and path components can differ, and local connectedness is another separate hypothesis.

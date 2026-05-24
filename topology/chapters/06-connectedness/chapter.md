---
title: Connectedness
status: tested
sources:
  - topology-repo-derived section 1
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

> [!thm] Chapter Verification Test {#thm:topology-connectedness-test}
> A solution in this chapter is complete only after it names the topology or construction, states the governing definition, checks all hypotheses, performs the relevant open-set, cover, path, quotient, product, metric, or invariant test, and explains why the conclusion follows in this setting.
> [!proof]
> The named topology fixes the legal open sets. The definition supplies the test. Hypothesis checks prevent importing stronger metric, Hausdorff, compactness, or path assumptions. The final verification connects the computed test to the claimed conclusion.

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

The common failure is using a familiar theorem before its hypotheses have been checked. Repair it by naming the topology or construction, stating the exact theorem, and verifying each hypothesis before drawing the conclusion.

## Practice Directions

- Do the routine definition check first.
- Then prove one theorem using only the chapter hypotheses.
- Then build or diagnose a counterexample.
- Finish with the synthesis exercise, where at least two chapters interact.

## Replies

To the first objection: the familiar shortcut is valid only under its stated hypotheses.

To the second objection: the stronger conclusion needs extra structure; topology keeps those requirements explicit.

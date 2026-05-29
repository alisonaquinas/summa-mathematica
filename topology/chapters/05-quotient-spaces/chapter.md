---
title: Quotient Spaces
status: tested
sources:
  - topology-repo-derived quotient-spaces lane
kg_deps:
  def:topology-quotient-spaces: []
  def:topology-quotient-map:
    - def:topology-quotient-spaces
  def:topology-saturated-set:
    - def:topology-quotient-spaces
  def:topology-identification-space:
    - def:topology-quotient-spaces
  def:topology-orbit-space:
    - def:topology-quotient-spaces
  thm:topology-quotient-universal-property:
    - def:topology-quotient-spaces
    - def:topology-quotient-map
    - def:topology-saturated-set
    - def:topology-identification-space
    - def:topology-orbit-space
  thm:topology-compact-hausdorff-quotient:
    - def:topology-quotient-spaces
    - def:topology-quotient-map
    - def:topology-saturated-set
    - def:topology-identification-space
    - def:topology-orbit-space
  thm:topology-quotient-map-caveat:
    - def:topology-quotient-spaces
    - def:topology-quotient-map
    - def:topology-saturated-set
    - def:topology-identification-space
    - def:topology-orbit-space
exports:
  - def:topology-quotient-spaces
  - def:topology-quotient-map
  - def:topology-saturated-set
  - def:topology-identification-space
  - def:topology-orbit-space
  - thm:topology-quotient-universal-property
  - thm:topology-compact-hausdorff-quotient
  - thm:topology-quotient-map-caveat
  - thm:topology-quotient-spaces-test

---
<!-- markdownlint-disable MD028 MD029 -->

## Question

How does topology change when points are identified?

## Objections

One objection says a quotient is only a set of equivalence classes.

Another objection says quotient maps should always be open or closed.

## On The Contrary

The quotient topology is the final topology for the projection: downstairs opens are exactly those with open saturated preimage upstairs.

## Main Answer

> [!def] Quotient Spaces {#def:topology-quotient-spaces}
> Quotient spaces identify points and topologize equivalence classes through the projection map.

> [!def] Quotient Map {#def:topology-quotient-map}
> A surjection `q:X->Q` is quotient when `V subset Q` is open iff `q^{-1}(V)` is open in `X`.

> [!def] Saturated Set {#def:topology-saturated-set}
> A saturated subset is a union of whole equivalence classes.

> [!def] Identification Space {#def:topology-identification-space}
> An identification space is a quotient formed by gluing specified points or subsets.

> [!def] Orbit Space {#def:topology-orbit-space}
> `X/G` is the quotient whose classes are group orbits.

A quotient has set data and topology data. The set `X/~` alone does not determine the open sets until the quotient rule is imposed. Only saturated subsets upstairs correspond directly to subsets downstairs.

Endpoint gluing is the template. The map `h(t)=exp(2 pi i t)` on `[0,1]` is continuous and has `h(0)=h(1)`, so it factors through `[0,1]/{0~1}`. The induced map to `S^1` is bijective; compact-Hausdorff then makes it a homeomorphism.

Surface examples use the same checks: square edge identifications give a torus, a reversed pair gives a Mobius strip, and antipodal points on `S^n` give projective space. Always check representative independence before applying the universal property.

A quotient proof has four checkpoints. First, name the projection `q:X->X/~` and describe its fibers. Second, when testing a subset downstairs, pull it back to a saturated subset upstairs. Third, when defining a map out of the quotient, prove the proposed upstairs formula is constant on each fiber. Fourth, if the target is Hausdorff and the quotient is compact, use compact-Hausdorff recognition only after proving the induced map is bijective.

For orbit spaces, the fibers are orbits. If a group `G` acts on `X`, a formula descends to `X/G` exactly when it has the same value on `x` and `g x` for every `g in G`. For square-edge surfaces, representative independence is an edge check: opposite horizontal edges must receive the same first circle coordinate and opposite vertical edges the same second circle coordinate. These checks are not decoration; they are what makes the downstairs map exist.

### Theorem Tools

> [!thm] Quotient Universal Property {#thm:topology-quotient-universal-property}
> If `q:X->Q` is quotient and `h:X->Y` is continuous and constant on fibers, then a unique continuous `g:Q->Y` satisfies `g o q=h`.
> [!proof]
> Define `g(q(x))=h(x)`. Fiber-constancy gives well-definedness; quotient topology gives continuity.

> [!thm] Compact Hausdorff Recognition {#thm:topology-compact-hausdorff-quotient}
> A continuous bijection from compact to Hausdorff is a homeomorphism.
> [!proof]
> Closed subsets of compact spaces are compact; compact subsets of Hausdorff spaces are closed.

> [!thm] Quotient Map Caveat {#thm:topology-quotient-map-caveat}
> Quotient maps need not be open or closed without extra hypotheses.
> [!proof]
> The quotient definition tests full preimages of downstairs sets, not images of arbitrary upstairs sets.

> [!thm] Quotient Verification Test {#thm:topology-quotient-spaces-test}
> A quotient-space solution is complete only after it names the projection, checks saturated preimages or representative independence, applies the quotient universal property, and verifies any compact-Hausdorff recognition hypotheses.
> [!proof]
> Quotient topology is final for the projection. Downstairs continuity and openness are controlled by full preimages, while induced maps require fiber-constant upstairs maps.

### Worked Examples

> [!example] Quotient Circle {#ex:quotient-circle}
> **Problem.** Prove `[0,1]/{0~1}` is homeomorphic to `S^1`.
> **Setup.** Use `h(t)=exp(2 pi i t)`.
> **Steps.**
> 1. `h` is continuous and constant on the endpoint class.
> 2. It induces continuous `g([t])=h(t)`.
> 3. `g` is bijective from compact to Hausdorff.
> **Answer.** The quotient is a circle.
> **Check.** Representative independence and compact-Hausdorff are both used.

> [!example] Saturated Interval {#ex:saturated-interval}
> **Problem.** For endpoint gluing, decide whether `(0,1/2)` is saturated.
> **Setup.** Only the endpoint fiber has two points.
> **Steps.**
> 1. No endpoint is included.
> 2. Every included point has singleton fiber.
> 3. Thus every included class is whole.
> **Answer.** It is saturated.
> **Check.** A set containing `0` but not `1` would fail.

> [!example] Projective Line {#ex:projective-line}
> **Problem.** Identify `RP^1`.
> **Setup.** Use `z |-> z^2` on `S^1`.
> **Steps.**
> 1. Antipodal points have the same square.
> 2. The map factors through `RP^1`.
> 3. The induced compact-to-Hausdorff bijection is a homeomorphism.
> **Answer.** `RP^1` is homeomorphic to `S^1`.
> **Check.** A quotient can be familiar.

## Common Failure Mode

The common failure is writing a formula on equivalence classes before proving it is independent of representative. Repair it by checking every nontrivial fiber of the quotient projection.

## Practice Directions

- Name the quotient projection and its fibers.
- Mark which upstairs subsets are saturated.
- For induced maps, prove representative independence before continuity.
- Use the quotient universal property by pulling opens back upstairs.
- Use compact-Hausdorff recognition only after proving bijectivity.

## Replies

To the first objection: the set of classes is only half the quotient; the topology is defined by saturated preimages.

To the second objection: quotient maps need not be open or closed unless extra hypotheses are supplied.

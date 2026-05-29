---
title: Fundamental Group
status: tested
sources:
  - topology-repo-derived fundamental-group lane
kg_deps:
  def:topology-fundamental-group: []
  def:topology-based-loop:
    - def:topology-fundamental-group
  def:topology-loop-concatenation:
    - def:topology-fundamental-group
  def:topology-covering-map:
    - def:topology-fundamental-group
  def:topology-van-kampen:
    - def:topology-fundamental-group
  thm:topology-fundamental-group-laws:
    - def:topology-fundamental-group
    - def:topology-based-loop
    - def:topology-loop-concatenation
    - def:topology-covering-map
    - def:topology-van-kampen
  thm:topology-circle-fundamental-group:
    - def:topology-fundamental-group
    - def:topology-based-loop
    - def:topology-loop-concatenation
    - def:topology-covering-map
    - def:topology-van-kampen
  thm:topology-basepoint-change:
    - def:topology-fundamental-group
    - def:topology-based-loop
    - def:topology-loop-concatenation
    - def:topology-covering-map
    - def:topology-van-kampen
  thm:topology-van-kampen-wedge:
    - def:topology-fundamental-group
    - def:topology-based-loop
    - def:topology-loop-concatenation
    - def:topology-covering-map
    - def:topology-van-kampen
exports:
  - def:topology-fundamental-group
  - def:topology-based-loop
  - def:topology-loop-concatenation
  - def:topology-covering-map
  - def:topology-van-kampen
  - thm:topology-fundamental-group-laws
  - thm:topology-circle-fundamental-group
  - thm:topology-basepoint-change
  - thm:topology-van-kampen-wedge
  - thm:topology-fundamental-group-test

---
<!-- markdownlint-disable MD028 MD029 -->

## Question

How do based loops form a computable algebraic invariant of a space?

## Objections

One objection says loop concatenation is strictly associative as written.

Another objection says naming `pi_1(S^1)=Z` is enough computation.

## On The Contrary

The fundamental group uses path-homotopy classes. Computations need covering, retract, or van Kampen arguments.

## Main Answer

> [!def] Fundamental Group {#def:topology-fundamental-group}
> `pi_1(X,x0)` is the group of path-homotopy classes of loops based at `x0`.

> [!def] Based Loop {#def:topology-based-loop}
> A path `alpha:I->X` with `alpha(0)=alpha(1)=x0`.

> [!def] Loop Concatenation {#def:topology-loop-concatenation}
> `alpha*beta` runs `alpha` first and `beta` second.

> [!def] Covering Map {#def:topology-covering-map}
> A map locally looking like disjoint sheets over evenly covered neighborhoods.

> [!def] Van Kampen Context {#def:topology-van-kampen}
> A theorem computing `pi_1` from suitable open pieces and their intersection.

The basepoint matters because loops concatenate at a point. In path-connected spaces different basepoints give isomorphic groups, but the isomorphism depends on a chosen path and changes by conjugation.

The group law lives on homotopy classes. Raw concatenation is associative only up to reparametrization homotopy. The constant loop is identity; the reversed loop is inverse.

For `S^1`, lift loops through `p:R->S^1`, `p(t)=exp(2 pi i t)`. The covering-space facts used are these: every path in `S^1` with a chosen starting lift has a unique lift to `R`, and every endpoint-fixed homotopy of paths lifts to an endpoint-fixed homotopy upstairs once the starting point is fixed. A based loop at `1` lifts from `0` to an integer endpoint because `p^{-1}(1)=Z`. That endpoint is the winding number, invariant under based homotopy, and every integer occurs by `t |-> exp(2 pi i n t)`. Thus `pi_1(S^1)=Z`.

Deformation retracts transfer the computation. The punctured plane retracts radially to `S^1`, so its fundamental group is `Z`. Van Kampen is the next computation engine: if `X=U union V`, the sets are open and path-connected, the intersection is path-connected, and the basepoint lies in the intersection, then `pi_1(X)` is assembled from `pi_1(U)` and `pi_1(V)` with relations coming from the intersection. For a wedge of circles, choose neighborhoods whose overlap is contractible; each circle contributes one generator and no commutativity relation, giving a free group.

### Theorem Tools

> [!thm] Fundamental Group Laws {#thm:topology-fundamental-group-laws}
> Loop concatenation gives a group on path-homotopy classes.
> [!proof]
> Associativity, identity, and inverse laws hold by endpoint-fixed reparametrization homotopies.

> [!thm] Circle Fundamental Group {#thm:topology-circle-fundamental-group}
> `pi_1(S^1,1)` is isomorphic to `Z` by winding number.
> [!proof]
> Lift a based loop `alpha` uniquely to `tilde alpha` with `tilde alpha(0)=0`. Since `alpha(1)=1`, the endpoint `tilde alpha(1)` is an integer. Homotopy lifting keeps this endpoint fixed under based homotopy, concatenation adds endpoints, and the loop `t |-> exp(2 pi i n t)` realizes endpoint `n`.

> [!thm] Basepoint Change {#thm:topology-basepoint-change}
> A path between basepoints in a path-connected space gives an isomorphism of fundamental groups.
> [!proof]
> Conjugate loops by the path and its reverse.

> [!thm] Wedge Of Circles {#thm:topology-van-kampen-wedge}
> The wedge of `n` circles has fundamental group the free group on `n` generators.
> [!proof]
> Cover the wedge by open neighborhoods of subwedges so that each new circle is added along a path-connected contractible overlap containing the basepoint. Van Kampen identifies the new group as the free product with one new `Z` generator and no extra relation from the contractible overlap. Induction gives `F_n`.

> [!thm] Fundamental Group Verification Test {#thm:topology-fundamental-group-test}
> A fundamental-group solution is complete only after it fixes the basepoint, states whether it uses lifting, deformation retract, or van Kampen, checks the relevant hypotheses, and identifies how loops, homotopies, or generators produce the claimed group.
> [!proof]
> Fundamental groups are based invariants of path-homotopy classes. Computations are valid only when the map or theorem used preserves those classes under its stated hypotheses.

### Worked Examples

> [!example] Circle Pi One {#ex:circle-pi-one}
> **Problem.** Compute `pi_1(S^1,1)`.
> **Setup.** Use the exponential covering.
> **Steps.**
> 1. Lift based loops to paths starting at `0`.
> 2. The endpoint is an integer.
> 3. Homotopy lifting keeps the endpoint fixed, concatenation adds endpoints, and every integer endpoint is realized by `t |-> exp(2 pi i n t)`.
> **Answer.** `pi_1(S^1,1) cong Z`.
> **Check.** This is the standard first computation.

> [!example] Punctured Plane Pi One {#ex:punctured-plane-pi-one}
> **Problem.** Compute `pi_1(R^2-{0})`.
> **Setup.** Use radial deformation retract.
> **Steps.**
> 1. Retract to `S^1`.
> 2. Deformation retracts preserve `pi_1`.
> 3. `pi_1(S^1)=Z`.
> **Answer.** `pi_1(R^2-{0}) cong Z`.
> **Check.** The generator winds once around the hole.

> [!example] Wedge Two Circles {#ex:wedge-two-circles}
> **Problem.** Compute `pi_1(S^1 vee S^1)`.
> **Setup.** Use van Kampen.
> **Steps.**
> 1. Each circle contributes one generator.
> 2. The overlap is contractible.
> 3. Van Kampen gives the free product of two copies of `Z` because the overlap contributes no relation.
> **Answer.** The group is `F_2`.
> **Check.** It is nonabelian.

## Common Failure Mode

The common failure is naming `pi_1(S^1)=Z` without explaining the computation. Repair it by lifting loops, recording integer endpoints, proving endpoint invariance, and checking concatenation adds endpoints.

## Practice Directions

- Fix the basepoint before writing `pi_1`.
- Distinguish raw loops from path-homotopy classes.
- For `S^1`, use the exponential covering and integer endpoints.
- For retract examples, state the deformation retract.
- For van Kampen, verify the two open sets, their connected overlap, and the shared basepoint before reading generators and relations.

## Replies

To the first objection: concatenation is strictly associative only after passing to homotopy classes up to the standard reparametrization homotopy.

To the second objection: the circle computation is a lifting argument, not just a theorem label.

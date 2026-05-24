---
title: Fundamental Group
status: tested
sources:
  - topology-repo-derived section 1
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

For `S^1`, lift loops through `p:R->S^1`, `p(t)=exp(2 pi i t)`. A based loop lifts from `0` to an integer endpoint. That integer is winding number, invariant under based homotopy, and every integer occurs. Thus `pi_1(S^1)=Z`. Deformation retracts then give `pi_1(R^2-{0})=Z`; van Kampen gives the wedge of `n` circles free group `F_n`.

### Theorem Tools

> [!thm] Fundamental Group Laws {#thm:topology-fundamental-group-laws}
> Loop concatenation gives a group on path-homotopy classes.
> [!proof]
> Associativity, identity, and inverse laws hold by endpoint-fixed reparametrization homotopies.

> [!thm] Circle Fundamental Group {#thm:topology-circle-fundamental-group}
> `pi_1(S^1,1)` is isomorphic to `Z` by winding number.
> [!proof]
> Lift loops to `R`; endpoint integer classifies based homotopy classes.

> [!thm] Basepoint Change {#thm:topology-basepoint-change}
> A path between basepoints in a path-connected space gives an isomorphism of fundamental groups.
> [!proof]
> Conjugate loops by the path and its reverse.

> [!thm] Wedge Of Circles {#thm:topology-van-kampen-wedge}
> The wedge of `n` circles has fundamental group the free group on `n` generators.
> [!proof]
> Apply van Kampen inductively to circle neighborhoods with contractible overlap.

> [!thm] Chapter Verification Test {#thm:topology-fundamental-group-test}
> A solution in this chapter is complete only after it names the topology or construction, states the governing definition, checks all hypotheses, performs the relevant open-set, cover, path, quotient, product, metric, or invariant test, and explains why the conclusion follows in this setting.
> [!proof]
> The named topology fixes the legal open sets. The definition supplies the test. Hypothesis checks prevent importing stronger metric, Hausdorff, compactness, or path assumptions. The final verification connects the computed test to the claimed conclusion.

### Worked Examples

> [!example] Circle Pi One {#ex:circle-pi-one}
> **Problem.** Compute `pi_1(S^1,1)`.
> **Setup.** Use the exponential covering.
> **Steps.**
> 1. Lift based loops to paths starting at `0`.
> 2. The endpoint is an integer.
> 3. Endpoint gives winding number and every integer occurs.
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
> 3. The result is the free product of two copies of `Z`.
> **Answer.** The group is `F_2`.
> **Check.** It is nonabelian.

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

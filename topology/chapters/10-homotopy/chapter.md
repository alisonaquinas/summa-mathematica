---
title: Homotopy
status: tested
sources:
  - topology-repo-derived homotopy lane
kg_deps:
  def:topology-homotopy: []
  def:topology-homotopy-relative:
    - def:topology-homotopy
  def:topology-path-homotopy:
    - def:topology-homotopy
  def:topology-retraction:
    - def:topology-homotopy
  def:topology-deformation-retract:
    - def:topology-homotopy
  def:topology-homotopy-equivalence:
    - def:topology-homotopy
  thm:topology-homotopy-equivalence-relation:
    - def:topology-homotopy
    - def:topology-homotopy-relative
    - def:topology-path-homotopy
    - def:topology-retraction
    - def:topology-deformation-retract
    - def:topology-homotopy-equivalence
  thm:topology-deformation-retract-homotopy-equivalence:
    - def:topology-homotopy
    - def:topology-homotopy-relative
    - def:topology-path-homotopy
    - def:topology-retraction
    - def:topology-deformation-retract
    - def:topology-homotopy-equivalence
  thm:topology-homotopy-invariance:
    - def:topology-homotopy
    - def:topology-homotopy-relative
    - def:topology-path-homotopy
    - def:topology-retraction
    - def:topology-deformation-retract
    - def:topology-homotopy-equivalence
exports:
  - def:topology-homotopy
  - def:topology-homotopy-relative
  - def:topology-path-homotopy
  - def:topology-retraction
  - def:topology-deformation-retract
  - def:topology-homotopy-equivalence
  - thm:topology-homotopy-equivalence-relation
  - thm:topology-deformation-retract-homotopy-equivalence
  - thm:topology-homotopy-invariance
  - thm:topology-homotopy-test

---
<!-- markdownlint-disable MD028 MD029 -->

## Question

When should two maps count as the same for deformation-based topology?

## Objections

One objection says a homotopy is only a pointwise formula.

Another objection says straight-line homotopy works in every target.

## On The Contrary

A homotopy is a continuous map on `X x I`; straight-line formulas require convex target structure.

## Main Answer

> [!def] Homotopy {#def:topology-homotopy}
> A continuous `H:X x I->Y` with `H(x,0)=f(x)` and `H(x,1)=g(x)`.

> [!def] Homotopy Relative A {#def:topology-homotopy-relative}
> `H(a,t)` is constant in `t` for all `a in A`.

> [!def] Path Homotopy {#def:topology-path-homotopy}
> Homotopy of paths relative endpoints.

> [!def] Retraction {#def:topology-retraction}
> `r:X->A` with `r(a)=a` for `a in A`.

> [!def] Deformation Retract {#def:topology-deformation-retract}
> A homotopy from `id_X` to a retraction, usually fixed on `A`.

> [!def] Homotopy Equivalence {#def:topology-homotopy-equivalence}
> Maps `X<->Y` whose composites are homotopic to identities.

Homotopy turns maps into deformation classes. Continuity on the product is the key condition: a proposed formula must be a continuous map `X x I -> Y`, not merely a separately continuous family of point tracks. A straight-line formula works into convex subsets of vector spaces, but usually leaves `S^1`; for circle-valued maps, use angle lifts, deformation retracts, or explicit target-respecting formulas instead.

Relative homotopy keeps chosen subspaces fixed. Path homotopy fixes endpoints, which is required before loops can form a fundamental group.

Retractions and deformation retracts compute. `R^2-{0}` deformation retracts to `S^1`; an annulus retracts to its core circle; a disk retracts to a point. Each example needs three checks: the retraction lands in the subspace, fixes the subspace, and the homotopy stays inside the ambient space for every time. Homotopy equivalence is weaker than homeomorphism but preserves algebraic-topology invariants.

Obstruction examples teach the limit of deformation. A punctured disk cannot deformation retract to a point inside the punctured disk because its fundamental group is detected in the next chapter. A circle cannot be contracted in `S^1` by straight lines because the straight segment between opposite points leaves the circle.

### Theorem Tools

> [!thm] Path Homotopy Equivalence {#thm:topology-homotopy-equivalence-relation}
> Path homotopy rel endpoints is an equivalence relation.
> [!proof]
> Use constant homotopy, reverse time, and paste two homotopies in the time parameter.

> [!thm] Deformation Retract Gives Equivalence {#thm:topology-deformation-retract-homotopy-equivalence}
> A deformation retract gives a homotopy equivalence.
> [!proof]
> Let `i:A->X` be inclusion and `r:X->A` the retraction. Then `r o i=id_A` because `r` fixes `A`. The deformation homotopy gives `i o r homotopic id_X`. Thus `i` and `r` are homotopy inverses.

> [!thm] Homotopy Invariance {#thm:topology-homotopy-invariance}
> Homotopy equivalent spaces have isomorphic homotopy invariants such as `pi_1` under basepoint hypotheses.
> [!proof]
> Functorial invariants send homotopy inverse maps to inverse algebraic maps.

> [!thm] Homotopy Verification Test {#thm:topology-homotopy-test}
> A homotopy solution is complete only after it defines a continuous map on `X x I`, checks endpoint and relative conditions, proves the image stays in the target, and distinguishes homotopy equivalence from homeomorphism.
> [!proof]
> The product-domain continuity and endpoint equations are the definition. Retraction, deformation retract, and equivalence arguments then reduce to checking the stated maps and composites.

### Worked Examples

> [!example] Straight Line Convex {#ex:straight-line-convex}
> **Problem.** Show maps into convex `C subset R^n` are homotopic by straight lines.
> **Setup.** Use interpolation.
> **Steps.**
> 1. Define `H=(1-t)f+tg`.
> 2. Convexity keeps values in `C`.
> 3. Continuity follows from continuity of `f`, `g`, scalar multiplication, and addition in `R^n`.
> **Answer.** The maps are homotopic.
> **Check.** Convexity is essential.

> [!example] Punctured Plane Retract {#ex:punctured-plane-retract}
> **Problem.** Deformation retract `R^2-{0}` onto `S^1`.
> **Setup.** Use radial normalization.
> **Steps.**
> 1. Let `r(x)=x/||x||`.
> 2. Let `H(x,t)=((1-t)+t/||x||)x`.
> 3. The scalar remains positive and fixes `S^1`.
> **Answer.** It deformation retracts to `S^1`.
> **Check.** This feeds `pi_1` computation.

> [!example] Path Homotopy Transitive {#ex:path-homotopy-transitive}
> **Problem.** Sketch transitivity of path homotopy.
> **Setup.** Paste homotopies.
> **Steps.**
> 1. Run the first homotopy for `t<=1/2`.
> 2. Run the second for `t>=1/2`.
> 3. They agree at the middle.
> **Answer.** Transitivity holds.
> **Check.** Pasting lemma supplies continuity.

## Common Failure Mode

The common failure is writing a homotopy formula that is continuous in an ambient space but leaves the target. Repair it by checking both continuity on `X x I` and target-staying.

## Practice Directions

- Write the homotopy as `H:X x I->Y`.
- Check endpoint maps at `t=0` and `t=1`.
- Check target-staying for every `t`.
- For relative homotopy or deformation retracts, check fixed-set equations.
- Use pasting only after the formulas agree on the overlap.

## Replies

To the first objection: pointwise deformation is not enough; it must assemble into a continuous product-space map.

To the second objection: homotopy equivalence preserves homotopy invariants, but it is weaker than homeomorphism.

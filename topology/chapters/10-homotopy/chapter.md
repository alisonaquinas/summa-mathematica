---
title: Homotopy
status: tested
sources:
  - topology-repo-derived §10
kg_deps:
  def:topology-homotopy: []
  def:topology-homotopy:
    - def:topology-homotopy
  def:topology-path-homotopy:
    - def:topology-homotopy
  def:topology-homotopy-equivalence:
    - def:topology-homotopy
  def:topology-deformation-retract:
    - def:topology-homotopy
  thm:topology-homotopy-test:
    - def:topology-homotopy
    - def:topology-homotopy
    - def:topology-path-homotopy
    - def:topology-homotopy-equivalence
    - def:topology-deformation-retract
exports:
  - def:topology-homotopy
  - def:topology-homotopy
  - def:topology-path-homotopy
  - def:topology-homotopy-equivalence
  - def:topology-deformation-retract
  - thm:topology-homotopy-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does homotopy record continuous deformation while preserving endpoints or maps as required?

## Objections

One objection says homotopy is only a picture of bending.

Another objection says any two paths with the same endpoints should be homotopic.

## On The Contrary

A homotopy is a continuous map on a product with parameters; endpoint and subspace restrictions are part of the data.

## Main Answer

> [!def] Homotopy {#def:topology-homotopy}
> Homotopy are treated here through explicit data, allowed tests, and verification obligations.

> [!def] Homotopy {#def:topology-homotopy}
> A homotopy from `f:X->Y` to `g:X->Y` is a continuous map `H:X x [0,1]->Y` with `H(x,0)=f(x)` and `H(x,1)=g(x)`.

> [!def] Path Homotopy {#def:topology-path-homotopy}
> A path homotopy keeps endpoints fixed throughout the deformation.

> [!def] Homotopy Equivalence {#def:topology-homotopy-equivalence}
> Spaces are homotopy equivalent when maps between them compose to maps homotopic to the respective identities.

> [!def] Deformation Retract {#def:topology-deformation-retract}
> A deformation retract contracts a space onto a subspace while fixing that subspace pointwise.

The working discipline in this chapter is to state the topology before applying a theorem.

The combined map in both variables must be continuous.

Path homotopy is stricter than ordinary homotopy because endpoints are fixed.

Homotopy equivalence is weaker than homeomorphism.

### Working Method

1. Name the maps, domain, codomain, and restrictions.
2. Write or justify `H(x,t)`.
3. Check start and end equations.
4. Check endpoint or subspace-fixing conditions.
5. Use holes or invariants when proving no homotopy exists.

> [!thm] Homotopy Test {#thm:topology-homotopy-test}
> A solution about homotopy is complete when it identifies the space and topology, states the relevant definition or construction, checks all hypotheses, performs the required open-set, cover, path, or invariant test, and explains why the conclusion is preserved.
> [!proof]
> The space and topology fix the object. The definition or construction supplies the legal test. Hypothesis checks prevent importing stronger metric, Hausdorff, compactness, or path assumptions. The final verification shows that the conclusion follows from the topology actually present.

> [!example] Straight Line Homotopy {#ex:straight-line-homotopy}
> **Problem.** Show two maps `f,g:X->R^n` are homotopic when both are continuous.
> **Setup.** Use convexity of `R^n`.
> **Steps.**
> 1. Define `H(x,t)=(1-t)f(x)+t g(x)`.
> 2. The formula is continuous.
> 3. At `t=0` it is `f`, and at `t=1` it is `g`.
> **Answer.** The maps are homotopic.
> **Check.** Convex codomain is the key hypothesis.

> [!example] Circle Hole Warning {#ex:circle-hole-warning}
> **Problem.** Explain why a loop around the missing origin in `R^2 minus {0}` is not obviously null-homotopic.
> **Setup.** Use the target-space restriction.
> **Steps.**
> 1. A filling disk would cross the missing origin.
> 2. A legal homotopy must stay in `R^2 minus {0}`.
> 3. The fundamental group later detects this obstruction.
> **Answer.** The visual filling is not a valid proof.
> **Check.** The codomain restriction is active for every `t`.

## Common Failure Mode

The common failure is drawing a deformation that leaves the target space or moves fixed endpoints. Repair it by returning to the exact definition.

## Practice Directions

- Verify a routine example directly from the definition.
- Diagnose a near-miss where one hypothesis fails.
- Build an example in a finite space or a familiar metric space.
- Explain which theorem is legal and which stronger theorem would need more hypotheses.

## Replies

To the first objection: Pictures help only after the continuous parameter map and restrictions are clear.

To the second objection: Same endpoints do not guarantee path homotopy in spaces with holes.

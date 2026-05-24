---
title: Separation Axioms
status: tested
sources:
  - topology-repo-derived §8
kg_deps:
  def:topology-separation-axioms: []
  def:topology-t0-space:
    - def:topology-separation-axioms
  def:topology-t1-space:
    - def:topology-separation-axioms
  def:topology-hausdorff-space:
    - def:topology-separation-axioms
  def:topology-normal-space:
    - def:topology-separation-axioms
  thm:topology-separation-axioms-test:
    - def:topology-separation-axioms
    - def:topology-t0-space
    - def:topology-t1-space
    - def:topology-hausdorff-space
    - def:topology-normal-space
exports:
  - def:topology-separation-axioms
  - def:topology-t0-space
  - def:topology-t1-space
  - def:topology-hausdorff-space
  - def:topology-normal-space
  - thm:topology-separation-axioms-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do separation axioms measure how well open sets distinguish points and closed sets?

## Objections

One objection says Hausdorff is automatic because familiar spaces have it.

Another objection says `T0`, `T1`, and `T2` are only labels.

## On The Contrary

Separation axioms are hypotheses that decide whether points are closed, limits are unique, and compact subsets behave like closed sets.

## Main Answer

> [!def] Separation Axioms {#def:topology-separation-axioms}
> Separation axioms are treated here through explicit data, allowed tests, and verification obligations.

> [!def] T0 Space {#def:topology-t0-space}
> A space is `T0` when any two distinct points can be distinguished by some open set containing one and not the other.

> [!def] T1 Space {#def:topology-t1-space}
> A space is `T1` when every singleton is closed.

> [!def] Hausdorff Space {#def:topology-hausdorff-space}
> A space is Hausdorff when any two distinct points have disjoint open neighborhoods.

> [!def] Normal Space {#def:topology-normal-space}
> A normal space separates disjoint closed sets by disjoint open neighborhoods, with `T1` often included by convention.

The working discipline in this chapter is to state the topology before applying a theorem.

Hausdorff implies `T1`, and `T1` implies `T0`; converses fail.

The Sierpinski space is `T0` but not `T1`.

Hausdorff hypotheses support unique limits and the theorem that compact subsets are closed.

### Working Method

1. Choose two distinct points or two closed sets.
2. Write the exact neighborhoods required.
3. For failure, find a pair that cannot be separated.
4. Use singleton closedness for `T1`.
5. Do not invoke Hausdorff consequences before proving Hausdorff.

> [!thm] Separation Axioms Test {#thm:topology-separation-axioms-test}
> A solution about separation axioms is complete when it identifies the space and topology, states the relevant definition or construction, checks all hypotheses, performs the required open-set, cover, path, or invariant test, and explains why the conclusion is preserved.
> [!proof]
> The space and topology fix the object. The definition or construction supplies the legal test. Hypothesis checks prevent importing stronger metric, Hausdorff, compactness, or path assumptions. The final verification shows that the conclusion follows from the topology actually present.

> [!example] Sierpinski Separation {#ex:sierpinski-separation}
> **Problem.** Classify `{0,1}` with opens `{emptyset,{1},X}` as `T0` or `T1`.
> **Setup.** Check the pair `0,1`.
> **Steps.**
> 1. The open set `{1}` contains `1` and not `0`.
> 2. No open set contains `0` while missing `1`.
> 3. So `T0` holds and `T1` fails.
> **Answer.** The space is `T0` but not `T1`.
> **Check.** Direction matters.

> [!example] Cofinite T1 {#ex:cofinite-t1}
> **Problem.** Show the cofinite topology on an infinite set is `T1`.
> **Setup.** Use singleton complements.
> **Steps.**
> 1. For any `x`, `X minus {x}` is cofinite and open.
> 2. Therefore `{x}` is closed.
> 3. All singletons are closed.
> **Answer.** The cofinite topology is `T1`.
> **Check.** It is not usually Hausdorff because two nonempty cofinite opens intersect.

## Common Failure Mode

The common failure is assuming familiar metric separation properties without proof. Repair it by returning to the exact definition.

## Practice Directions

- Verify a routine example directly from the definition.
- Diagnose a near-miss where one hypothesis fails.
- Build an example in a finite space or a familiar metric space.
- Explain which theorem is legal and which stronger theorem would need more hypotheses.

## Replies

To the first objection: Hausdorff is automatic for metric spaces, not arbitrary topological spaces.

To the second objection: The labels control real consequences such as singleton closedness and uniqueness of limits.

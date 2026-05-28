---
title: Combinatorial Designs
status: tested
sources:
  - graph-theory-combinatorics-repo-derived §12
kg_deps:
  def:graph-theory-combinatorics-combinatorial-designs: []
  thm:graph-theory-combinatorics-combinatorial-designs-test:
    - def:graph-theory-combinatorics-combinatorial-designs
  thm:graph-theory-combinatorics-combinatorial-designs-method:
    - def:graph-theory-combinatorics-combinatorial-designs
exports:
  - def:graph-theory-combinatorics-combinatorial-designs
  - thm:graph-theory-combinatorics-combinatorial-designs-test
  - thm:graph-theory-combinatorics-combinatorial-designs-method
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

When can blocks cover points with exactly controlled incidence?

## Objections

1. Parameter equations can be mistaken for existence theorems.
2. The Fano plane can be named without showing its incidences.
3. Design theory source support can be overstated beyond the local shelf.

## On The Contrary

A reliable solution begins by naming the object, the hypotheses, and the certificate the final line must provide.

## Main Answer

> [!def] Combinatorial Designs Core Definition {#def:graph-theory-combinatorics-combinatorial-designs}
> A `t-(v,k,lambda)` design is a set of v points and k-element blocks such that every t-subset of points lies in exactly lambda blocks.

> [!thm] Combinatorial Designs Main Theorem {#thm:graph-theory-combinatorics-combinatorial-designs-test}
> In a `2-(v,k,lambda)` design, the number b of blocks and the replication number r satisfy `bk=vr` and `r(k-1)=lambda(v-1)`.
> [!proof]
> Count point-block incidences two ways to get `bk=vr`. Then fix a point p and count pairs `(q,B)` where `q!=p` and B contains both p and q. There are `r(k-1)` such pairs by blocks through p, and `lambda(v-1)` by choosing q first.

> [!thm] Combinatorial Designs Method Check {#thm:graph-theory-combinatorics-combinatorial-designs-method}
> A method is valid only when its output certificate proves the requested direction.
> [!proof]
> The final certificate must imply the claim. A construction, obstruction, equality, upper bound, lower bound, or existence proof has a specific logical direction; using the wrong type leaves a gap.

Load-bearing ideas:

- Incidence structures have points, blocks, and containment.
- BIBD means the `t=2` case with constant block size and pair coverage.
- Parameter equations are necessary conditions.
- Incidence matrices encode designs algebraically.
- Resolvable and symmetric designs are extra structure, not automatic.

Teaching development:

The Fano plane is the standard small example: 7 points, 7 lines, each line has 3 points, each point lies on 3 lines, and each pair of points lies on exactly one line.

A concrete block list for the Fano plane on points `{0,...,6}` is `{0,1,3}`, `{1,2,4}`, `{2,3,5}`, `{3,4,6}`, `{4,5,0}`, `{5,6,1}`, `{6,0,2}`. Modular patterns are convenient, but incidence must still be checked.

This chapter is intentionally conservative about sources: local graph and enumerative sources support incidence counting and examples, but the repository does not currently expose a dedicated normalized design-theory primary cache.

A structural picture for the workflow:

```mermaid
graph TD
  P[points] --> I[incidences]
  B[blocks] --> I
  I --> E[parameter equations]
  I --> M[incidence matrix]
```

Worked examples:

> [!example] Verify Fano parameters. {#ex:12-combinatorial-designs-designs-fano-parameters}
> **Problem.** Verify Fano parameters.
>
> **Setup.** Use `v=7`, `k=3`, `lambda=1`.
>
> **Answer.** `r(k-1)=6`, so `r=3`; `bk=vr` gives `b=7`.
>
> **Check.** Matches the Fano plane.

> [!example] Can a `2-(6,3,1)` design exist? {#ex:12-combinatorial-designs-designs-nonexistence}
> **Problem.** Can a `2-(6,3,1)` design exist?
>
> **Setup.** `r(k-1)=lambda(v-1)` gives `2r=5`.
>
> **Answer.** No, r is not integral.
>
> **Check.** Parameter failure proves nonexistence.

> [!example] What does a row sum in the incidence matrix count? {#ex:12-combinatorial-designs-designs-incidence-matrix}
> **Problem.** What does a row sum in the incidence matrix count?
>
> **Setup.** Rows are points and columns are blocks.
>
> **Answer.** A row sum is the number of blocks containing that point, r.
>
> **Check.** Column sums are block sizes k.

> [!example] If parameters are integral, does a design exist? {#ex:12-combinatorial-designs-designs-sufficiency-warning}
> **Problem.** If parameters are integral, does a design exist?
>
> **Setup.** No general sufficiency follows from the two equations.
>
> **Answer.** Further construction or nonexistence theory is needed.
>
> **Check.** Necessary is not sufficient.

## Teaching Audit Deepening

The 2026-05-28 teaching audit asked this chapter to move beyond primer coverage. The examples below add one proof certificate and one procedural workflow with the checks a student must learn to perform.

> [!example] BIBD equations {#ex:12-combinatorial-designs-audit-proof}
> **Problem.** Derive vr=bk and lambda(v-1)=r(k-1).
>
> **Setup.** Count incidences globally and around a fixed point.
>
> **Steps.**
> 1. Count point-block incidences as vr and bk.
> 2. Fix a point p.
> 3. Count pairs (q,B) with p and q in B in two ways.
>
> **Answer.** vr=bk and lambda(v-1)=r(k-1).
> **Check.** These are necessary, not sufficient.

> [!example] Fano pair verification {#ex:12-combinatorial-designs-audit-procedure}
> **Problem.** Verify lambda=1 for a seven-block Fano plane list.
>
> **Setup.** Expand each 3-point block into unordered pairs.
>
> **Steps.**
> 1. Each block contributes three pairs.
> 2. Seven blocks produce 21 pair occurrences.
> 3. Check that the 21 pairs are distinct.
>
> **Answer.** Every pair occurs exactly once.
> **Check.** The count alone is insufficient without the no-repeat check.

## Working Method

1. Classify the object and the requested certificate.
1. State the hypotheses before using a theorem or formula.
1. Compute or construct with labels, order, and boundary cases visible.
1. Verify that the certificate proves the requested direction.
1. Test a small case or known obstruction.

## Common Failure Mode

The recurring failure is a type mismatch: a computation is correct, but it proves a different claim. Repair it by naming the certificate type before the final line.

## Replies

Formula lists are secondary to object models. Theorem names are useful only with hypotheses. Boundary cases are part of the proof, because they expose hidden assumptions.

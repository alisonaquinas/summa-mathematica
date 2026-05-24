---
title: Combinatorial Designs
status: tested
sources:
  - graph-theory-combinatorics-repo-derived §1
kg_deps:
  def:graph-theory-combinatorics-combinatorial-designs: []
  thm:graph-theory-combinatorics-combinatorial-designs-test:
    - def:graph-theory-combinatorics-combinatorial-designs
exports:
  - def:graph-theory-combinatorics-combinatorial-designs
  - thm:graph-theory-combinatorics-combinatorial-designs-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do design parameters encode uniform incidence?

## Objections

One objection treats this as a pattern-matching topic. Another treats the theorem name as a substitute for hypotheses. A third postpones edge cases until after the answer.

## On The Contrary

A teachable solution states the object, the hypotheses, the construction, and the certificate that proves the required conclusion.

## Main Answer

> [!def] Combinatorial Designs Core Definition {#def:graph-theory-combinatorics-combinatorial-designs}
> A t-(v,k,lambda) design has v points and k-subset blocks such that every t-subset of points lies in exactly lambda blocks. A BIBD is a 2-(v,k,lambda) design.

> [!thm] Combinatorial Designs Main Theorem {#thm:graph-theory-combinatorics-combinatorial-designs-test}
> For a 2-(v,k,lambda) design with b blocks and replication number r, bk=vr and r(k-1)=lambda(v-1). Hence b=lambda v(v-1)/(k(k-1)).
> [!proof]
> Count point-block incidences by blocks and by points to get bk=vr. Fix a point x and
> count pairs (y,B) where y is not x and B contains x,y. This gives lambda(v-1)=r(k-1).
> Substitute r into bk=vr.

The load-bearing ideas are:

- Blocks are k-subsets of the point set.
- Incidence means point lies in block.
- BIBD equations give necessary integrality tests.
- The Fano plane is a 2-(7,3,1) design.
- Parameter equations are necessary, not always sufficient.

Working sequence:

1. points and blocks.
1. incidence.
1. t-(v,k,lambda) designs.
1. BIBDs.
1. replication number.
1. parameter equations.

> [!example] Fano parameters {#ex:12-combinatorial-designs-routine}
> **Problem.** Check v=7,k=3,lambda=1 for the Fano plane.
>
> **Setup.** r(k-1)=lambda(v-1) gives 2r=6, so r=3. Then 3b=7*3.
>
> **Answer.** b=7 and r=3.
>
> **Check.** The known Fano plane matches the equations.

> [!example] Nonexistence by integrality {#ex:12-combinatorial-designs-diagnostic}
> **Problem.** Can a 2-(6,3,1) design exist?
>
> **Setup.** 2r=5 from r(k-1)=lambda(v-1).
>
> **Answer.** No, since r is not an integer.
>
> **Check.** Parameter arithmetic can rule out designs.

## Working Method

1. Name the exact object and target.
2. Check the theorem or algorithm hypotheses.
3. Carry out the count, construction, proof, or obstruction.
4. Verify that the final certificate proves the requested direction.
5. Test a small boundary case.

## Common Failure Mode

The common failure is using a topic label where a certificate is needed. The repair is to state whether the last line proves an equality, construction, upper bound, lower bound, existence statement, or impossibility statement.

## Replies

Procedures are useful only after definitions fix the object. Theorem names matter only with their hypotheses. Edge cases are not cosmetic; they often reveal the wrong model.

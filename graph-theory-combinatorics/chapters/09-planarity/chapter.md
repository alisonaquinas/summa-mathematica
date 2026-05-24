---
title: Planarity
status: tested
sources:
  - graph-theory-combinatorics-repo-derived §1
kg_deps:
  def:graph-theory-combinatorics-planarity: []
  thm:graph-theory-combinatorics-planarity-test:
    - def:graph-theory-combinatorics-planarity
exports:
  - def:graph-theory-combinatorics-planarity
  - thm:graph-theory-combinatorics-planarity-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How can a drawing be turned into a proof of planarity or nonplanarity?

## Objections

One objection treats this as a pattern-matching topic. Another treats the theorem name as a substitute for hypotheses. A third postpones edge cases until after the answer.

## On The Contrary

A teachable solution states the object, the hypotheses, the construction, and the certificate that proves the required conclusion.

## Main Answer

> [!def] Planarity Core Definition {#def:graph-theory-combinatorics-planarity}
> A graph is planar if it has a crossing-free drawing. A plane graph is a fixed embedding, whose complementary regions are faces.

> [!thm] Planarity Main Theorem {#thm:graph-theory-combinatorics-planarity-test}
> Euler formula: every connected plane graph has n-m+f=2. Consequently simple planar graphs satisfy m<=3n-6, and simple bipartite planar graphs satisfy m<=2n-4.
> [!proof]
> If the graph is a tree, m=n-1 and f=1. If there is a cycle, delete one cycle edge;
> connectedness remains while m and f both decrease by 1. Repeating reaches a tree, so
> n-m+f stays 2. Face-length bounds give the edge inequalities.

The load-bearing ideas are:

- Planar means some embedding exists; plane means one is fixed.
- Every connected plane graph satisfies n-m+f=2.
- Simple planar graphs have m<=3n-6 for n>=3.
- Simple bipartite planar graphs have m<=2n-4.
- K5 and K3,3 are standard nonplanar obstructions.

Working sequence:

1. planar versus plane graph.
1. embeddings.
1. faces.
1. Euler formula.
1. edge bound m<=3n-6.
1. bipartite planar bound.

> [!example] K3,3 obstruction {#ex:09-planarity-routine}
> **Problem.** Use Euler bounds to prove K3,3 is nonplanar.
>
> **Setup.** K3,3 is bipartite with n=6 and m=9.
>
> **Answer.** Bipartite planar graphs have m<=2n-4=8, contradiction.
>
> **Check.** The bipartite bound is the right one.

> [!example] Bad drawing trap {#ex:09-planarity-diagnostic}
> **Problem.** Does a drawing with crossings prove nonplanarity?
>
> **Setup.** No. Planarity asks whether some crossing-free drawing exists.
>
> **Answer.** Need an invariant obstruction or a proof no embedding exists.
>
> **Check.** A messy drawing is not a theorem.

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

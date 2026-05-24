---
title: Matching
status: tested
sources:
  - graph-theory-combinatorics-repo-derived §1
kg_deps:
  def:graph-theory-combinatorics-matching: []
  thm:graph-theory-combinatorics-matching-test:
    - def:graph-theory-combinatorics-matching
exports:
  - def:graph-theory-combinatorics-matching
  - thm:graph-theory-combinatorics-matching-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How can a matching problem be proved possible or impossible?

## Objections

One objection treats this as a pattern-matching topic. Another treats the theorem name as a substitute for hypotheses. A third postpones edge cases until after the answer.

## On The Contrary

A teachable solution states the object, the hypotheses, the construction, and the certificate that proves the required conclusion.

## Main Answer

> [!def] Matching Core Definition {#def:graph-theory-combinatorics-matching}
> A matching is a set of pairwise disjoint edges. In a bipartite graph with left part X and right part Y, a matching saturates X when every vertex of X is matched.

> [!thm] Matching Main Theorem {#thm:graph-theory-combinatorics-matching-test}
> Hall theorem: a finite bipartite graph has a matching saturating X if and only if |N(S)|>=|S| for every S subset X.
> [!proof]
> If S is saturated, its matched partners are distinct vertices in N(S), so Hall is
> necessary. For sufficiency, induct on |X|. Either all proper nonempty subsets have
> strict inequality, so one matched pair can be deleted safely, or some subset is tight
> and the problem splits into that subset and its complement. Induction combines the
> matchings.

The load-bearing ideas are:

- Maximal means no edge can be added; maximum means largest size.
- Augmenting paths increase matching size by flipping edge status.
- Hall obstruction is a set S with |N(S)|<|S|.
- Hall must be checked for all subsets, not only vertices.
- Konig duality compares maximum matching with minimum vertex cover in bipartite graphs.

Working sequence:

1. matchings.
1. maximal versus maximum.
1. perfect matching.
1. bipartite graphs.
1. alternating paths.
1. augmenting paths.

> [!example] Hall construction {#ex:06-matching-routine}
> **Problem.** Left vertices a,b,c have N(a)={1,2}, N(b)={2,3}, N(c)={2}. Find a saturating matching.
>
> **Setup.** Vertex c must use 2; then a can use 1 and b can use 3.
>
> **Answer.** {a1,b3,c2} saturates the left side.
>
> **Check.** The tight singleton guides the construction.

> [!example] Hall obstruction {#ex:06-matching-diagnostic}
> **Problem.** Left vertices a,b,c have N(a)=N(b)={1}, N(c)={2,3}. Why no saturating matching?
>
> **Setup.** For S={a,b}, N(S)={1}.
>
> **Answer.** |N(S)|=1<2, so Hall fails.
>
> **Check.** The obstruction is a subset, not a bad greedy choice.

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

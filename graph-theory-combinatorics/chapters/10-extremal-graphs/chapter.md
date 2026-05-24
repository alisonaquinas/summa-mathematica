---
title: Extremal Graphs
status: tested
sources:
  - graph-theory-combinatorics-repo-derived §1
kg_deps:
  def:graph-theory-combinatorics-extremal-graphs: []
  thm:graph-theory-combinatorics-extremal-graphs-test:
    - def:graph-theory-combinatorics-extremal-graphs
exports:
  - def:graph-theory-combinatorics-extremal-graphs
  - thm:graph-theory-combinatorics-extremal-graphs-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does forbidding one subgraph force a global edge bound?

## Objections

One objection treats this as a pattern-matching topic. Another treats the theorem name as a substitute for hypotheses. A third postpones edge cases until after the answer.

## On The Contrary

A teachable solution states the object, the hypotheses, the construction, and the certificate that proves the required conclusion.

## Main Answer

> [!def] Extremal Graphs Core Definition {#def:graph-theory-combinatorics-extremal-graphs}
> The extremal number ex(n,F) is the maximum number of edges in an n-vertex graph with no copy of F. The Turan graph T(n,r) is the balanced complete r-partite graph.

> [!thm] Extremal Graphs Main Theorem {#thm:graph-theory-combinatorics-extremal-graphs-test}
> Mantel theorem: every triangle-free n-vertex graph has at most floor(n^2/4) edges, achieved by the balanced complete bipartite graph.
> [!proof]
> Choose a maximum-degree vertex v with degree d. Its neighbors are independent, or a
> triangle appears. Counting edges across the split gives at most d(n-d), which is at
> most floor(n^2/4). The balanced complete bipartite graph reaches that count and has no
> triangle.

The load-bearing ideas are:

- A construction gives a lower bound for ex(n,F).
- An upper-bound proof shows every denser graph contains F.
- Mantel computes ex(n,K3).
- Turan generalizes this to K_{r+1}.
- Exact and asymptotic extremal questions require different certificates.

Working sequence:

1. forbidden subgraphs.
1. extremal number ex(n,F).
1. Mantel theorem.
1. complete multipartite construction.
1. Turan graph T(n,r).
1. Turan theorem statement.

> [!example] Mantel computation {#ex:10-extremal-graphs-routine}
> **Problem.** Find ex(7,K3).
>
> **Setup.** Mantel gives floor(7^2/4)=12, achieved by K3,4.
>
> **Answer.** ex(7,K3)=12.
>
> **Check.** Construction and upper bound match.

> [!example] Forbidden graph precision {#ex:10-extremal-graphs-diagnostic}
> **Problem.** Why is K4-free not the same as triangle-free?
>
> **Setup.** K3 is K4-free but contains a triangle.
>
> **Answer.** The forbidden graph must be named exactly.
>
> **Check.** Mantel applies to K3-free graphs only.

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

---
title: Graph Basics
status: tested
sources:
  - graph-theory-combinatorics-repo-derived §1
kg_deps:
  def:graph-theory-combinatorics-graph-basics: []
  thm:graph-theory-combinatorics-graph-basics-test:
    - def:graph-theory-combinatorics-graph-basics
exports:
  - def:graph-theory-combinatorics-graph-basics
  - thm:graph-theory-combinatorics-graph-basics-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

What data must be fixed before graph statements become meaningful?

## Objections

One objection treats this as a pattern-matching topic. Another treats the theorem name as a substitute for hypotheses. A third postpones edge cases until after the answer.

## On The Contrary

A teachable solution states the object, the hypotheses, the construction, and the certificate that proves the required conclusion.

## Main Answer

> [!def] Graph Basics Core Definition {#def:graph-theory-combinatorics-graph-basics}
> A simple graph G=(V,E) has vertices V and edges E, where each edge is a two-element subset of V. Degree counts incident edges. Walks may repeat; paths do not repeat vertices.

> [!thm] Graph Basics Main Theorem {#thm:graph-theory-combinatorics-graph-basics-test}
> Handshaking lemma: sum_v deg(v)=2|E|. Therefore every finite graph has an even number of odd-degree vertices.
> [!proof]
> Count incidences (v,e). By vertices this is sum_v deg(v). By edges it is 2|E|, since
> each edge has two endpoints. An even total degree sum forces an even number of odd
> summands.

The load-bearing ideas are:

- K_n has binomial(n,2) edges.
- C_n has all degrees 2; P_n has two endpoints of degree 1.
- Components are maximal connected subgraphs.
- Isomorphism preserves adjacency, degrees, components, and cycle structure.
- Bipartite graphs split vertices so every edge crosses the split.

Working sequence:

1. simple graphs and multigraph boundary.
1. vertices and edges.
1. degree.
1. walks trails paths cycles.
1. subgraphs.
1. connected components.

> [!example] Degree sequence {#ex:04-graph-basics-routine}
> **Problem.** A graph has degree sequence 3,3,2,2,2,0. How many edges does it have?
>
> **Setup.** The degree sum is 12.
>
> **Answer.** The graph has 6 edges, and the degree-0 vertex is an isolated component.
>
> **Check.** Handshaking gives edges but not full structure.

> [!example] Invariant not complete {#ex:04-graph-basics-diagnostic}
> **Problem.** Two graphs have degree sequence 2,2,2,2,2,2. Must they be isomorphic?
>
> **Setup.** No: C6 and two disjoint triangles have that sequence.
>
> **Answer.** They differ by number of connected components.
>
> **Check.** Degree sequence is useful but incomplete.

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

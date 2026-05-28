---
title: Graph Basics
status: tested
sources:
  - graph-theory-combinatorics-repo-derived §4
kg_deps:
  def:graph-theory-combinatorics-graph-basics: []
  thm:graph-theory-combinatorics-graph-basics-test:
    - def:graph-theory-combinatorics-graph-basics
  thm:graph-theory-combinatorics-graph-basics-method:
    - def:graph-theory-combinatorics-graph-basics
exports:
  - def:graph-theory-combinatorics-graph-basics
  - thm:graph-theory-combinatorics-graph-basics-test
  - thm:graph-theory-combinatorics-graph-basics-method
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

What data define a graph, and which invariants survive relabeling?

## Objections

1. A drawing can make graph equality look visual.
2. Simple graphs, multigraphs, and digraphs can be conflated.
3. Degree sequence can be mistaken for a complete isomorphism test.

## On The Contrary

A reliable solution begins by naming the object, the hypotheses, and the certificate the final line must provide.

## Main Answer

> [!def] Graph Basics Core Definition {#def:graph-theory-combinatorics-graph-basics}
> A simple graph is a vertex set together with a set of two-element vertex subsets called edges; labels name vertices but do not create structure by themselves.

> [!thm] Graph Basics Main Theorem {#thm:graph-theory-combinatorics-graph-basics-test}
> In every finite undirected graph, the sum of all vertex degrees is twice the number of edges, so the number of odd-degree vertices is even.
> [!proof]
> Each edge has two ends. Counting edge ends by edges gives `2|E|`; counting the same ends by incident vertices gives `sum deg(v)`. The sum is even, and only odd-degree terms affect parity, so an even number of them must occur.

> [!thm] Graph Basics Method Check {#thm:graph-theory-combinatorics-graph-basics-method}
> A method is valid only when its output certificate proves the requested direction.
> [!proof]
> The final certificate must imply the claim. A construction, obstruction, equality, upper bound, lower bound, or existence proof has a specific logical direction; using the wrong type leaves a gap.

Load-bearing ideas:

- Graph properties must be invariant under relabeling.
- Walks may repeat vertices; paths do not.
- Connected components partition the vertex set.
- Digraphs use ordered edges and split degree into in-degree and out-degree.
- Standard families include paths, cycles, complete graphs, complete bipartite graphs, and wheels.

Teaching development:

A graph drawing is evidence only when it encodes the adjacency relation. Crossed segments do not automatically create vertices, and moving vertices in the plane does not change the abstract graph.

Degree sequence is a fast obstruction: graphs with different sorted degree sequences cannot be isomorphic. It is not a full test; nonisomorphic graphs can share the same sequence.

Subgraphs arise by deleting vertices or edges. Induced subgraphs delete vertices and keep every edge whose endpoints remain; this distinction matters in forbidden-subgraph problems.

A structural picture for the workflow:

```mermaid
graph LR
  P1((1)) --- P2((2)) --- P3((3)) --- P4((4))
  C1((a)) --- C2((b)) --- C3((c)) --- C4((d)) --- C1
```

Worked examples:

> [!example] A graph has degrees `3,3,2,2,2`. How many edges? {#ex:04-graph-basics-graph-basics-handshaking}
> **Problem.** A graph has degrees `3,3,2,2,2`. How many edges?
>
> **Setup.** Sum degrees: 12.
>
> **Answer.** There are 6 edges.
>
> **Check.** The sum is even, so parity is possible.

> [!example] Can degree sequences `3,2,2,1` and `2,2,2,2` describe isomorphic graphs? {#ex:04-graph-basics-graph-basics-isomorphism-obstruction}
> **Problem.** Can degree sequences `3,2,2,1` and `2,2,2,2` describe isomorphic graphs?
>
> **Setup.** Isomorphism preserves degrees vertex by vertex after relabeling.
>
> **Answer.** No.
>
> **Check.** Different sorted degree sequences obstruct isomorphism.

> [!example] A graph consists of a triangle and a path on four vertices. How many components? {#ex:04-graph-basics-graph-basics-components}
> **Problem.** A graph consists of a triangle and a path on four vertices. How many components?
>
> **Setup.** The triangle and path have no edge between them.
>
> **Answer.** Two components.
>
> **Check.** Component count is label-invariant.

> [!example] Does a directed edge `u->v` contribute to the same degree counts as an undirected edge? {#ex:04-graph-basics-graph-basics-boundary}
> **Problem.** Does a directed edge `u->v` contribute to the same degree counts as an undirected edge?
>
> **Setup.** In a digraph it contributes 1 to out-degree of u and 1 to in-degree of v.
>
> **Answer.** No; use the directed model.
>
> **Check.** The object must be fixed before applying theorems.

## Teaching Audit Deepening

The 2026-05-28 teaching audit asked this chapter to move beyond primer coverage. The examples below add one proof certificate and one procedural workflow with the checks a student must learn to perform.

> [!example] Handshaking lemma {#ex:04-graph-basics-audit-proof}
> **Problem.** Prove that the degree sum of a finite simple graph is twice the edge count.
>
> **Setup.** Count endpoint incidences.
>
> **Steps.**
> 1. Count incidences by vertices to get the degree sum.
> 2. Count incidences by edges to get two per edge.
> 3. Equate the two counts.
>
> **Answer.** sum deg(v)=2|E|.
> **Check.** An odd degree sum cannot occur.

> [!example] Isomorphism obstruction {#ex:04-graph-basics-audit-procedure}
> **Problem.** Reject isomorphism between graphs with degree lists (3,2,2,1,1,1) and (3,3,1,1,1,1).
>
> **Setup.** Compare invariants before searching for a relabeling.
>
> **Steps.**
> 1. Sort both degree multisets.
> 2. Use preservation of adjacency counts under isomorphism.
> 3. Stop once the multisets differ.
>
> **Answer.** The graphs are not isomorphic.
> **Check.** No drawing can repair an invariant failure.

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

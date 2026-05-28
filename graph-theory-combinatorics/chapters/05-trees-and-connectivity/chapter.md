---
title: Trees And Connectivity
status: tested
sources:
  - graph-theory-combinatorics-repo-derived §5
kg_deps:
  def:graph-theory-combinatorics-trees-and-connectivity: []
  thm:graph-theory-combinatorics-trees-and-connectivity-test:
    - def:graph-theory-combinatorics-trees-and-connectivity
  thm:graph-theory-combinatorics-trees-and-connectivity-method:
    - def:graph-theory-combinatorics-trees-and-connectivity
exports:
  - def:graph-theory-combinatorics-trees-and-connectivity
  - thm:graph-theory-combinatorics-trees-and-connectivity-test
  - thm:graph-theory-combinatorics-trees-and-connectivity-method
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do acyclicity and connectedness control the whole shape of a graph?

## Objections

1. A tree can look like any sparse connected graph.
2. A bridge and a cut vertex can be confused.
3. Connectivity certificates can be replaced by visual intuition.

## On The Contrary

A reliable solution begins by naming the object, the hypotheses, and the certificate the final line must provide.

## Main Answer

> [!def] Trees And Connectivity Core Definition {#def:graph-theory-combinatorics-trees-and-connectivity}
> A tree is a connected acyclic graph; a bridge is an edge whose deletion increases the number of connected components, and a cut vertex is a vertex whose deletion does the same.

> [!thm] Trees And Connectivity Main Theorem {#thm:graph-theory-combinatorics-trees-and-connectivity-test}
> For a finite graph on n vertices, any two of connected, acyclic, and having `n-1` edges imply the third.
> [!proof]
> A connected graph contains a spanning tree; deleting cycle edges until no cycle remains preserves connectedness and leaves a tree. A tree grows from one vertex by adding one leaf edge at a time, so it has `n-1` edges. If a connected graph has `n-1` edges, no cycle edge can be present, because deleting it would keep connectedness and produce fewer than `n-1` edges in a connected graph.

> [!thm] Trees And Connectivity Method Check {#thm:graph-theory-combinatorics-trees-and-connectivity-method}
> A method is valid only when its output certificate proves the requested direction.
> [!proof]
> The final certificate must imply the claim. A construction, obstruction, equality, upper bound, lower bound, or existence proof has a specific logical direction; using the wrong type leaves a gap.

Load-bearing ideas:

- Unique paths characterize trees.
- Every tree edge is a bridge.
- A spanning tree is a minimal connected certificate.
- Vertex cuts and edge cuts measure different failure modes.
- Menger-style theorems connect cuts to disjoint paths beyond this chapter.

Teaching development:

The unique path test is often the fastest tree proof. If two distinct simple paths join the same endpoints, their union contains a cycle. Conversely, a cycle gives two routes between vertices on it.

A bridge certificate has two parts: deleting the edge separates its endpoints, and no alternative path reconnects them. In a tree this is immediate from unique paths.

Spanning trees are useful because they preserve reachability while discarding all cycle redundancy. Algorithms can build them by breadth-first or depth-first search, but correctness rests on connectivity, not implementation.

A structural picture for the workflow:

```mermaid
graph TD
  r((r)) --- a((a))
  r --- b((b))
  a --- c((c))
  a --- d((d))
  b --- e((e))
```

Worked examples:

> [!example] A connected graph has 10 vertices and 9 edges. What can you conclude? {#ex:05-trees-and-connectivity-trees-edge-count}
> **Problem.** A connected graph has 10 vertices and 9 edges. What can you conclude?
>
> **Setup.** Connected plus `n-1` edges triggers the tree criterion.
>
> **Answer.** It is a tree.
>
> **Check.** No cycle can remain.

> [!example] In a tree, why is every edge a bridge? {#ex:05-trees-and-connectivity-trees-bridge}
> **Problem.** In a tree, why is every edge a bridge?
>
> **Setup.** Deleting edge `uv` removes the unique path from u to v.
>
> **Answer.** The graph disconnects.
>
> **Check.** Alternative path would create a cycle.

> [!example] In path `P_5`, which vertices are cut vertices? {#ex:05-trees-and-connectivity-trees-cut-vertex}
> **Problem.** In path `P_5`, which vertices are cut vertices?
>
> **Setup.** Deleting an internal vertex splits the path; deleting an endpoint does not.
>
> **Answer.** The three internal vertices are cut vertices.
>
> **Check.** Vertex deletion includes incident edges.

> [!example] How many edges must any spanning tree of a connected 8-vertex graph have? {#ex:05-trees-and-connectivity-trees-spanning}
> **Problem.** How many edges must any spanning tree of a connected 8-vertex graph have?
>
> **Setup.** A spanning tree has all 8 vertices and is a tree.
>
> **Answer.** 7 edges.
>
> **Check.** This is independent of the original graph edge count.

## Teaching Audit Deepening

The 2026-05-28 teaching audit asked this chapter to move beyond primer coverage. The examples below add one proof certificate and one procedural workflow with the checks a student must learn to perform.

> [!example] Tree edge count {#ex:05-trees-and-connectivity-audit-proof}
> **Problem.** Prove that every tree on n vertices has n-1 edges.
>
> **Setup.** Induct by deleting a leaf.
>
> **Steps.**
> 1. Find a leaf in a nontrivial finite tree.
> 2. Delete the leaf and its incident edge.
> 3. Apply induction and add the edge back.
>
> **Answer.** A tree on n vertices has n-1 edges.
> **Check.** Connectedness and acyclicity are both used.

> [!example] Bridge and cut-vertex check {#ex:05-trees-and-connectivity-audit-procedure}
> **Problem.** In a triangle with a path c-d-e attached, find bridges and cut vertices.
>
> **Setup.** Edges on cycles are not bridges; articulation points disconnect the remainder.
>
> **Steps.**
> 1. Mark triangle edges as non-bridges.
> 2. Test cd and de by deletion.
> 3. Remove c and d as vertex tests.
>
> **Answer.** Bridges are cd and de; cut vertices are c and d.
> **Check.** The leaf e is not a cut vertex.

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

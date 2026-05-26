---
title: Graphs
status: tested
sources:
  - data-structures-algorithms-repo-derived §9
  - ods-python-pdf ch.12
  - open-guide-dsa-pdf ch.11
  - opendsa-everything-web graphs
kg_deps:
  def:data-structures-algorithms-graphs: []
  thm:data-structures-algorithms-graphs-test:
    - def:data-structures-algorithms-graphs
exports:
  - def:data-structures-algorithms-graphs
  - thm:data-structures-algorithms-graphs-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Graphs

### Teaching Target

This remediated chapter teaches from the DSA source spine: [cite: ods-python-pdf], [cite: open-guide-dsa-pdf], [cite: opendsa-everything-web].

Load-bearing ideas:

- vertices and edges
- directed graphs
- degree
- paths and components
- adjacency list
- adjacency matrix

### Definitions And Contracts

> [!def] Graphs Core Idea {#def:data-structures-algorithms-graphs}
> A graph is a set of vertices plus edges connecting pairs of vertices; edges may be directed, undirected, weighted, or unweighted.

Modeling chooses what vertices and edges mean. Courses with prerequisites form a directed graph. Friendships form an undirected graph. Representation controls storage and query costs: matrices answer edge existence quickly but store `V^2`; lists store neighbor entries and fit sparse graphs.

### Pseudocode

```text
add_edge(u, v):
    Adj[u].append(v)
    if graph is undirected:
        Adj[v].append(u)
```

### Worked Trace

For directed edges `A->B`, `A->C`, `B->D`, adjacency lists are `A:[B,C]`, `B:[D]`, `C:[]`, `D:[]`. The matrix has true entries at `(A,B)`, `(A,C)`, and `(B,D)`.

### Correctness And Cost

> [!thm] Graphs Use Test {#thm:data-structures-algorithms-graphs-test}
> A solution is complete only when it states the contract, traces the construction, gives a correctness reason, and derives the relevant cost.
> [!proof]
> The contract fixes the required output. The invariant, recurrence, exchange step, or representation rule explains why the construction returns that output. The cost follows from the operations actually performed.

Adjacency-list storage is `Theta(V+E)` for directed graphs and `Theta(V+2E)` for undirected graphs. Matrix storage is `Theta(V^2)` regardless of edge count. Dense graphs may justify matrices; sparse graphs usually favor lists.

### Failure Diagnostics

Do not use a huge matrix for a sparse graph. Do not forget both directions for undirected edges. Do not model irreversible transitions as undirected edges.

### Worked Examples

#### Worked Example 1: List representation

**Problem.** Represent triangle `A-B`, `B-C`, `C-A` by adjacency lists.

**Solution.** `A:[B,C]`, `B:[A,C]`, `C:[B,A]`; six total neighbor entries.

#### Worked Example 2: Modeling

**Problem.** Model subway stations and direct tracks.

**Solution.** Stations are vertices; track segments are edges; weights can be travel times.

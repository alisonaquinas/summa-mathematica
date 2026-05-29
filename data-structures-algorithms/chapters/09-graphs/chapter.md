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

Question: what should be a vertex, what should be an edge, and which
representation makes the required queries cheap?

Graph modeling comes before graph algorithms. Direction, weight, multiplicity,
and representation all change the meaning and cost of later traversal.

### Definitions And Contracts

> [!def] Graphs Core Idea {#def:data-structures-algorithms-graphs}
> A graph is a set of vertices plus edges connecting pairs of vertices; edges may be directed, undirected, weighted, or unweighted.

> [!def] Adjacency List {#def:09-adjacency-list}
> An adjacency-list representation stores, for each vertex, the neighbors reachable by one outgoing edge.

> [!def] Adjacency Matrix {#def:09-adjacency-matrix}
> An adjacency matrix stores edge existence or weight in a `V` by `V` table.

### Representation Table

| question | adjacency list | adjacency matrix |
|---|---:|---:|
| storage, directed | `Theta(V+E)` | `Theta(V^2)` |
| storage, undirected | `Theta(V+2E)` entries plus headers | `Theta(V^2)` |
| test edge `u->v` | `O(outdegree(u))` unless indexed | `O(1)` |
| iterate neighbors of `u` | `Theta(outdegree(u))` | `Theta(V)` |
| sparse graph fit | usually good | usually wasteful |
| dense graph fit | acceptable | often good |

### Weighted Edge Records

```text
Adj[A] = [(B, 7), (C, 2)]
Adj[B] = [(D, 4)]
Adj[C] = []
Adj[D] = []
```

This directed weighted graph says `A->B` has weight 7. It does not imply
`B->A`. If the graph is undirected, both directions must be stored or generated
by convention.

### Worked Trace

Directed edges `A->B`, `A->C`, `B->D` give lists `A:[B,C]`, `B:[D]`,
`C:[]`, `D:[]`. Matrix true entries are `(A,B)`, `(A,C)`, and `(B,D)`. The
outdegrees are `2,1,0,0`; indegrees are `0,1,1,1`.

For an undirected triangle `A-B`, `B-C`, `C-A`, adjacency lists contain six
neighbor entries: each edge appears once from each endpoint.

### Correctness And Cost

> [!thm] Graphs Use Test {#thm:data-structures-algorithms-graphs-test}
> A graph representation answer is complete only when it states vertex meaning, edge meaning, direction, weights, representation, storage cost, and query costs.
> [!proof]
> Vertices and edges define the model. Direction and weights determine legal paths and algorithm preconditions. The representation determines whether the work is proportional to vertices, edges, degree, or `V^2`.

> [!thm] Undirected List Entry Count {#thm:09-undirected-list-entry-count}
> An undirected adjacency-list graph with `V` vertices and `E` edges stores `2E` neighbor entries plus `V` list headers.
> [!proof]
> Each undirected edge `{u,v}` must be discoverable from `u` and from `v`, so it contributes one entry to each endpoint's list. The `V` headers store even isolated vertices.

### Modeling Diagnostics

- Prerequisite relationships are directed: `course -> dependent course` or the
  reverse must be declared consistently.
- A road network may be directed if one-way streets exist.
- A compatibility relation is often undirected.
- Travel time, cost, and capacity are weights; they are not all interchangeable
  for shortest-path algorithms.

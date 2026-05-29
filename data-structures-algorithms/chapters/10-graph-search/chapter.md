---
title: Graph Search
status: tested
sources:
  - data-structures-algorithms-repo-derived §10
  - ods-python-pdf ch.12
  - open-guide-dsa-pdf ch.11
  - opendsa-everything-web graph-traversal
kg_deps:
  def:data-structures-algorithms-graph-search: []
  thm:data-structures-algorithms-graph-search-test:
    - def:data-structures-algorithms-graph-search
exports:
  - def:data-structures-algorithms-graph-search
  - thm:data-structures-algorithms-graph-search-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Graph Search

### Teaching Target

Question: which frontier rule reveals the structure needed: layers, components,
cycles, or topological order?

BFS and DFS both mark vertices to avoid repeated work. BFS uses a queue and
builds unweighted distance layers. DFS uses recursion or an explicit stack and
records discovery/finish structure.

### Definitions And Contracts

> [!def] Graph Search Core Idea {#def:data-structures-algorithms-graph-search}
> Graph search explores vertices by maintaining a frontier and a visited set so every reachable vertex is processed at most once.

> [!def] BFS Layer {#def:10-bfs-layer}
> A BFS layer is the set of vertices discovered at the same unweighted distance from the start vertex.

> [!def] DFS Finish Time {#def:10-dfs-finish-time}
> DFS finish time records when all outgoing recursive searches from a vertex are complete.

### Pseudocode

```text
DFS(u):
    color[u] = gray
    for v in Adj[u]:
        if color[v] == white:
            parent[v] = u
            DFS(v)
        else if color[v] == gray:
            report directed cycle
    color[u] = black
    push u onto finish_stack
```

BFS differs by using a queue and assigning `dist[v]=dist[u]+1` when a white
neighbor is first discovered.

### Worked Traces

BFS on undirected edges `A-B`, `A-C`, `B-D`, `C-D` from `A`: queue starts
`[A]`, discovers `B,C`, then discovers `D` from `B`. Distances are
`A=0`, `B=C=1`, `D=2`. When `C` sees `D`, the vertex is already visited, so the
parent remains `B`.

DFS on directed edges `A->B`, `A->C`, `B->D`, `C->D`: visit `A`, then `B`,
then `D`; finish `D`, finish `B`; visit `C`, see finished `D`, finish `C`,
finish `A`. Reverse finish order is `A,C,B,D`, a valid topological order for
these edges.

Directed cycle trace: `A->B`, `B->C`, `C->A`. DFS colors `A,B,C` gray. When
`C` sees `A` still gray, the edge is a back edge, so no topological order
exists.

### Correctness And Cost

> [!thm] Graph Search Use Test {#thm:data-structures-algorithms-graph-search-test}
> A graph-search solution is complete only when it states BFS or DFS, frontier discipline, visited-state timing, parent/finish output, and `O(V+E)` adjacency-list cost.
> [!proof]
> The frontier rule determines exploration order. Marking on discovery prevents duplicate frontier entries. Parents record the search forest. With adjacency lists, each vertex is discovered once and each adjacency entry is scanned once.

> [!thm] DFS Topological Sort Test {#thm:10-dfs-topological-sort-test}
> Reverse DFS finish order is a topological order exactly when no directed back edge is found.
> [!proof]
> In a DAG, for every edge `u->v`, DFS finishes `v` before `u` whether `v` is found from `u` or was already finished. Thus reversing finish times places `u` before `v`. A back edge points to an active ancestor and forms a directed cycle, which contradicts topological ordering.

### Failure Diagnostics

- Marking BFS vertices only on dequeue can enqueue the same vertex many times.
- BFS shortest-path claims require unweighted or equal-weight edges.
- DFS recursion depth can be `Theta(V)` on a chain.
- A topological-sort routine must reject directed cycles, not return a
  misleading order.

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

This remediated chapter teaches from the DSA source spine: [cite: ods-python-pdf], [cite: open-guide-dsa-pdf], [cite: opendsa-everything-web].

Load-bearing ideas:

- BFS
- DFS
- visited set
- frontier
- components
- topological order
- O(V+E)

### Definitions And Contracts

> [!def] Graph Search Core Idea {#def:data-structures-algorithms-graph-search}
> Graph search explores vertices by maintaining a frontier and a visited set so every reachable vertex is processed at most once.

BFS uses a queue and discovers vertices by unweighted distance layers. DFS uses recursion or a stack and follows one branch before backtracking. The visited set prevents cycles from causing repeated work or nontermination.

### Pseudocode

```text
BFS(s):
    mark s visited; dist[s] = 0
    Q.enqueue(s)
    while Q not empty:
        u = Q.dequeue()
        for v in Adj[u]:
            if v not visited:
                mark v visited
                dist[v] = dist[u] + 1
                parent[v] = u
                Q.enqueue(v)
```

### Worked Trace

Edges `A-B`, `A-C`, `B-D`, `C-D`; BFS from `A` starts `[A]`, discovers `B,C`, then discovers `D` from `B`. When `C` sees `D`, it is already visited. Distances are 0,1,1,2.

### Correctness And Cost

> [!thm] Graph Search Use Test {#thm:data-structures-algorithms-graph-search-test}
> A solution is complete only when it states the contract, traces the construction, gives a correctness reason, and derives the relevant cost.
> [!proof]
> The contract fixes the required output. The invariant, recurrence, exchange step, or representation rule explains why the construction returns that output. The cost follows from the operations actually performed.

BFS correctness follows from the layer invariant: when a vertex leaves the queue, no shorter unweighted path remains undiscovered. DFS supports cycle detection and topological sorting. With adjacency lists, each vertex is marked once and each edge scanned a constant number of times, so `O(V+E)`.

### Failure Diagnostics

Marking visited only on dequeue can enqueue duplicates. A topological order is invalid if a back edge reveals a cycle. BFS shortest-path claims fail for unequal edge weights.

### Worked Examples

#### Worked Example 1: BFS queue

**Problem.** Trace BFS from 1 with edges `1-2`, `1-3`, `2-4`.

**Solution.** Queue evolves `[1]`, `[2,3]`, `[3,4]`, `[4]`, `[]`; distances are 0,1,1,2.

#### Worked Example 2: DFS finish

**Problem.** DFS finishes `D,B,C,A`; what reverse-finish candidate appears?

**Solution.** `A,C,B,D`, subject to checking all DAG edges.

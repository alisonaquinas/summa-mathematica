---
title: Shortest Paths
status: tested
sources:
  - open-guide-dsa-pdf ch.11
  - opendsa-everything-web shortest-paths
  - ods-python-pdf ch.12
kg_deps:
  def:data-structures-algorithms-shortest-paths: []
  thm:data-structures-algorithms-shortest-paths-test:
    - def:data-structures-algorithms-shortest-paths
exports:
  - def:data-structures-algorithms-shortest-paths
  - thm:data-structures-algorithms-shortest-paths-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Shortest Paths

### Teaching Target

This remediated chapter teaches from the DSA source spine: [cite: open-guide-dsa-pdf], [cite: opendsa-everything-web], [cite: ods-python-pdf].

Load-bearing ideas:

- weighted paths
- relaxation
- Dijkstra
- Bellman-Ford
- negative edges
- predecessor reconstruction

### Definitions And Contracts

> [!def] Shortest Paths Core Idea {#def:data-structures-algorithms-shortest-paths}
> A shortest-path algorithm computes minimum total edge-weight paths from a source, storing distance estimates and predecessors.

Relaxation is the core step: improve `dist[v]` if `dist[u]+w(u,v)` is smaller. BFS handles unweighted graphs. Dijkstra finalizes the smallest tentative distance and requires nonnegative edges. Bellman-Ford relaxes all edges repeatedly and handles negative edges unless a reachable negative cycle exists.

### Pseudocode

```text
relax(u, v, w):
    if dist[u] + w < dist[v]:
        dist[v] = dist[u] + w
        parent[v] = u

Dijkstra(s):
    dist[s] = 0; others = infinity
    push (0,s) into a min-priority queue
    while queue not empty:
        d,u = extract_min()
        if d is stale: continue
        for edge u->v with weight w: relax(u,v,w)
```

### Worked Trace

Edges `A->B:4`, `A->C:1`, `C->B:2`. From `A`, first set `B=4`, `C=1`. Settle `C`; relaxing `C->B` improves `B` to 3 with parent `C`. Reconstruct `A,C,B`.

### Correctness And Cost

> [!thm] Shortest Paths Use Test {#thm:data-structures-algorithms-shortest-paths-test}
> A solution is complete only when it states the contract, traces the construction, gives a correctness reason, and derives the relevant cost.
> [!proof]
> The contract fixes the required output. The invariant, recurrence, exchange step, or representation rule explains why the construction returns that output. The cost follows from the operations actually performed.

Dijkstra is correct with nonnegative weights because no later unsettled path can reduce the smallest tentative distance without adding nonnegative length. Bellman-Ford uses `V-1` passes because simple shortest paths use at most `V-1` edges. Costs: Dijkstra with heap `O((V+E) log V)`, Bellman-Ford `O(VE)`.

### Failure Diagnostics

Dijkstra can fail with negative edges. Negative cycles make finite shortest paths undefined. A predecessor table must be updated only when a distance improves.

### Worked Examples

#### Worked Example 1: Relaxation

**Problem.** Relax `S->A:6`, `S->B:2`, `B->A:1`.

**Solution.** After `S`, `A=6`, `B=2`; relaxing `B->A` improves `A` to 3.

#### Worked Example 2: Path reconstruction

**Problem.** Parents are `D<-B`, `B<-A`, `A<-S`; reconstruct path to `D`.

**Solution.** Reverse the chain: `S,A,B,D`.

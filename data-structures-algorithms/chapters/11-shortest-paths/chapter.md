---
title: Shortest Paths
status: tested
sources:
  - data-structures-algorithms-repo-derived §11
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

This chapter teaches single-source shortest paths as a choice among BFS,
Dijkstra, and Bellman-Ford. Open Guide and OpenDSA support the graph-algorithm
boundary; ODS supports the graph representation layer.

Load-bearing ideas:

- weighted path contract
- relaxation
- Dijkstra distance table
- predecessor reconstruction
- Bellman-Ford passes
- negative-edge and negative-cycle diagnostics
- algorithm-choice preconditions

### Definitions And Contracts

> [!def] Shortest Paths Core Idea {#def:data-structures-algorithms-shortest-paths}
> A single-source shortest-path algorithm computes minimum total path weights from a source and records enough predecessor information to reconstruct the paths.

Relaxation is the local correction step: if `dist[u] + w(u,v) < dist[v]`,
replace `dist[v]` and set `parent[v] = u`. BFS is the shortest-path algorithm
for unweighted graphs. Dijkstra repeatedly settles the unsettled vertex with
smallest tentative distance, so it requires nonnegative edge weights.
Bellman-Ford does not settle vertices early; it relaxes every edge for `V-1`
passes and can detect a reachable negative cycle with one extra pass.

### Pseudocode

```text
relax(u, v, w):
    if dist[u] + w < dist[v]:
        dist[v] = dist[u] + w
        parent[v] = u

dijkstra(s):
    dist[s] = 0; all other distances = infinity
    push (0,s) into a min-priority queue
    while queue not empty:
        d,u = extract_min()
        if d is stale: continue
        for edge u->v with weight w: relax(u,v,w)

bellman_ford(s):
    dist[s] = 0; all other distances = infinity
    repeat V-1 times:
        for each edge u->v with weight w: relax(u,v,w)
    if any edge can still relax: report reachable negative cycle
```

### Worked Trace

Dijkstra on edges `A->B:4`, `A->C:1`, `C->B:2`, `B->D:1`, `C->D:7`:

| settled | chosen | dist(A) | dist(B) | dist(C) | dist(D) | parent changes |
| --- | --- | --- | --- | --- | --- | --- |
| `{}` | A | 0 | 4 | 1 | inf | `B<-A`, `C<-A` |
| `{A}` | C | 0 | 3 | 1 | 8 | `B<-C`, `D<-C` |
| `{A,C}` | B | 0 | 3 | 1 | 4 | `D<-B` |
| `{A,C,B}` | D | 0 | 3 | 1 | 4 | done |

The path to `D` is reconstructed by reversing `D <- B <- C <- A`, giving
`A,C,B,D`.

### Bellman-Ford Pass Table

For `S->A:6`, `S->B:2`, `B->A:1`, pass 1 sets `B=2` and improves `A` from 6 to
3. A second pass makes no changes, so the distances are final. If an extra pass
still improves a distance, some reachable cycle has negative total weight and
there is no finite shortest path for affected vertices.

### Correctness And Cost

> [!thm] Shortest Paths Use Test {#thm:data-structures-algorithms-shortest-paths-test}
> A shortest-path solution is complete only when it states the graph model, checks edge-weight assumptions, traces relaxations, and justifies both correctness and cost.
> [!proof]
> Dijkstra is correct with nonnegative weights because the smallest tentative unsettled vertex cannot later be improved by a path that first goes through another unsettled vertex. Bellman-Ford is correct because every simple shortest path has at most `V-1` edges, so each full pass can extend the best known path by one edge.

Dijkstra with a binary heap costs `O((V+E) log V)`. Bellman-Ford costs `O(VE)`.
BFS costs `O(V+E)` when every edge has unit weight. Predecessor reconstruction
costs the number of edges in the returned path.

### Failure Diagnostics

Dijkstra can fail with a negative edge because an already settled vertex may
need to be reopened. Bellman-Ford handles negative edges, but not reachable
negative cycles. A predecessor table must change only when the distance
improves; otherwise path reconstruction can point away from the claimed cost.

### Worked Examples

#### Worked Example 1: Relaxation and stale heap entries

**Problem.** Dijkstra has heap entries `(4,B)` and `(3,B)` after `C->B`
improves `B`. What happens?

**Solution.** Extract `(3,B)` first and settle `B`. Later `(4,B)` is stale
because it exceeds the current `dist[B]=3`, so it is ignored.

#### Worked Example 2: Negative-edge choice

**Problem.** A delivery graph has edges with discount credits, so some weights
are negative. Which algorithm should be chosen first?

**Solution.** Use Bellman-Ford or a valid reweighting method. Plain Dijkstra's
nonnegative-weight precondition is not satisfied.

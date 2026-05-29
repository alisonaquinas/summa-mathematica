---
title: Intractability
status: tested
sources:
  - data-structures-algorithms-repo-derived §17
  - open-guide-dsa-pdf ch.12
  - opendsa-everything-web limits-of-computing
kg_deps:
  def:data-structures-algorithms-intractability: []
  thm:data-structures-algorithms-intractability-test:
    - def:data-structures-algorithms-intractability
exports:
  - def:data-structures-algorithms-intractability
  - thm:data-structures-algorithms-intractability-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Intractability

### Teaching Target

Question: when should failure to find a fast exact algorithm change the problem
form, proof obligation, or engineering strategy?

Intractability language is about problems and reductions, not about one slow
implementation. The decision version must be named before NP-completeness is
claimed.

### Definitions And Contracts

> [!def] Intractability Core Idea {#def:data-structures-algorithms-intractability}
> A decision problem is in NP if every yes instance has a polynomial-size certificate verifiable in polynomial time; it is NP-complete if it is in NP and every NP problem reduces to it.

> [!def] Polynomial Reduction {#def:17-polynomial-reduction}
> A polynomial reduction transforms instances of problem `A` to instances of problem `B` in polynomial time while preserving yes/no answers.

> [!def] Coping Strategy {#def:17-coping-strategy}
> A coping strategy changes the goal or assumptions: exact exponential search, approximation, heuristics, parameterized algorithms, randomization, or restricted input families.

### Vocabulary Table

| phrase | means | common error |
|---|---|---|
| in P | yes/no problem solvable in polynomial time | using it for optimization output without decision form |
| in NP | yes certificates verifiable in polynomial time | confusing verification with finding |
| NP-hard | every NP problem reduces to it | assuming it belongs to NP |
| NP-complete | NP-hard and in NP | proving only that one algorithm is slow |

### Verifier Walkthrough

```text
verify_vertex_cover(G, C, K):
    if len(C) > K: return false
    for each edge (u,v) in G:
        if u not in C and v not in C:
            return false
    return true
```

The certificate is the proposed set `C`. Verification scans the edges and checks
coverage, so it is polynomial in graph size. This proves the decision problem
"is there a vertex cover of size at most `K`?" is in NP; it does not prove
NP-hardness.

### Reduction Walkthrough

To show `B` is at least as hard as known hard problem `A`, build a polynomial
map `f` from instances of `A` to instances of `B` and prove:

```text
x is a yes-instance of A  iff  f(x) is a yes-instance of B
```

Example route, at a teaching level: from Independent Set to Vertex Cover on
the same graph. A set `S` is independent exactly when its complement `V-S`
covers every edge. Thus asking for an independent set of size at least `k`
matches asking for a vertex cover of size at most `|V|-k`. The transformation
keeps the graph and changes the number. It is polynomial.

### Correctness And Cost

> [!thm] Intractability Use Test {#thm:data-structures-algorithms-intractability-test}
> An intractability answer is complete only when it states the decision problem, certificate/verifier if claiming membership in NP, reduction direction if claiming hardness, and practical boundary if proposing an algorithm.
> [!proof]
> Decision wording gives a yes/no language. The certificate and verifier establish NP membership. Reduction direction establishes which problem transfers hardness to which. Practical boundaries prevent a theoretical hardness label from being misused as a claim that all instances are impossible.

> [!thm] Independent-Set Vertex-Cover Complement {#thm:17-independent-set-vertex-cover-complement}
> In a graph `G=(V,E)`, `S` is independent iff `V-S` is a vertex cover.
> [!proof]
> If `S` is independent, no edge has both endpoints in `S`, so every edge has at least one endpoint in `V-S`. Conversely, if `V-S` covers every edge, no edge can have both endpoints outside `V-S`, so no edge has both endpoints in `S`.

### Approximation And Heuristic Boundary

Approximation algorithms promise a quantified distance from optimum. Heuristics
try to work well without such a guarantee. Branch-and-bound is exact but may be
exponential. Parameterized methods can be practical when a parameter, such as
solution size or treewidth, is small.

### Failure Diagnostics

- "TSP is NP-complete" is imprecise; the usual decision version is NP-complete,
  while optimization TSP is NP-hard.
- A fast verifier does not give a fast finder.
- A failed greedy attempt is not an NP-hardness proof.
- Approximation claims need a ratio and problem assumptions.

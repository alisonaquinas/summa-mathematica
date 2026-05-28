---
title: Extremal Graphs
status: tested
sources:
  - graph-theory-combinatorics-repo-derived §10
kg_deps:
  def:graph-theory-combinatorics-extremal-graphs: []
  thm:graph-theory-combinatorics-extremal-graphs-test:
    - def:graph-theory-combinatorics-extremal-graphs
  thm:graph-theory-combinatorics-extremal-graphs-method:
    - def:graph-theory-combinatorics-extremal-graphs
exports:
  - def:graph-theory-combinatorics-extremal-graphs
  - thm:graph-theory-combinatorics-extremal-graphs-test
  - thm:graph-theory-combinatorics-extremal-graphs-method
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How dense can a graph be while forbidding a fixed subgraph?

## Objections

1. A construction can be mistaken for an upper bound.
2. A plausible Mantel proof can hide an unjustified global edge count.
3. Exact and asymptotic extremal problems can be treated as the same claim.

## On The Contrary

A reliable solution begins by naming the object, the hypotheses, and the certificate the final line must provide.

## Main Answer

> [!def] Extremal Graphs Core Definition {#def:graph-theory-combinatorics-extremal-graphs}
> The extremal number `ex(n,F)` is the largest number of edges in an n-vertex graph containing no copy of F; the Turan graph `T(n,r)` is the balanced complete r-partite graph.

> [!thm] Extremal Graphs Main Theorem {#thm:graph-theory-combinatorics-extremal-graphs-test}
> Mantel's theorem: every triangle-free n-vertex graph has at most `floor(n^2/4)` edges, and the balanced complete bipartite graph attains this bound.
> [!proof]
> Let the vertex degrees be `d_1,...,d_n` and let m be the number of edges. For every edge `ij`, triangle-freeness implies `N(i)` and `N(j)` share no vertex other than the endpoints in the opposite roles, so `d_i+d_j<=n`. Summing this inequality over all edges gives `sum_i d_i^2 <= mn`, because each degree `d_i` is counted once for every incident edge. Cauchy's inequality gives `sum_i d_i^2 >= (sum_i d_i)^2/n=(2m)^2/n`. Hence `4m^2/n <= mn`, so `m<=n^2/4`. The complete bipartite graph with parts as equal as possible has `floor(n^2/4)` edges and no triangle.

> [!thm] Extremal Graphs Method Check {#thm:graph-theory-combinatorics-extremal-graphs-method}
> A method is valid only when its output certificate proves the requested direction.
> [!proof]
> The final certificate must imply the claim. A construction, obstruction, equality, upper bound, lower bound, or existence proof has a specific logical direction; using the wrong type leaves a gap.

Load-bearing ideas:

- A lower bound is a forbidden-subgraph-free construction.
- An upper bound proves every denser graph contains the forbidden graph.
- Mantel is the `K_3` case of Turan theory.
- Turan's theorem gives `ex(n,K_{r+1})=e(T(n,r))`.
- KST, Ramsey, and Erdos-Stone style results mark deeper boundary lanes.

Teaching development:

The corrected Mantel proof does not count all edges across an arbitrary maximum-degree split. It counts degree sums over edges, then uses Cauchy's inequality to force the global bound.

Turan's theorem extends Mantel: among `K_{r+1}`-free n-vertex graphs, the balanced complete r-partite graph is extremal. A proof can be built by symmetrization: replace lower-degree nonadjacent vertices by twins of higher-degree ones until a complete multipartite extremal graph remains, then balance parts.

Exact extremal answers are rare compared with asymptotic ones. State whether the target is an exact equality, an order of growth, or a density threshold.

A structural picture for the workflow:

```mermaid
graph LR
  a1((A1)) --- b1((B1))
  a1 --- b2((B2))
  a2((A2)) --- b1
  a2 --- b2
  a3((A3)) --- b1
  a3 --- b2
```

Worked examples:

> [!example] Find `ex(9,K_3)`. {#ex:10-extremal-graphs-extremal-mantel}
> **Problem.** Find `ex(9,K_3)`.
>
> **Setup.** Mantel gives `floor(81/4)`.
>
> **Answer.** `ex(9,K_3)=20`, achieved by `K_{4,5}`.
>
> **Check.** Construction and upper bound match.

> [!example] What graph gives the Turan lower bound for forbidding `K_4` on 8 vertices? {#ex:10-extremal-graphs-extremal-turan-k4}
> **Problem.** What graph gives the Turan lower bound for forbidding `K_4` on 8 vertices?
>
> **Setup.** Use balanced complete 3-partite graph with parts `3,3,2`.
>
> **Answer.** It has `3*3+3*2+3*2=21` edges.
>
> **Check.** It is `K_4`-free because a clique uses at most one vertex per part.

> [!example] Why is 'neighbors of v are independent' not enough to bound all edges by `d(n-d)`? {#ex:10-extremal-graphs-extremal-proof-step}
> **Problem.** Why is 'neighbors of v are independent' not enough to bound all edges by `d(n-d)`?
>
> **Setup.** Edges may still occur inside the complement of `{v} union N(v)`.
>
> **Answer.** The proof needs another argument, such as the degree-sum proof.
>
> **Check.** This directly repairs the audited failure.

> [!example] What does an asymptotic bound say that exact `ex(n,F)` does not? {#ex:10-extremal-graphs-extremal-asymptotic}
> **Problem.** What does an asymptotic bound say that exact `ex(n,F)` does not?
>
> **Setup.** It controls growth as n becomes large, often up to constants or lower-order terms.
>
> **Answer.** It may not determine exact values for fixed n.
>
> **Check.** Do not label it exact without proof.

## Teaching Audit Deepening

The 2026-05-28 teaching audit asked this chapter to move beyond primer coverage. The examples below add one proof certificate and one procedural workflow with the checks a student must learn to perform.

> [!example] Mantel checkpoint {#ex:10-extremal-graphs-audit-proof}
> **Problem.** Prove the triangle-free upper bound e<=n^2/4.
>
> **Setup.** For every edge uv in a triangle-free graph, deg(u)+deg(v)<=n.
>
> **Steps.**
> 1. Sum this inequality over edges.
> 2. The left side becomes sum deg(v)^2.
> 3. Use Cauchy with sum deg(v)=2e.
>
> **Answer.** e<=n^2/4, hence e<=floor(n^2/4).
> **Check.** Balanced complete bipartite graphs attain the bound.

> [!example] Extremal proof anatomy {#ex:10-extremal-graphs-audit-procedure}
> **Problem.** Certify a claimed value of ex(n,H).
>
> **Setup.** An extremal answer needs both lower and upper certificates.
>
> **Steps.**
> 1. Build an H-free graph with the proposed edge count.
> 2. Prove any denser graph contains H.
> 3. State whether the claim is exact or asymptotic.
>
> **Answer.** Mantel plus the balanced bipartite construction certifies ex(n,K_3).
> **Check.** A dense example alone is not optimality.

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

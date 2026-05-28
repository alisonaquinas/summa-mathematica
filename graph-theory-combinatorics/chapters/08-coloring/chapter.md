---
title: Coloring
status: tested
sources:
  - graph-theory-combinatorics-repo-derived §8
kg_deps:
  def:graph-theory-combinatorics-coloring: []
  thm:graph-theory-combinatorics-coloring-test:
    - def:graph-theory-combinatorics-coloring
  thm:graph-theory-combinatorics-coloring-method:
    - def:graph-theory-combinatorics-coloring
exports:
  - def:graph-theory-combinatorics-coloring
  - thm:graph-theory-combinatorics-coloring-test
  - thm:graph-theory-combinatorics-coloring-method
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do color assignments give upper bounds, and how do obstructions give lower bounds?

## Objections

1. A greedy coloring can be mistaken for the chromatic number.
2. A bad coloring can be mistaken for a proof that few colors are impossible.
3. Vertex coloring, edge coloring, and fractional coloring can be conflated.

## On The Contrary

A reliable solution begins by naming the object, the hypotheses, and the certificate the final line must provide.

## Main Answer

> [!def] Coloring Core Definition {#def:graph-theory-combinatorics-coloring}
> A proper vertex coloring assigns colors to vertices so adjacent vertices receive different colors; the chromatic number `chi(G)` is the least number of colors in such a coloring.

> [!thm] Coloring Main Theorem {#thm:graph-theory-combinatorics-coloring-test}
> A graph is bipartite if and only if it has no odd cycle.
> [!proof]
> A bipartite graph alternates sides along any cycle, so every cycle has even length. Conversely, in a connected graph with no odd cycle, fix a root and color vertices by parity of shortest-path distance from the root. An edge joining same-parity vertices would create an odd cycle with the two root paths, so the parity coloring is proper.

> [!thm] Coloring Method Check {#thm:graph-theory-combinatorics-coloring-method}
> A method is valid only when its output certificate proves the requested direction.
> [!proof]
> The final certificate must imply the claim. A construction, obstruction, equality, upper bound, lower bound, or existence proof has a specific logical direction; using the wrong type leaves a gap.

Load-bearing ideas:

- A k-coloring proves `chi(G)<=k`.
- A clique of size k proves `chi(G)>=k`.
- Odd cycles prove non-bipartiteness.
- The chromatic polynomial counts proper k-colorings as a function of k.
- Edge coloring and fractional coloring are related but distinct problems.

Teaching development:

Greedy coloring depends on vertex order. It always gives an upper bound, but not necessarily the best one. Reordering vertices can change the number of colors used.

Lower bounds require obstructions. Cliques, odd cycles, and degree/parity arguments are common in early coloring. A failed attempted coloring proves only that the attempt failed.

For a tree on n vertices, the chromatic polynomial is `k(k-1)^{n-1}`: choose the root color, then each new leaf has any color except its parent color.

A structural picture for the workflow:

```mermaid
graph LR
  v1((1)) --- v2((2)) --- v3((3)) --- v4((4)) --- v5((5)) --- v1
```

Worked examples:

> [!example] Find `chi(C_5)`. {#ex:08-coloring-coloring-c5}
> **Problem.** Find `chi(C_5)`.
>
> **Setup.** An odd cycle is not bipartite, so at least 3 colors; a direct 3-coloring exists.
>
> **Answer.** `chi(C_5)=3`.
>
> **Check.** Upper and lower certificates match.

> [!example] A greedy order uses 4 colors. What is proved? {#ex:08-coloring-coloring-greedy}
> **Problem.** A greedy order uses 4 colors. What is proved?
>
> **Setup.** It displays a 4-coloring.
>
> **Answer.** `chi(G)<=4` only.
>
> **Check.** No lower bound follows from greedy failure.

> [!example] Count proper k-colorings of a path on 4 vertices. {#ex:08-coloring-coloring-polynomial-tree}
> **Problem.** Count proper k-colorings of a path on 4 vertices.
>
> **Setup.** Choose first color k ways; each next vertex has `k-1` choices.
>
> **Answer.** `k(k-1)^3`.
>
> **Check.** This is the tree formula.

> [!example] Is edge coloring the same as vertex coloring of the same graph? {#ex:08-coloring-coloring-edge-boundary}
> **Problem.** Is edge coloring the same as vertex coloring of the same graph?
>
> **Setup.** No. Edge coloring assigns colors to edges sharing endpoints; it is vertex coloring of the line graph.
>
> **Answer.** Use the correct model.
>
> **Check.** Vizing-type bounds belong to edge coloring.

## Teaching Audit Deepening

The 2026-05-28 teaching audit asked this chapter to move beyond primer coverage. The examples below add one proof certificate and one procedural workflow with the checks a student must learn to perform.

> [!example] Clique lower bound {#ex:08-coloring-audit-proof}
> **Problem.** Prove that a graph containing an r-clique needs at least r colors.
>
> **Setup.** All vertices in a clique are pairwise adjacent.
>
> **Steps.**
> 1. Take the r clique vertices.
> 2. A proper coloring cannot reuse a color on adjacent vertices.
> 3. Therefore all r vertices need distinct colors.
>
> **Answer.** chi(G) >= omega(G).
> **Check.** This lower bound can be strict.

> [!example] Path chromatic polynomial {#ex:08-coloring-audit-procedure}
> **Problem.** Find the chromatic polynomial of P_4.
>
> **Setup.** Color the first vertex freely and each next vertex unlike its predecessor.
>
> **Steps.**
> 1. Choose the first color in k ways.
> 2. Choose each of the next three in k-1 ways.
> 3. Multiply the independent sequential choices.
>
> **Answer.** P_{P_4}(k)=k(k-1)^3.
> **Check.** At k=1 the polynomial vanishes.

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

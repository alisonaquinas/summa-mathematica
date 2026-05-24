---
title: Coloring
status: tested
sources:
  - graph-theory-combinatorics-repo-derived §1
kg_deps:
  def:graph-theory-combinatorics-coloring: []
  thm:graph-theory-combinatorics-coloring-test:
    - def:graph-theory-combinatorics-coloring
exports:
  - def:graph-theory-combinatorics-coloring
  - thm:graph-theory-combinatorics-coloring-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How can colorability be proved instead of guessed?

## Objections

One objection treats this as a pattern-matching topic. Another treats the theorem name as a substitute for hypotheses. A third postpones edge cases until after the answer.

## On The Contrary

A teachable solution states the object, the hypotheses, the construction, and the certificate that proves the required conclusion.

## Main Answer

> [!def] Coloring Core Definition {#def:graph-theory-combinatorics-coloring}
> A proper vertex coloring assigns colors so adjacent vertices receive different colors. The chromatic number chi(G) is the minimum number of colors in a proper coloring.

> [!thm] Coloring Main Theorem {#thm:graph-theory-combinatorics-coloring-test}
> A graph is bipartite if and only if it has no odd cycle.
> [!proof]
> In a bipartite graph every cycle alternates between parts, so cycles are even.
> Conversely, if no odd cycle exists, color each component by parity of distance from a
> root. An edge within one parity class would form an odd cycle, so the coloring is
> bipartite.

The load-bearing ideas are:

- A k-coloring proves chi(G)<=k.
- A k-clique proves chi(G)>=k.
- Greedy coloring gives at most Delta+1 colors.
- Odd cycles are exactly the obstruction to bipartiteness.
- For a tree on n vertices, P_T(k)=k(k-1)^(n-1).

Working sequence:

1. proper vertex coloring.
1. chromatic number.
1. greedy coloring.
1. bipartite coloring.
1. odd cycles.
1. chromatic polynomial examples.

> [!example] Odd cycle color count {#ex:08-coloring-routine}
> **Problem.** Compute chi(C5).
>
> **Setup.** C5 is odd, so it is not bipartite and needs at least 3 colors. A coloring 1,2,1,2,3 works.
>
> **Answer.** chi(C5)=3.
>
> **Check.** Upper and lower certificates match.

> [!example] Greedy direction {#ex:08-coloring-diagnostic}
> **Problem.** A greedy order uses 4 colors on a graph with maximum degree 3. Does that prove chi=4?
>
> **Setup.** No. It proves only that this greedy run used 4 colors.
>
> **Answer.** A lower-bound certificate is still needed.
>
> **Check.** Algorithm output has a logical direction.

## Working Method

1. Name the exact object and target.
2. Check the theorem or algorithm hypotheses.
3. Carry out the count, construction, proof, or obstruction.
4. Verify that the final certificate proves the requested direction.
5. Test a small boundary case.

## Common Failure Mode

The common failure is using a topic label where a certificate is needed. The repair is to state whether the last line proves an equality, construction, upper bound, lower bound, existence statement, or impossibility statement.

## Replies

Procedures are useful only after definitions fix the object. Theorem names matter only with their hypotheses. Edge cases are not cosmetic; they often reveal the wrong model.

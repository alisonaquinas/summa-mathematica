---
title: Probabilistic Method
status: tested
sources:
  - graph-theory-combinatorics-repo-derived §11
kg_deps:
  def:graph-theory-combinatorics-probabilistic-method: []
  thm:graph-theory-combinatorics-probabilistic-method-test:
    - def:graph-theory-combinatorics-probabilistic-method
  thm:graph-theory-combinatorics-probabilistic-method-method:
    - def:graph-theory-combinatorics-probabilistic-method
exports:
  - def:graph-theory-combinatorics-probabilistic-method
  - thm:graph-theory-combinatorics-probabilistic-method-test
  - thm:graph-theory-combinatorics-probabilistic-method-method
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How can random choice prove that at least one deterministic object exists?

## Objections

1. Positive probability can be mistaken for a randomized algorithm output.
2. Linearity of expectation can be confused with independence.
3. The local lemma can be cited without checking dependence and probability bounds.

## On The Contrary

A reliable solution begins by naming the object, the hypotheses, and the certificate the final line must provide.

## Main Answer

> [!def] Probabilistic Method Core Definition {#def:graph-theory-combinatorics-probabilistic-method}
> The probabilistic method proves existence by defining a probability space and showing that the desired event has positive probability, or that the expected number of defects is less than a removable threshold.

> [!thm] Probabilistic Method Main Theorem {#thm:graph-theory-combinatorics-probabilistic-method-test}
> First-moment zero criterion: if X is a nonnegative integer-valued random variable and `E[X]<1`, then there exists an outcome with `X=0`.
> [!proof]
> If every outcome had `X>=1`, then the average value of X would be at least 1. Since `E[X]<1`, at least one outcome has `X<1`; integer nonnegativity forces `X=0`.

> [!thm] Probabilistic Method Method Check {#thm:graph-theory-combinatorics-probabilistic-method-method}
> A method is valid only when its output certificate proves the requested direction.
> [!proof]
> The final certificate must imply the claim. A construction, obstruction, equality, upper bound, lower bound, or existence proof has a specific logical direction; using the wrong type leaves a gap.

Load-bearing ideas:

- Indicator variables convert counts of bad events into expectations.
- Linearity of expectation does not require independence.
- Alteration deletes or repairs defects after a random construction.
- Second moment controls concentration, not just average defect count.
- Lovasz local lemma handles many rare, weakly dependent bad events.

Teaching development:

A complete first-moment proof names the random experiment, defines bad-event indicators, computes or bounds their expectations, and concludes that some outcome has fewer bad events than the average.

Alteration is useful when zero defects are too much to expect directly. Build a random object, estimate bad structures, then delete or modify a small number of vertices, edges, or choices.

The symmetric local lemma, at statement level, says that if each bad event has probability at most p and depends on at most d others, then `ep(d+1)<=1` guarantees positive probability that no bad event occurs.

A structural picture for the workflow:

```mermaid
flowchart LR
  A[Random experiment] --> B[Bad-event indicators]
  B --> C[Expectation bound]
  C --> D{Zero or alteration?}
  D --> E[Existence certificate]
  D --> F[Repair then certify]
```

Worked examples:

> [!example] Expected fixed points of a random permutation of n elements? {#ex:11-probabilistic-method-probabilistic-fixed-points}
> **Problem.** Expected fixed points of a random permutation of n elements?
>
> **Setup.** Let `I_i=1` if i is fixed. Each has probability `1/n`.
>
> **Answer.** `E[sum I_i]=1`.
>
> **Check.** No independence is needed.

> [!example] Show a graph with average degree d has an independent set of size at least `n/(2d)` for d>=1 by alteration sketch. {#ex:11-probabilistic-method-probabilistic-independent-set}
> **Problem.** Show a graph with average degree d has an independent set of size at least `n/(2d)` for d>=1 by alteration sketch.
>
> **Setup.** Choose each vertex with probability `1/d`; expected chosen vertices is `n/d`; expected chosen edges is at most `n/d` up to constants.
>
> **Answer.** Delete one endpoint from each chosen edge to leave a large independent set after optimizing constants.
>
> **Check.** This illustrates alteration; sharper constants need a refined choice.

> [!example] If expected number of monochromatic edges in a random 2-coloring is 0.7, what follows? {#ex:11-probabilistic-method-probabilistic-first-moment}
> **Problem.** If expected number of monochromatic edges in a random 2-coloring is 0.7, what follows?
>
> **Setup.** The count is nonnegative integer-valued.
>
> **Answer.** Some coloring has zero monochromatic edges.
>
> **Check.** This is the first-moment zero criterion.

> [!example] What must be checked before using the local lemma? {#ex:11-probabilistic-method-probabilistic-lll}
> **Problem.** What must be checked before using the local lemma?
>
> **Setup.** Bound each bad-event probability and the number of dependent bad events.
>
> **Answer.** Then verify an inequality such as `ep(d+1)<=1`.
>
> **Check.** Rarity alone is insufficient.

## Teaching Audit Deepening

The 2026-05-28 teaching audit asked this chapter to move beyond primer coverage. The examples below add one proof certificate and one procedural workflow with the checks a student must learn to perform.

> [!example] First-moment existence {#ex:11-probabilistic-method-audit-proof}
> **Problem.** Prove that if nonnegative integer X has E[X]<1, then some outcome has X=0.
>
> **Setup.** Argue by contradiction.
>
> **Steps.**
> 1. If every outcome had X>=1, the average would be at least 1.
> 2. This contradicts E[X]<1.
> 3. Therefore at least one outcome has no bad objects.
>
> **Answer.** Some outcome has X=0.
> **Check.** The proof is existential, not algorithmic.

> [!example] Alteration accounting {#ex:11-probabilistic-method-audit-procedure}
> **Problem.** If E[selected vertices]=40 and E[bad selected edges]<=9, certify an independent set size.
>
> **Setup.** Use selected minus bad edges.
>
> **Steps.**
> 1. Let Y be selected vertices and Z bad selected edges.
> 2. Some outcome has Y-Z>=31.
> 3. Delete one endpoint from each bad edge.
>
> **Answer.** The remaining independent set has at least 31 vertices.
> **Check.** Overlapping deletions only improve the bound.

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

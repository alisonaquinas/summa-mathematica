---
title: Topology Synthesis
status: tested
sources:
  - topology-repo-derived §12
kg_deps:
  def:topology-topology-synthesis: []
  def:topology-topology-synthesis:
    - def:topology-topology-synthesis
  def:topology-construction-check:
    - def:topology-topology-synthesis
  def:topology-invariant-check:
    - def:topology-topology-synthesis
  thm:topology-topology-synthesis-test:
    - def:topology-topology-synthesis
    - def:topology-topology-synthesis
    - def:topology-construction-check
    - def:topology-invariant-check
exports:
  - def:topology-topology-synthesis
  - def:topology-topology-synthesis
  - def:topology-construction-check
  - def:topology-invariant-check
  - thm:topology-topology-synthesis-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do point-set constructions and algebraic invariants work together in a topology problem?

## Objections

One objection says point-set topology and algebraic topology are separate subjects.

Another objection says the correct invariant can be guessed from the picture.

## On The Contrary

Topology problems often have two layers: construct the space correctly, then choose an invariant or theorem that respects that construction.

## Main Answer

> [!def] Topology Synthesis {#def:topology-topology-synthesis}
> Topology synthesis are treated here through explicit data, allowed tests, and verification obligations.

> [!def] Topology Synthesis {#def:topology-topology-synthesis}
> Topology synthesis combines open-set constructions, separation or compactness hypotheses, and homotopy invariants without changing the space under study.

> [!def] Construction Check {#def:topology-construction-check}
> A construction check identifies whether the space uses subspace, product, quotient, metric, or another topology.

> [!def] Invariant Check {#def:topology-invariant-check}
> An invariant check uses a property preserved by homeomorphism or homotopy equivalence.

The working discipline in this chapter is to state the topology before applying a theorem.

A reliable solution first asks how the space was made.

After the construction is stable, choose the property or invariant.

A synthesis proof records construction, property, theorem, hypotheses, conclusion, and a countercheck against illegal shortcuts.

### Working Method

1. Identify how the space is built.
2. List the open-set test attached to that construction.
3. Choose the invariant or theorem.
4. Verify hypotheses such as Hausdorff, compact, path-connected, or basepoint conditions.
5. Conclude in the language of the original problem.

> [!thm] Topology Synthesis Test {#thm:topology-topology-synthesis-test}
> A solution about topology synthesis is complete when it identifies the space and topology, states the relevant definition or construction, checks all hypotheses, performs the required open-set, cover, path, or invariant test, and explains why the conclusion is preserved.
> [!proof]
> The space and topology fix the object. The definition or construction supplies the legal test. Hypothesis checks prevent importing stronger metric, Hausdorff, compactness, or path assumptions. The final verification shows that the conclusion follows from the topology actually present.

> [!example] Quotient Circle Synthesis {#ex:quotient-circle-synthesis}
> **Problem.** Show how to analyze `[0,1]/{0~1}` as a circle-like space.
> **Setup.** Combine quotient construction with an invariant plan.
> **Steps.**
> 1. The topology is quotient.
> 2. The quotient compares to `S^1` by `t |-> (cos 2*pi*t, sin 2*pi*t)`.
> 3. Then connectedness, compactness, and `pi_1=Z` become available.
> **Answer.** Construction check comes before invariant claims.
> **Check.** Endpoint identification cannot be replaced by arbitrary representatives.

> [!example] Compact Hausdorff Synthesis {#ex:compact-hausdorff-synthesis}
> **Problem.** Use compactness and Hausdorff hypotheses to prove a compact subset is closed.
> **Setup.** This is theorem-selection synthesis.
> **Steps.**
> 1. Take `x` outside compact `K`.
> 2. Separate `x` from each `k in K` by Hausdorff neighborhoods.
> 3. Compactness extracts finitely many neighborhoods covering `K`; intersect the corresponding neighborhoods of `x`.
> **Answer.** The complement of `K` is open, so `K` is closed.
> **Check.** Both compactness and Hausdorff separation are used.

## Common Failure Mode

The common failure is applying an invariant before the space construction is verified. Repair it by returning to the exact definition.

## Practice Directions

- Verify a routine example directly from the definition.
- Diagnose a near-miss where one hypothesis fails.
- Build an example in a finite space or a familiar metric space.
- Explain which theorem is legal and which stronger theorem would need more hypotheses.

## Replies

To the first objection: The two parts interact: point-set hypotheses control whether algebraic and compactness arguments are legal.

To the second objection: Pictures help choose an invariant, but topology determines whether it applies.

---
title: Flows
status: tested
sources:
  - graph-theory-combinatorics-repo-derived §7
kg_deps:
  def:graph-theory-combinatorics-flows: []
  thm:graph-theory-combinatorics-flows-test:
    - def:graph-theory-combinatorics-flows
  thm:graph-theory-combinatorics-flows-method:
    - def:graph-theory-combinatorics-flows
exports:
  - def:graph-theory-combinatorics-flows
  - thm:graph-theory-combinatorics-flows-test
  - thm:graph-theory-combinatorics-flows-method
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does conservation plus capacity turn routing into a theorem with a cut certificate?

## Objections

1. A high-capacity path can be mistaken for a maximum flow.
2. Residual backward edges can look artificial.
3. A cut bound can be cited without proving the flow reaches it.

## On The Contrary

A reliable solution begins by naming the object, the hypotheses, and the certificate the final line must provide.

## Main Answer

> [!def] Flows Core Definition {#def:graph-theory-combinatorics-flows}
> An s-t flow assigns values to directed edges, respects capacity bounds, and conserves flow at every vertex except source s and sink t.

> [!thm] Flows Main Theorem {#thm:graph-theory-combinatorics-flows-test}
> Max-flow min-cut theorem: the maximum value of an s-t flow equals the minimum capacity of an s-t cut.
> [!proof]
> Every flow value is at most every cut capacity, because net flow leaving the source side must cross the cut and each crossing edge is capacity-bounded. If no augmenting path remains in the residual network, let S be vertices reachable from s residually. Edges from S to its complement are saturated and reverse crossing edges carry zero flow, so the current flow value equals the cut capacity.

> [!thm] Flows Method Check {#thm:graph-theory-combinatorics-flows-method}
> A method is valid only when its output certificate proves the requested direction.
> [!proof]
> The final certificate must imply the claim. A construction, obstruction, equality, upper bound, lower bound, or existence proof has a specific logical direction; using the wrong type leaves a gap.

Load-bearing ideas:

- Capacity is a local upper bound; conservation is a vertex equation.
- Residual capacity records how much a flow can be increased or undone.
- Backward residual edges allow earlier routing choices to be revised.
- A cut gives an upper bound; a flow meeting it proves optimality.
- Integral capacities yield integral maximum flows.

Teaching development:

Augmenting path computation is mechanical: list residual capacities along an s-t path, take the minimum bottleneck, add that amount on forward edges, and subtract it on backward edges.

A cut certificate should name its source side S and compute only capacities of edges directed from S to outside S. Edges entering S do not add to the cut capacity.

The bipartite matching reduction works because capacity 1 and integrality force each selected left-right edge to represent one matched pair.

A structural picture for the workflow:

```mermaid
flowchart LR
  s((s)) -- 3 --> a((a))
  s -- 2 --> b((b))
  a -- 2 --> b
  a -- 2 --> t((t))
  b -- 3 --> t
```

Worked examples:

> [!example] Run two augmentations on paths `s-a-t` capacity 2 and `s-b-t` capacity 2. {#ex:07-flows-flows-augmenting-table}
> **Problem.** Run two augmentations on paths `s-a-t` capacity 2 and `s-b-t` capacity 2.
>
> **Setup.** First send 2 on `s-a-t`; then send 2 on `s-b-t`.
>
> **Answer.** Flow value is 4.
>
> **Check.** Cut `{s}` has capacity 4, so the flow is maximum.

> [!example] Why can a residual graph contain edge `v->u` when original edge is `u->v`? {#ex:07-flows-flows-backward-edge}
> **Problem.** Why can a residual graph contain edge `v->u` when original edge is `u->v`?
>
> **Setup.** If some flow uses `u->v`, reducing it frees capacity for a different route.
>
> **Answer.** The backward edge records cancelable flow.
>
> **Check.** It is not a new original capacity.

> [!example] A cut S has outgoing capacities 3, 5, and 1. What does it prove? {#ex:07-flows-flows-cut-bound}
> **Problem.** A cut S has outgoing capacities 3, 5, and 1. What does it prove?
>
> **Setup.** Every flow is at most the cut capacity.
>
> **Answer.** Flow value is at most 9.
>
> **Check.** It proves optimality only if a flow of value 9 is displayed.

> [!example] How does a size k bipartite matching appear in the flow network? {#ex:07-flows-flows-matching}
> **Problem.** How does a size k bipartite matching appear in the flow network?
>
> **Setup.** Each matched edge carries one unit from source through a left vertex to a right vertex and sink.
>
> **Answer.** The flow value is k.
>
> **Check.** Capacity 1 enforces vertex-disjoint matching edges.

## Teaching Audit Deepening

The 2026-05-28 teaching audit asked this chapter to move beyond primer coverage. The examples below add one proof certificate and one procedural workflow with the checks a student must learn to perform.

> [!example] Cut upper bound {#ex:07-flows-audit-proof}
> **Problem.** Prove every s-t flow has value at most every s-t cut capacity.
>
> **Setup.** Sum conservation over the source side.
>
> **Steps.**
> 1. Internal edges cancel.
> 2. Only net flow crossing the cut remains.
> 3. Each crossing edge is bounded by capacity.
>
> **Answer.** value(f) <= c(S,T).
> **Check.** A cut equaling a flow value proves optimality.

> [!example] Residual augmentation table {#ex:07-flows-audit-procedure}
> **Problem.** For edges s-a:3, s-b:2, a-b:1, a-t:2, b-t:3, send max flow.
>
> **Setup.** Track bottlenecks and residual edges.
>
> **Steps.**
> 1. Augment s-a-t by 2.
> 2. Augment s-b-t by 2.
> 3. Augment s-a-b-t by 1.
>
> **Answer.** The flow value is 5, matching the capacity out of s.
> **Check.** No residual s-t path remains.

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

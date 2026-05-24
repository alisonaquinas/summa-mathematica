---
title: Flows
status: tested
sources:
  - graph-theory-combinatorics-repo-derived §1
kg_deps:
  def:graph-theory-combinatorics-flows: []
  thm:graph-theory-combinatorics-flows-test:
    - def:graph-theory-combinatorics-flows
exports:
  - def:graph-theory-combinatorics-flows
  - thm:graph-theory-combinatorics-flows-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does a flow computation certify optimality?

## Objections

One objection treats this as a pattern-matching topic. Another treats the theorem name as a substitute for hypotheses. A third postpones edge cases until after the answer.

## On The Contrary

A teachable solution states the object, the hypotheses, the construction, and the certificate that proves the required conclusion.

## Main Answer

> [!def] Flows Core Definition {#def:graph-theory-combinatorics-flows}
> A flow network has source s, sink t, directed capacities, feasible flows satisfying capacity and conservation, and a residual graph showing unused or cancelable capacity.

> [!thm] Flows Main Theorem {#thm:graph-theory-combinatorics-flows-test}
> Max-flow min-cut theorem: the maximum s-t flow value equals the minimum s-t cut capacity.
> [!proof]
> Weak duality says every flow value is at most every cut capacity. After augmenting
> until no residual s-t path exists, let S be residually reachable from s. Edges from S
> to T are saturated and edges from T to S carry zero flow, so the flow value equals
> c(S,T). Equality with a cut proves optimality.

The load-bearing ideas are:

- Capacity constraints are 0<=f(e)<=c(e).
- Conservation holds at every internal vertex.
- Residual backward edges represent canceling existing flow.
- Augmenting paths increase flow by the bottleneck residual capacity.
- Bipartite matching reduces to unit-capacity flow.

Working sequence:

1. flow networks.
1. capacity constraints.
1. conservation.
1. flow value.
1. cuts.
1. residual graph.

> [!example] Cut certificate {#ex:07-flows-routine}
> **Problem.** Edges are s->a cap 3, s->b cap 2, a->t cap 2, b->t cap 3, a->b cap 1. Find a max flow.
>
> **Setup.** Send 2 on s-a-t, 2 on s-b-t, and 1 on s-a-b-t.
>
> **Answer.** Flow value is 5; cut {s} has capacity 5.
>
> **Check.** Flow equals cut capacity, so it is maximum.

> [!example] Saturated path trap {#ex:07-flows-diagnostic}
> **Problem.** Why does one saturated path not prove a flow maximum?
>
> **Setup.** Other residual paths, possibly using backward edges, may remain.
>
> **Answer.** Optimality requires no residual s-t path or a matching cut.
>
> **Check.** Local saturation is not a global certificate.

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

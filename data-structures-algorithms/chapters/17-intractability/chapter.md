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

This remediated chapter teaches from the DSA source spine: [cite: open-guide-dsa-pdf], [cite: opendsa-everything-web].

Load-bearing ideas:

- decision problems
- P and NP
- certificates
- NP-hard
- NP-complete
- reductions
- coping strategies

### Definitions And Contracts

> [!def] Intractability Core Idea {#def:data-structures-algorithms-intractability}
> A decision problem is in NP if every yes instance has a polynomial-size certificate verifiable in polynomial time; it is NP-complete if it is in NP and every NP problem reduces to it.

Convert optimization to decision form before discussing NP-completeness: ask whether a tour of length at most `K` exists, not merely for the shortest tour. A verifier checks a proposed tour quickly. Hardness comes from reductions between problems, not from failing to find a fast algorithm.

### Pseudocode

```text
verify_hamiltonian_cycle(G, certificate):
    check certificate lists every vertex once
    for each consecutive pair, including last to first:
        check the edge exists
    return true if all checks pass
```

### Worked Trace

For certificate `[A,B,C,D]`, verify uniqueness and edges `A-B`, `B-C`, `C-D`, `D-A`. If one edge is absent, that certificate fails; another certificate might still work.

### Correctness And Cost

> [!thm] Intractability Use Test {#thm:data-structures-algorithms-intractability-test}
> A solution is complete only when it states the contract, traces the construction, gives a correctness reason, and derives the relevant cost.
> [!proof]
> The contract fixes the required output. The invariant, recurrence, exchange step, or representation rule explains why the construction returns that output. The cost follows from the operations actually performed.

`NP-hard` does not imply membership in NP. `NP-complete` means both hard and in NP. Practical responses include exact exponential search for small instances, approximation, parameterized methods, heuristics, randomized search, and exploiting special input structure.

### Failure Diagnostics

Do not prove NP-completeness by showing one algorithm is slow. Do not confuse checking a certificate with finding it. Do not call optimization TSP NP-complete without naming the decision version.

### Worked Examples

#### Worked Example 1: Decision conversion

**Problem.** Convert minimum vertex cover to decision form.

**Solution.** Ask whether graph `G` has a vertex cover of size at most `K`.

#### Worked Example 2: Certificate check

**Problem.** Subset-sum target 10 with certificate `{3,7}`.

**Solution.** Check both numbers occur in the instance and sum to 10.

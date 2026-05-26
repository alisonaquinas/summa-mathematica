---
title: Divide And Conquer
status: tested
sources:
  - data-structures-algorithms-repo-derived §14
  - open-guide-dsa-pdf ch.2
  - open-guide-dsa-pdf ch.3
  - ods-python-pdf ch.11
  - opendsa-everything-web recursion
kg_deps:
  def:data-structures-algorithms-divide-and-conquer: []
  thm:data-structures-algorithms-divide-and-conquer-test:
    - def:data-structures-algorithms-divide-and-conquer
exports:
  - def:data-structures-algorithms-divide-and-conquer
  - thm:data-structures-algorithms-divide-and-conquer-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Divide And Conquer

### Teaching Target

This remediated chapter teaches from the DSA source spine: [cite: open-guide-dsa-pdf], [cite: open-guide-dsa-pdf], [cite: ods-python-pdf], [cite: opendsa-everything-web].

Load-bearing ideas:

- recursive decomposition
- base case
- combine step
- shrinking measure
- recurrences
- induction proof

### Definitions And Contracts

> [!def] Divide And Conquer Core Idea {#def:data-structures-algorithms-divide-and-conquer}
> Divide and conquer solves a problem by splitting it into smaller independent subproblems, solving them recursively, and combining their answers.

The design must name what shrinks. Binary search shrinks an interval. Mergesort shrinks array length. The base case stops recursion before the problem becomes invalid. The combine step may be trivial or central.

### Pseudocode

```text
binary_search(A, x, lo, hi):
    if lo > hi: return not_found
    mid = (lo + hi) // 2
    if A[mid] == x: return mid
    if x < A[mid]: return binary_search(A,x,lo,mid-1)
    return binary_search(A,x,mid+1,hi)
```

### Worked Trace

Search for 14 in `[2,5,8,11,14,17,20]`. Middle 11 sends search right to indices 4..6. Middle 17 sends search left to 4..4. Index 4 stores 14.

### Correctness And Cost

> [!thm] Divide And Conquer Use Test {#thm:data-structures-algorithms-divide-and-conquer-test}
> A solution is complete only when it states the contract, traces the construction, gives a correctness reason, and derives the relevant cost.
> [!proof]
> The contract fixes the required output. The invariant, recurrence, exchange step, or representation rule explains why the construction returns that output. The cost follows from the operations actually performed.

Binary search satisfies `T(n)=T(n/2)+O(1)=O(log n)`. Mergesort satisfies `T(n)=2T(n/2)+O(n)=O(n log n)`. Correctness is usually induction on input size plus a combine-step argument.

### Failure Diagnostics

If subproblems overlap heavily, dynamic programming may fit better. If recursive calls do not shrink, termination fails. In fixed-width languages, compute midpoint as `lo+(hi-lo)//2`.

### Worked Examples

#### Worked Example 1: Recurrence setup

**Problem.** Mergesort splits into halves and merges linearly. Write recurrence.

**Solution.** `T(n)=2T(n/2)+cn`, with base `T(1)=d`.

#### Worked Example 2: Base case

**Problem.** Base case for recursive maximum of an array slice?

**Solution.** A one-element slice returns that element; empty slice requires a stated policy.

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

Question: what shrinks, what combines, and what recurrence does that force?

Divide and conquer works when subproblems are smaller and mostly independent.
The combine step may be trivial, as in binary search, or load-bearing, as in
mergesort.

### Definitions And Contracts

> [!def] Divide And Conquer Core Idea {#def:data-structures-algorithms-divide-and-conquer}
> Divide and conquer solves a problem by splitting it into smaller independent subproblems, solving them recursively, and combining their answers.

> [!def] Shrinking Measure {#def:14-shrinking-measure}
> A shrinking measure is a nonnegative quantity, such as interval length, that strictly decreases on every recursive call.

> [!def] Recursion Tree {#def:14-recursion-tree}
> A recursion tree organizes recursive-call costs by level so total work can be summed across the tree.

### Design Table

| problem | subproblems | combine | recurrence |
|---|---|---|---|
| binary search | one half interval | compare midpoint | `T(n)=T(n/2)+O(1)` |
| mergesort | two halves | linear merge | `T(n)=2T(n/2)+O(n)` |
| max in array | two halves | max of two answers | `T(n)=2T(n/2)+O(1)` |
| closest-pair style tasks | two halves plus boundary work | combine-heavy | recurrence depends on boundary scan |

### Pseudocode

```text
safe_binary_search(A, x, lo, hi):
    if lo > hi: return not_found
    mid = lo + (hi - lo) // 2
    if A[mid] == x: return mid
    if x < A[mid]: return safe_binary_search(A, x, lo, mid-1)
    return safe_binary_search(A, x, mid+1, hi)
```

### Recursion Tree Walkthrough

For `T(n)=2T(n/2)+n`, level 0 costs `n`. Level 1 has two calls of size `n/2`,
total `n`. Level 2 has four calls of size `n/4`, total `n`. After `log2 n`
levels, leaves have size 1. Summing `n` across `log n` levels gives
`Theta(n log n)`.

For `T(n)=2T(n/2)+1`, internal levels have total work `1+2+4+...+n/2`, and
leaves contribute `Theta(n)`, so total work is `Theta(n)`.

### Combine-Heavy Example

To count inversions while sorting, recursively count inversions in each half,
then merge while counting split inversions. When a right-half item is copied
before remaining left-half items, it forms inversions with all unmerged left
items. The combine step is still linear, so the recurrence remains
`T(n)=2T(n/2)+O(n)`.

### Correctness And Cost

> [!thm] Divide And Conquer Use Test {#thm:data-structures-algorithms-divide-and-conquer-test}
> A divide-and-conquer solution is complete only when it states the shrinking measure, base case, subproblem contract, combine rule, recurrence, and induction proof idea.
> [!proof]
> The shrinking measure proves termination. The base case gives correct answers at minimal size. The induction hypothesis gives correct recursive answers for smaller subproblems. The combine rule must transform those answers into the original answer, and the recurrence counts the same calls and combine work.

> [!thm] Binary Search Interval Invariant {#thm:14-binary-search-invariant}
> Binary search is correct when the target, if present, remains inside the active sorted interval after every comparison.
> [!proof]
> If `x < A[mid]`, sorted order excludes `mid` and every index to its right. If `x > A[mid]`, sorted order excludes `mid` and every index to its left. The recursive interval strictly shrinks, so the search either finds `x` or proves no active position remains.

### Failure Diagnostics

- Recursing on `[lo, mid]` and `[mid, hi]` can fail to shrink a two-item range.
- Naive Fibonacci has overlapping subproblems; memoization or DP is the right
  repair.
- A recurrence copied from memory is invalid unless it matches the actual
  number of calls and combine work.

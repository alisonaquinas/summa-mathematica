---
title: Sorting
status: tested
sources:
  - data-structures-algorithms-repo-derived §12
  - ods-python-pdf ch.11
  - open-guide-dsa-pdf ch.3
  - opendsa-everything-web sorting
  - knuth-taocp-vol3-sorting-and-searching ch.5
kg_deps:
  def:data-structures-algorithms-sorting: []
  thm:data-structures-algorithms-sorting-test:
    - def:data-structures-algorithms-sorting
exports:
  - def:data-structures-algorithms-sorting
  - thm:data-structures-algorithms-sorting-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Sorting

### Teaching Target

This remediated chapter teaches from the DSA source spine: [cite: ods-python-pdf], [cite: open-guide-dsa-pdf], [cite: opendsa-everything-web], [cite: knuth-taocp-vol3-sorting-and-searching].

Load-bearing ideas:

- comparison sorts
- stability
- in-place memory
- merge sort
- quick sort
- heap sort
- counting and radix sort
- lower bound

### Definitions And Contracts

> [!def] Sorting Core Idea {#def:data-structures-algorithms-sorting}
> Sorting rearranges records into nondecreasing key order; a stable sort preserves relative order of records with equal keys.

Insertion sort is simple and good on small nearly sorted arrays. Mergesort guarantees `O(n log n)` and can be stable with extra memory. Quicksort is often fast but needs pivot care. Heapsort is in-place with worst-case `O(n log n)` but not stable. Counting and radix sort need structured bounded keys.

### Pseudocode

```text
merge_sort(A):
    if len(A) <= 1: return A
    split A into L and R
    return merge(merge_sort(L), merge_sort(R))

partition(A, lo, hi):
    pivot = A[hi]
    i = lo
    for j = lo to hi-1:
        if A[j] <= pivot:
            swap A[i], A[j]; i = i + 1
    swap A[i], A[hi]
    return i
```

### Worked Trace

Insertion sort `[4,1,3]`: shift 4 to insert 1, giving `[1,4,3]`; shift 4 to insert 3, giving `[1,3,4]`. Stability: sorting `(A,2),(B,1),(C,2)` by key should keep `A` before `C`.

### Correctness And Cost

> [!thm] Sorting Use Test {#thm:data-structures-algorithms-sorting-test}
> A solution is complete only when it states the contract, traces the construction, gives a correctness reason, and derives the relevant cost.
> [!proof]
> The contract fixes the required output. The invariant, recurrence, exchange step, or representation rule explains why the construction returns that output. The cost follows from the operations actually performed.

Comparison sorting has a decision-tree lower bound: `n!` input orders require height at least `log2(n!) = Omega(n log n)`. Non-comparison sorts beat this only by using key assumptions. Selection depends on stability, memory, key type, worst-case guarantee, and presortedness.

### Failure Diagnostics

Counting sort is not general-purpose if key range is huge. Quicksort is not normally stable. Bubble sort is quadratic and usually only pedagogical.

### Worked Examples

#### Worked Example 1: Stable output

**Problem.** Sort `(a,3),(b,2),(c,3)` by key stably.

**Solution.** `(b,2),(a,3),(c,3)`.

#### Worked Example 2: Counting fit

**Problem.** Can counting sort handle arbitrary 64-bit IDs by allocating max-key slots?

**Solution.** No. The key universe is too large for practical memory.

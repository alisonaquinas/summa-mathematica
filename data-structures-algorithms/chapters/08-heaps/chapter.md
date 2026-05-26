---
title: Heaps
status: tested
sources:
  - data-structures-algorithms-repo-derived §8
  - ods-python-pdf ch.10
  - open-guide-dsa-pdf ch.9
  - opendsa-everything-web heaps
kg_deps:
  def:data-structures-algorithms-heaps: []
  thm:data-structures-algorithms-heaps-test:
    - def:data-structures-algorithms-heaps
exports:
  - def:data-structures-algorithms-heaps
  - thm:data-structures-algorithms-heaps-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Heaps

### Teaching Target

This remediated chapter teaches from the DSA source spine: [cite: ods-python-pdf], [cite: open-guide-dsa-pdf], [cite: opendsa-everything-web].

Load-bearing ideas:

- priority queue ADT
- heap order
- implicit array
- bubble up
- trickle down
- build heap

### Definitions And Contracts

> [!def] Heaps Core Idea {#def:data-structures-algorithms-heaps}
> A binary min-heap is a complete binary tree whose parent key is no larger than either child key, commonly stored in an array.

A heap is not sorted. It promises only that the minimum is at the root. In zero-based indexing, parent of `i` is `(i-1)//2`, left child is `2i+1`, and right child is `2i+2`. Completeness keeps height logarithmic.

### Pseudocode

```text
insert(x):
    A[n] = x; n = n + 1
    i = n-1
    while i > 0 and A[i] < A[parent(i)]:
        swap A[i], A[parent(i)]
        i = parent(i)

extract_min():
    min = A[0]
    A[0] = A[n-1]; n = n - 1
    trickle_down(0)
    return min
```

### Worked Trace

Insert 4 into `[2,5,3,9,7]`: append at index 5; parent index 2 has value 3, so stop. Extract min from `[2,5,3,9,7,4]`: move 4 to root, swap with child 3, producing `[3,5,4,9,7]`.

### Correctness And Cost

> [!thm] Heaps Use Test {#thm:data-structures-algorithms-heaps-test}
> A solution is complete only when it states the contract, traces the construction, gives a correctness reason, and derives the relevant cost.
> [!proof]
> The contract fixes the required output. The invariant, recurrence, exchange step, or representation rule explains why the construction returns that output. The cost follows from the operations actually performed.

Insert and extract cost `O(log n)` because an item moves along one path. `find_min` is `O(1)`. Bottom-up build-heap is `O(n)` because most nodes are near leaves and move little.

### Failure Diagnostics

Do not binary-search a heap array; heap order is vertical. A heap is good for repeated priority removal, not for arbitrary membership or sorted iteration.

### Worked Examples

#### Worked Example 1: Index formulas

**Problem.** For zero-based index 6, find parent and children.

**Solution.** Parent 2; children 13 and 14 if within size.

#### Worked Example 2: Extract trace

**Problem.** Extract min from `[1,4,2,8,5]`.

**Solution.** Move 5 to root, swap with 2; output 1 and heap `[2,4,5,8]`.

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

Question: how can a structure find the next priority item quickly without
keeping every item fully sorted?

A binary heap stores a complete tree in an array and maintains vertical heap
order. It is a priority-queue implementation, not a sorted sequence.

### Definitions And Contracts

> [!def] Heaps Core Idea {#def:data-structures-algorithms-heaps}
> A binary min-heap is a complete binary tree whose parent key is no larger than either child key, commonly stored in an array.

> [!def] Priority Queue {#def:08-priority-queue}
> A priority queue supports insertion and repeated removal or inspection of the minimum or maximum priority item.

> [!def] Bottom-Up Heapify {#def:08-bottom-up-heapify}
> Bottom-up heapify builds a heap by trickling down internal nodes from the last parent back to the root.

### Operation Table

| operation | binary heap cost | note |
|---|---:|---|
| `find_min` | `O(1)` | root only |
| `insert` | `O(log n)` | bubble up one root-leaf path |
| `extract_min` | `O(log n)` | move last item to root and trickle down |
| `build_heap` | `O(n)` | most nodes are near leaves |
| sorted iteration | `O(n log n)` | repeated extract, not free array scan |

### Pseudocode

```text
build_heap(A):
    for i = parent(n-1) downto 0:
        trickle_down(i)

heapsort(A):
    build max-heap in A
    for end = n-1 downto 1:
        swap A[0], A[end]
        reduce heap size
        trickle_down(0)
```

### Worked Trace

Build min-heap from `[9,5,6,2,3]`. Last parent is index 1. Trickle index 1:
children are 2 and 3, so swap 5 with 2, giving `[9,2,6,5,3]`. Trickle index 0:
children are 2 and 6, so swap 9 with 2, then compare 9 with children 5 and 3,
swap with 3, giving `[2,3,6,5,9]`.

Extract min from `[2,3,6,5,9]`: output 2, move 9 to root, compare children 3
and 6, swap with 3, then swap 9 with 5. Result `[3,5,6,9]`.

### Correctness And Cost

> [!thm] Heaps Use Test {#thm:data-structures-algorithms-heaps-test}
> A heap solution is complete only when it states priority-queue semantics, heap order, array index formulas, operation trace, and cost.
> [!proof]
> Completeness gives logarithmic height. Heap order places the minimum at the root. Bubble-up and trickle-down repair the only path where the invariant may have been violated. The array formulas implement parent-child links without explicit nodes.

> [!thm] Bottom-Up Heap Build Cost {#thm:08-bottom-up-build-cost}
> Bottom-up build-heap costs `O(n)` on a binary heap.
> [!proof]
> Nodes at height `h` above leaves can move at most `h` levels, and there are at most `n/2^{h+1}` such nodes. The sum `sum_h h n/2^{h+1}` is bounded by a constant multiple of `n`.

### Boundary: Meldable Heaps

Binary heaps are strong when array locality matters. Meldable heaps support
efficient merging of two priority queues but use pointer-based randomized or
leftist-style structure. Choose them when merge is a first-class operation;
otherwise a binary heap is usually simpler.

### Failure Diagnostics

- A heap array is not sorted; binary search on it is invalid.
- Updating an item's priority needs an index handle or a lazy duplicate policy.
- Using min-heap comparisons in a max-heap makes the wrong item rise.
- Heapsort is in-place and worst-case `O(n log n)`, but it is not stable by
  default.

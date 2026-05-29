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

Question: which ordering guarantee matters: stable records, worst-case time,
small memory, bounded keys, or external storage?

Sorting algorithms share one contract but differ sharply in stability, memory,
adaptivity, and key assumptions.

### Definitions And Contracts

> [!def] Sorting Core Idea {#def:data-structures-algorithms-sorting}
> Sorting rearranges records into nondecreasing key order; a stable sort preserves relative order of records with equal keys.

> [!def] Comparison Sort {#def:12-comparison-sort}
> A comparison sort learns key order only by comparing pairs of keys.

> [!def] Stable Sort {#def:12-stable-sort}
> A stable sort preserves the original relative order of records whose keys compare equal.

### Selection Table

| algorithm | stable by default | extra space | worst-case time | good fit |
|---|---|---:|---:|---|
| insertion sort | yes | `O(1)` | `O(n^2)` | tiny or nearly sorted data |
| mergesort | yes if merge is stable | `O(n)` | `O(n log n)` | linked lists, stability, external merging |
| quicksort | no | `O(log n)` stack typical | `O(n^2)` unless guarded | in-memory speed with pivot care |
| heapsort | no | `O(1)` | `O(n log n)` | in-place worst-case guarantee |
| counting sort | yes with prefix positions | `O(n+k)` | `O(n+k)` | integer keys in small range |
| radix sort | yes if digit pass stable | `O(n+k)` per pass | depends on digit count | fixed-width structured keys |

### Merge And Partition Traces

Merge `[2,7,9]` and `[1,7,8]` stably. Compare heads: take 1 from right, 2 from
left, then equal 7s. To preserve stability across earlier/later halves, take
the left 7 before the right 7. Continue with 8 then 9. Result:
`[1,2,7L,7R,8,9]`.

Partition `[6,2,8,5,1]` around pivot 5 using the Lomuto rule. Scan 6: no
move. Scan 2: swap into low side, `[2,6,8,5,1]`. Scan 8: no move. Scan 1:
swap with first high item, `[2,1,8,5,6]`. Put pivot between sides:
`[2,1,5,8,6]`. Pivot index 2 is final, but each side is not yet sorted.

### Correctness And Cost

> [!thm] Sorting Use Test {#thm:data-structures-algorithms-sorting-test}
> A sorting answer is complete only when it states ordering contract, stability, key assumptions, memory use, worst-case or expected time, and why the algorithm fits the workload.
> [!proof]
> The contract defines legal output. Stability and key assumptions determine whether records with equal keys and non-comparison methods are valid. Memory and time bounds distinguish algorithms that share the same sorted output.

> [!thm] Comparison Sorting Lower Bound {#thm:12-comparison-lower-bound}
> Any comparison sort has worst-case `Omega(n log n)` comparisons.
> [!proof]
> A comparison sort's possible executions form a binary decision tree. It must distinguish all `n!` input permutations, so the tree has at least `n!` leaves and height at least `log2(n!) = Omega(n log n)`.

### External Sorting Boundary

When records live on disk, minimizing random access and passes can dominate
comparison count. External merge sort forms sorted runs in memory and then
merges runs sequentially. This is a storage-model choice, not a new comparison
lower-bound exception.

### Failure Diagnostics

- Counting sort fails when the key universe `k` is huge compared with `n`.
- Quicksort partitioning places one pivot, not the whole array.
- Heapsort bridges heaps to sorting by repeated root removal, but default
  heapsort does not preserve equal-key order.
- Stable multi-key sorting must sort the least significant key first.

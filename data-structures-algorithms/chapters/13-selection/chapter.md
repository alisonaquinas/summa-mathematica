---
title: Selection
status: tested
sources:
  - data-structures-algorithms-repo-derived §13
  - open-guide-dsa-pdf ch.4
  - ods-python-pdf ch.11
  - opendsa-everything-web searching
  - knuth-taocp-vol3-sorting-and-searching ch.5
kg_deps:
  def:data-structures-algorithms-selection: []
  thm:data-structures-algorithms-selection-test:
    - def:data-structures-algorithms-selection
exports:
  - def:data-structures-algorithms-selection
  - thm:data-structures-algorithms-selection-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Selection

### Teaching Target

This chapter treats selection as a search-for-rank problem, not as a thin
sorting afterthought. Open Guide chapter 4 supplies the search framing, ODS
chapter 11 supplies comparison-sorting context, OpenDSA supplies module
boundaries, and Knuth volume 3 is a restricted boundary reference for classical
sorting/searching depth.

Load-bearing ideas:

- order statistic and rank convention
- minimum and maximum as special selections
- partition invariant
- randomized quickselect
- deterministic median-of-medians
- top-k streaming with heaps
- source-safe scope: selection is aligned across search/sorting references, not claimed as a standalone local textbook chapter

### Definitions And Contracts

> [!def] Selection Core Idea {#def:data-structures-algorithms-selection}
> The kth order statistic is the item that would appear at rank `k` in sorted order under a stated zero-based or one-based convention.

Selection asks for part of the order. If the goal is one rank, sorting is often
extra work. If the goal is repeated rank queries, sorted order or a search
structure may be worth the preprocessing. Duplicates matter: the kth item is
rank-based, not necessarily the kth distinct value.

### Pseudocode

```text
quickselect(A, k):
    choose pivot p
    partition A into L (<p), E (=p), G (>p)
    if k < len(L): return quickselect(L,k)
    if k < len(L)+len(E): return p
    return quickselect(G, k-len(L)-len(E))

deterministic_select(A, k):
    split A into groups of five
    sort each small group and collect its median
    p = deterministic_select(medians, floor(len(medians)/2))
    partition around p and recurse into the rank side
```

### Worked Trace

Find zero-based `k=2` in `[7,2,9,4,5]` with pivot 5. Partition gives
`L=[2,4]`, `E=[5]`, `G=[7,9]`. Since `len(L)=2` and `E` occupies rank 2, the
answer is 5.

For duplicates, `[8,1,6,3,6]` with pivot 6 gives `L=[1,3]`, `E=[6,6]`,
`G=[8]`. The equal group covers zero-based ranks 2 and 3. Both ranks return
6, but rank 4 returns 8.

### Correctness And Cost

> [!thm] Selection Use Test {#thm:data-structures-algorithms-selection-test}
> A selection solution is complete only when it states the rank convention, preserves the partition invariant, and chooses a cost model that matches the workload.
> [!proof]
> Partitioning places every item in exactly one of three groups: smaller than the pivot, equal to it, or greater than it. The target rank either lies before the equal group, inside it, or after it with an adjusted offset, so one recursive side is sufficient.

Randomized quickselect has expected `O(n)` time because a constant fraction of
pivots are good enough to discard a constant fraction of the input. Worst-case
pivots give `O(n^2)`. Deterministic median-of-medians chooses a pivot with a
provable discard fraction and gives worst-case `O(n)`, but with larger constant
factors. Sorting costs `O(n log n)` and gives every rank. A size-`k` heap costs
`O(n log k)` for top-k streaming when `k` is small relative to `n`.

### Failure Diagnostics

Always state whether `k` is zero-based or one-based. Do not return a distinct
rank unless requested. Do not claim worst-case linear time for ordinary
quickselect. Do not use a top-k heap when the exact median of a static array is
needed and `k` is roughly `n/2`; use selection instead.

### Worked Examples

#### Worked Example 1: Deterministic-selection skeleton

**Problem.** Why do groups of five help deterministic selection?

**Solution.** Group medians give a pivot whose rank is bounded away from the
ends. After partitioning, a fixed fraction of items is known to be below the
pivot and a fixed fraction above it, preventing the `n-1` recurrence that causes
quadratic quickselect.

#### Worked Example 2: Top-k choice

**Problem.** Stream one million numbers and keep the 10 largest.

**Solution.** Maintain a size-10 min-heap. Fill it with the first ten values;
after that, discard any value not larger than the heap minimum, and replace the
minimum when a larger value arrives. The heap stores only the current top ten.

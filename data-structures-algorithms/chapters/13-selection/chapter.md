---
title: Selection
status: tested
sources:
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

This remediated chapter teaches from the DSA source spine: [cite: open-guide-dsa-pdf], [cite: ods-python-pdf], [cite: opendsa-everything-web], [cite: knuth-taocp-vol3-sorting-and-searching].

Load-bearing ideas:

- order statistic
- minimum and maximum
- partition
- quickselect
- expected cost
- top-k

### Definitions And Contracts

> [!def] Selection Core Idea {#def:data-structures-algorithms-selection}
> The kth order statistic is the item that would appear at rank `k` in sorted order under a stated zero-based or one-based convention.

Selection asks for part of the order, not the whole sorted list. Quickselect partitions around a pivot and recurses only into the side containing the target rank. A heap can maintain top-k items without sorting all data.

### Pseudocode

```text
select(A, k):
    choose pivot p
    partition A into L (<p), E (=p), G (>p)
    if k < len(L): return select(L,k)
    if k < len(L)+len(E): return p
    return select(G, k-len(L)-len(E))
```

### Worked Trace

Find zero-based `k=2` in `[7,2,9,4,5]` with pivot 5. Partition gives `L=[2,4]`, `E=[5]`, `G=[7,9]`. Rank 2 lies in `E`, so answer is 5.

### Correctness And Cost

> [!thm] Selection Use Test {#thm:data-structures-algorithms-selection-test}
> A solution is complete only when it states the contract, traces the construction, gives a correctness reason, and derives the relevant cost.
> [!proof]
> The contract fixes the required output. The invariant, recurrence, exchange step, or representation rule explains why the construction returns that output. The cost follows from the operations actually performed.

Randomized quickselect has expected `O(n)` time because enough pivots discard a constant fraction. Worst-case pivots give `O(n^2)`. Sorting costs `O(n log n)` but gives all ranks. A size-k heap costs `O(n log k)` for top-k streams.

### Failure Diagnostics

Always state whether k is zero-based. Do not return kth distinct value unless requested; duplicates occupy multiple ranks.

### Worked Examples

#### Worked Example 1: Partition rank

**Problem.** For `[8,1,6,3,6]` pivot 6, which ranks does the equal group cover?

**Solution.** Smaller group length 2; two equal 6s cover zero-based ranks 2 and 3.

#### Worked Example 2: Top-k choice

**Problem.** Stream one million numbers and keep 10 largest.

**Solution.** Maintain a size-10 min-heap and discard values not larger than the heap minimum.

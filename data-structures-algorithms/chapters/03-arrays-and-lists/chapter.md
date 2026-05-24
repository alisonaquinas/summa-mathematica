---
title: Arrays And Lists
status: tested
sources:
  - ods-python-pdf ch.2
  - open-guide-dsa-pdf ch.5
  - opendsa-everything-web linear-structures
kg_deps:
  def:data-structures-algorithms-arrays-and-lists: []
  thm:data-structures-algorithms-arrays-and-lists-test:
    - def:data-structures-algorithms-arrays-and-lists
exports:
  - def:data-structures-algorithms-arrays-and-lists
  - thm:data-structures-algorithms-arrays-and-lists-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Arrays And Lists

### Teaching Target

This remediated chapter teaches from the DSA source spine rather than the former scaffold: [cite: ods-python-pdf], [cite: open-guide-dsa-pdf], [cite: opendsa-everything-web].

Load-bearing ideas:

- array indexing
- logical size
- capacity
- resizing
- shifts
- circular buffers

### Definitions And Contracts

> [!def] Arrays And Lists Core Idea {#def:data-structures-algorithms-arrays-and-lists}
> An array-backed list stores logical item `i` at a computable position in a contiguous block; a dynamic array separates size `n` from capacity `c`.

Indexing is cheap because address calculation is direct. Ordered middle insertion and deletion are costly because a suffix shifts. A dynamic array grows by allocating a larger block and copying live items. Doubling capacity makes the spikes rare enough for amortized constant append.

### Pseudocode

```text
append(x):
    if n == capacity:
        resize(max(1, 2*capacity))
    A[n] = x
    n = n + 1

remove(i):
    require 0 <= i < n
    x = A[i]
    for k = i to n-2:
        A[k] = A[k+1]
    n = n - 1
    return x
```

### Worked Trace

With capacity 2 and values `[a,b]`, appending `c` resizes to 4, copies `a,b`, writes `c`, and leaves one spare slot. Appending `d` uses the spare slot. Appending `e` resizes to 8.

### Correctness And Cost

> [!thm] Arrays And Lists Use Test {#thm:data-structures-algorithms-arrays-and-lists-test}
> A solution is complete only when it states the contract, traces the construction, gives a correctness reason, and derives the relevant cost.
> [!proof]
> The contract fixes the required output. The invariant, recurrence, exchange step, or representation rule explains why the construction returns that output. The cost follows from the operations actually performed.

`get` and `set` are `O(1)`. `add(i,x)` and `remove(i)` shift `Theta(n-i)` items. Across `m` doubling appends, total copied items are less than `2m`, so append is `O(1)` amortized. A circular buffer maps logical `i` to `(head+i) mod capacity`.

### Failure Diagnostics

Confusing capacity with size reads unused slots. Growing by one cell makes `m` appends cost `Theta(m^2)` copies. Forgetting modulo in a circular buffer eventually runs past the array.

### Worked Examples

#### Worked Example 1: Resize trace

**Problem.** Start capacity 1. Append `A,B,C,D,E`; record capacities.

**Solution.** Capacities after appends: 1,2,4,4,8.

#### Worked Example 2: Shift trace

**Problem.** Remove index 1 from `[10,20,30,40]`.

**Solution.** Return 20, shift 30 and 40 left, and set size to 3.

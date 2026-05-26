---
title: Arrays And Lists
status: tested
sources:
  - data-structures-algorithms-repo-derived §3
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

This chapter now teaches both sides of the title: array-backed lists from ODS
chapter 2, linked lists from Open Guide chapter 5 and ODS chapter 3, and the
linear-structure boundary used by OpenDSA.

Load-bearing ideas:

- logical index versus physical storage
- size versus capacity
- resizing and amortized append
- suffix shifts in arrays
- singly and doubly linked nodes
- pointer rewiring and sentinels
- circular buffers for queues

### Definitions And Contracts

> [!def] Arrays And Lists Core Idea {#def:data-structures-algorithms-arrays-and-lists}
> A list ADT stores an ordered sequence and supports position-based operations; an implementation chooses either indexed contiguous storage or linked node storage.

An array-backed list stores logical item `i` at a computable position in a
contiguous block. A dynamic array separates logical size `n` from allocated
capacity `c`; unused cells are not part of the list. A linked list stores each
item in a node with one or more links. In a singly linked list, a node has
`next`; in a doubly linked list, it has `prev` and `next`. Linked lists make
local insertion cheap once the position node is known, but finding that position
usually costs a traversal.

### Pseudocode

```text
array_append(x):
    if n == capacity: resize(max(1, 2*capacity))
    A[n] = x; n = n + 1

array_remove(i):
    require 0 <= i < n
    x = A[i]
    for k = i to n-2: A[k] = A[k+1]
    n = n - 1
    return x

sll_insert_after(u, x):
    v = Node(x)
    v.next = u.next
    u.next = v

dll_remove(v):
    v.prev.next = v.next
    v.next.prev = v.prev
```

### Worked Trace

Array append with capacity 2 and values `[a,b]`: appending `c` resizes to 4,
copies `a,b`, writes `c`, and leaves one spare slot. Appending `d` uses the
spare slot. Appending `e` resizes to 8.

Singly linked insertion after node `B` in `A -> B -> D`: create node `C`; set
`C.next = D`; then set `B.next = C`. The order matters. If `B.next` is changed
before saving `D`, the suffix is lost. Doubly linked deletion of `C` in
`B <-> C <-> D` updates two surrounding links: `B.next = D` and `D.prev = B`.

### Correctness And Cost

> [!thm] Arrays And Lists Use Test {#thm:data-structures-algorithms-arrays-and-lists-test}
> A correct list implementation preserves sequence order, exposes only the logical size, and updates every representation link or array cell needed by the operation contract.
> [!proof]
> For arrays, the invariant says logical index `i` is stored at the corresponding physical slot, so shifts preserve order after insertion or deletion. For linked lists, each rewiring proof checks the predecessor, inserted or removed node, and successor. The cost follows from whether the operation uses direct addressing, traversal, copying, or pointer updates.

Array `get` and `set` are `O(1)`. `add(i,x)` and `remove(i)` shift
`Theta(n-i)` items. Across `m` doubling appends, total copied items are less
than `2m`, so append is amortized `O(1)`. In a linked list, insertion or
deletion at a known node is `O(1)`, but search by index is `O(n)`. A circular
buffer maps logical `i` to `(head+i) mod capacity`, giving queue operations
without shifting.

### Failure Diagnostics

Confusing capacity with size reads unused slots. Growing by one cell makes
`m` appends cost `Theta(m^2)` copies. Forgetting modulo in a circular buffer
eventually runs past the array. In a linked list, the most common bug is losing
the rest of the chain by overwriting a pointer before saving it. In a doubly
linked list, updating only one direction leaves a list that traverses
differently forward and backward.

### Worked Examples

#### Worked Example 1: Resize and amortized trace

**Problem.** Start capacity 1. Append `A,B,C,D,E`; record capacities and total
copied items.

**Solution.** Capacities after appends are 1, 2, 4, 4, 8. Resizes before `B`,
`C`, and `E` copy 1, 2, and 4 items, so 7 old items are copied across 5 appends.
The spikes are expensive individually, but the geometric total is linear.

#### Worked Example 2: Linked-list splice

**Problem.** Insert `30` after node `20` in `10 -> 20 -> 40`.

**Solution.** Save `old_next = 40`, create node `30`, set `30.next = old_next`,
then set `20.next = 30`. The resulting chain is `10 -> 20 -> 30 -> 40`; no
node is duplicated or orphaned.

---
title: Binary Search Trees
status: tested
sources:
  - data-structures-algorithms-repo-derived §7
  - ods-python-pdf ch.4
  - ods-python-pdf ch.6
  - ods-python-pdf ch.7
  - ods-python-pdf ch.8
  - ods-python-pdf ch.9
  - open-guide-dsa-pdf ch.8
  - opendsa-everything-web binary-search-trees
kg_deps:
  def:data-structures-algorithms-binary-search-trees: []
  thm:data-structures-algorithms-binary-search-trees-test:
    - def:data-structures-algorithms-binary-search-trees
exports:
  - def:data-structures-algorithms-binary-search-trees
  - thm:data-structures-algorithms-binary-search-trees-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Binary Search Trees

### Teaching Target

This remediated chapter teaches from the DSA source spine: [cite: ods-python-pdf], [cite: open-guide-dsa-pdf], [cite: opendsa-everything-web].

Load-bearing ideas:

- BST invariant
- search
- insert
- delete cases
- predecessor and successor
- height dependence
- balanced trees
- skiplists

### Definitions And Contracts

> [!def] Binary Search Trees Core Idea {#def:data-structures-algorithms-binary-search-trees}
> A binary search tree stores keys so every key in a node left subtree is smaller and every key in the right subtree is larger, subject to a fixed duplicate policy.

The invariant must hold at every node, not only between parents and children. Search compares with the current key and discards one subtree. Insert follows the failed search path. Delete handles leaf, one-child, and two-child cases; the two-child case moves a predecessor or successor then removes the moved node.

### Pseudocode

```text
search(u, k):
    while u is not null:
        if k == u.key: return u
        if k < u.key: u = u.left
        else: u = u.right
    return null
```

### Worked Trace

Insert 8,3,10,1,6,14,4. Search for 4: compare with 8, go left to 3, go right to 6, go left to 4. Deleting key 3 with successor replacement copies 4 into that node and removes the old leaf 4 under 6.

### Correctness And Cost

> [!thm] Binary Search Trees Use Test {#thm:data-structures-algorithms-binary-search-trees-test}
> A solution is complete only when it states the contract, traces the construction, gives a correctness reason, and derives the relevant cost.
> [!proof]
> The contract fixes the required output. The invariant, recurrence, exchange step, or representation rule explains why the construction returns that output. The cost follows from the operations actually performed.

Search, insert, and delete follow one root-to-leaf path and cost `O(h)`. Balanced height gives `O(log n)`; sorted insertion into a plain BST gives height `n-1`. The comparison step is correct because the invariant excludes the discarded subtree.

### Balance And Ordered-Set Families

Plain BSTs explain the invariant, but production ordered sets usually add a
height-control rule. A treap stores a random priority at each node and maintains
both BST order by key and heap order by priority. A scapegoat tree rebuilds a
too-heavy subtree after imbalance is detected. A red-black tree simulates a
balanced multiway tree with colors and rotations. A skiplist is not a tree, but
it solves the same ordered-set problem with probabilistic towers: search moves
right while possible and drops down when the next key is too large.

| Family | Search/update target | Extra invariant |
| --- | --- | --- |
| plain BST | `O(h)` | key order only |
| treap | expected `O(log n)` | key order plus heap priorities |
| red-black tree | worst-case `O(log n)` | color/black-height rules |
| skiplist | expected `O(log n)` | random tower levels |

The synthesis lesson is that "BST" names the ordering invariant, not an
automatic `O(log n)` guarantee. To claim logarithmic worst-case time, cite the
balancing mechanism.

### Failure Diagnostics

Checking only parent-child order misses violations such as root 10, right child 15, and 15 left child 8. Validation needs inherited lower and upper bounds. A second failure is claiming `O(log n)` for a plain BST after sorted insertion; the height certificate must be shown or a balanced family chosen.

### Worked Examples

#### Worked Example 1: Search path

**Problem.** Root 20, left 10, right 30, and 10 right child 15: search for 15.

**Solution.** Compare 15<20, go left; 15>10, go right; find 15.

#### Worked Example 2: Invariant violation

**Problem.** Root 10 has right child 15, and 15 left child 8. Is this a BST?

**Solution.** No. The 8 lies in the right subtree of 10 but is less than 10.

#### Worked Example 3: Skiplist search route

**Problem.** A skiplist search for 23 at the top level sees next keys 10, 19,
and 31. What happens at 19?

**Solution.** Move right from 10 to 19, but do not move to 31 because it exceeds
23. Drop down a level at 19 and continue. The route preserves the same
predecessor/successor logic as a search tree.

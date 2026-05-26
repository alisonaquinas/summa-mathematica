---
title: Trees
status: tested
sources:
  - data-structures-algorithms-repo-derived §6
  - ods-python-pdf ch.6
  - open-guide-dsa-pdf ch.8
  - opendsa-everything-web trees
  - knuth-taocp-vol1-fundamental-algorithms ch.2
kg_deps:
  def:data-structures-algorithms-trees: []
  thm:data-structures-algorithms-trees-test:
    - def:data-structures-algorithms-trees
exports:
  - def:data-structures-algorithms-trees
  - thm:data-structures-algorithms-trees-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Trees

### Teaching Target

This remediated chapter teaches from the DSA source spine: [cite: ods-python-pdf], [cite: open-guide-dsa-pdf], [cite: opendsa-everything-web], [cite: knuth-taocp-vol1-fundamental-algorithms].

Load-bearing ideas:

- rooted trees
- depth
- height
- recursive traversal
- node representation
- level order

### Definitions And Contracts

> [!def] Trees Core Idea {#def:data-structures-algorithms-trees}
> A rooted tree is a node set with one root and parent-child links such that every nonroot node has exactly one parent and there are no cycles.

Depth counts edges from the root to a node. Height counts the longest downward path to a leaf. Size is the number of nodes. A binary tree limits each node to left and right children; a general tree may have any number of children.

### Pseudocode

```text
preorder(u):
    if u is null: return
    visit(u)
    preorder(u.left)
    preorder(u.right)

inorder(u):
    if u is null: return
    inorder(u.left)
    visit(u)
    inorder(u.right)
```

### Worked Trace

For root `A` with children `B,C`, and `B` with children `D,E`, preorder is `A,B,D,E,C`; postorder is `D,E,B,C,A`; level order is `A,B,C,D,E`. For the binary shape, inorder is `D,B,E,A,C`.

### Correctness And Cost

> [!thm] Trees Use Test {#thm:data-structures-algorithms-trees-test}
> A solution is complete only when it states the contract, traces the construction, gives a correctness reason, and derives the relevant cost.
> [!proof]
> The contract fixes the required output. The invariant, recurrence, exchange step, or representation rule explains why the construction returns that output. The cost follows from the operations actually performed.

Recursive traversal is correct because a tree is root plus disjoint subtrees. Visiting every node once costs `Theta(n)`. Recursive stack space is `O(h)`, where `h` is height; a chain has height `n-1`, while balanced binary trees have logarithmic height.

### Failure Diagnostics

Do not confuse root depth 0 with root height. Do not assume inorder is meaningful for arbitrary general trees. A node with two parents violates rooted-tree structure.

### Worked Examples

#### Worked Example 1: Traversal orders

**Problem.** Find preorder and postorder for root `r` with children `a,b`, where `a` has child `c`.

**Solution.** Preorder `r,a,c,b`; postorder `c,a,b,r`.

#### Worked Example 2: Height count

**Problem.** A chain of 6 nodes has what edge-height?

**Solution.** Height 5, because the longest root-leaf path has 5 edges.

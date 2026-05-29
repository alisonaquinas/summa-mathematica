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

Question: which links make a hierarchy a tree rather than merely a graph?

Trees support recursive algorithms because every nonroot node has one parent,
and child subtrees are disjoint. Representation choices determine whether child
iteration, parent navigation, insertion, and traversal are cheap.

### Definitions And Contracts

> [!def] Trees Core Idea {#def:data-structures-algorithms-trees}
> A rooted tree is a node set with one root and parent-child links such that every nonroot node has exactly one parent and there are no cycles.

> [!def] Tree Representation {#def:06-tree-representation}
> A tree representation is the stored link scheme, such as left/right child fields, a child list, a parent pointer, or an array of parent indices.

> [!def] Traversal Order {#def:06-traversal-order}
> A traversal order is a rule for visiting each node exactly once, commonly preorder, postorder, inorder for binary trees, or level order.

### Structural Picture

```text
        A
      / | \
     B  C  D
       / \
      E   F
```

`A` has depth 0. `E` has depth 2. The height of `A` is 2. The parent of `E` is
`C`. The subtree rooted at `C` contains `C,E,F`. A parent pointer from `E` to
`C` is allowed; an extra child edge from `F` back to `A` creates a cycle and
destroys the tree.

### Representation Table

| representation | best operation | cost warning |
|---|---|---|
| left/right fields | binary traversal | cannot store more than two children |
| child list per node | iterate arbitrary children | parent lookup needs extra pointer or search |
| parent pointer | upward navigation | child iteration still needs child links |
| parent array | compact static tree | inserting nodes may require array maintenance |

### Pseudocode

```text
preorder(u):
    if u is null: return
    visit(u)
    for child in u.children:
        preorder(child)

level_order(root):
    Q.enqueue(root)
    while Q not empty:
        u = Q.dequeue()
        visit(u)
        for child in u.children: Q.enqueue(child)
```

### Worked Trace

For the picture above, preorder is `A,B,C,E,F,D`, postorder is
`B,E,F,C,D,A`, and level order is `A,B,C,D,E,F`. Inorder is not defined for
this general tree; it becomes meaningful only after a binary left/right
convention is fixed.

### Correctness And Cost

> [!thm] Trees Use Test {#thm:data-structures-algorithms-trees-test}
> A tree algorithm is complete only when it states the root convention, representation, traversal order, structural invariant, and cost in terms of node count and height.
> [!proof]
> The root convention defines parent and depth. The representation says which links can be followed in constant time. The invariant excludes cycles and multiple parents. Recursive traversal is correct because subtrees are disjoint; each recursive call owns a smaller subtree.

> [!thm] Traversal Visits Once {#thm:06-traversal-visits-once}
> A traversal that recursively visits each child subtree of a rooted tree visits each reachable node exactly once.
> [!proof]
> Induct on subtree size. The root is visited once by the current call. Each child subtree is smaller, and distinct child subtrees share no nodes because every nonroot has one parent. The induction hypothesis gives one visit per child-subtree node.

### Failure Diagnostics

- A node with two parents is not a rooted tree node under this contract.
- A cycle can make recursive traversal nonterminating.
- Height is not size: a chain of `n` nodes has height `n-1`, while a balanced
  binary tree has logarithmic height.
- Inorder examples require a binary representation; general trees need an
  explicit child ordering.

### Worked Examples

#### Worked Example 1: Parent-array check

**Problem.** Parent array `[-1,0,0,2,2]` uses index 0 as root. Is it a tree?

**Solution.** Yes, if `-1` occurs once and every other parent index eventually
reaches 0 without cycling. The edges are `0->1`, `0->2`, `2->3`, `2->4`.

#### Worked Example 2: Malformed structure

**Problem.** Edges are `A->B`, `C->B`, with roots `A` and `C`. Is this one
rooted tree?

**Solution.** No. Node `B` has two parents, and there is no single root reaching
all nodes under the one-parent rule.

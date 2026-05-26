---
title: Dynamic Programming
status: tested
sources:
  - data-structures-algorithms-repo-derived §15
  - open-guide-dsa-pdf ch.10
  - opendsa-everything-web dynamic-programming
kg_deps:
  def:data-structures-algorithms-dynamic-programming: []
  thm:data-structures-algorithms-dynamic-programming-test:
    - def:data-structures-algorithms-dynamic-programming
exports:
  - def:data-structures-algorithms-dynamic-programming
  - thm:data-structures-algorithms-dynamic-programming-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Dynamic Programming

### Teaching Target

This chapter teaches DP as a reusable design pattern: choose a state, prove the
recurrence, fill or memoize the state graph, and reconstruct an answer when the
problem asks for an object rather than only a value. Open Guide chapter 10
anchors Fibonacci, matrix-chain, and LCS style examples; OpenDSA is used as the
module boundary check.

Load-bearing ideas:

- state meaning
- base cases
- recurrence
- memoization versus tabulation
- table order
- reconstruction pointers
- optimization by reducing stored state
- greedy/DP distinction

### Definitions And Contracts

> [!def] Dynamic Programming Core Idea {#def:data-structures-algorithms-dynamic-programming}
> Dynamic programming stores answers to overlapping subproblems whose optimal answers can be composed from smaller answers.

A DP solution is not complete when it merely says "make a table." It must name
what each entry means, identify base cases, give a recurrence that uses smaller
states, choose an evaluation order, and record choices if the final object must
be reconstructed. Memoization follows recursive demand; tabulation fills states
in an order that guarantees prerequisites are already known.

### Pseudocode

```text
lcs(X, Y):
    let dp be (m+1) by (n+1) zeros
    let parent be an (m+1) by (n+1) table
    for i = 1 to m:
        for j = 1 to n:
            if X[i-1] == Y[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
                parent[i][j] = "diag"
            else if dp[i-1][j] >= dp[i][j-1]:
                dp[i][j] = dp[i-1][j]
                parent[i][j] = "up"
            else:
                dp[i][j] = dp[i][j-1]
                parent[i][j] = "left"
    return dp[m][n], parent
```

### Worked Table

For `X = AB` and `Y = ACB`, the LCS length table is:

| `dp[i][j]` | empty | A | C | B |
| --- | --- | --- | --- | --- |
| empty | 0 | 0 | 0 | 0 |
| A | 0 | 1 | 1 | 1 |
| B | 0 | 1 | 1 | 2 |

The bottom-right value is 2. Reconstruction follows parent pointers backward:
from `(2,3)` match `B`, move diagonally to `(1,2)`, move left to `(1,1)`, match
`A`, then reverse the collected letters to get `AB`.

### Second Pattern: Matrix-Chain Shape

For matrix-chain multiplication, the state is `cost[i][j]`, the minimum scalar
multiplications needed to multiply matrices `i..j`. The recurrence tries each
split `k`:

```text
cost[i][j] = min_k cost[i][k] + cost[k+1][j] + rows_i * cols_k * cols_j
```

The point is not the matrix formula itself; it is the state-design lesson. A
single local greedy split is not reliable because the best split depends on the
costs of both subchains.

### Correctness And Cost

> [!thm] Dynamic Programming Use Test {#thm:data-structures-algorithms-dynamic-programming-test}
> A DP solution is complete only when the state meaning, recurrence, fill order, reconstruction plan, and cost are all explicit.
> [!proof]
> Induct on the partial order of states. Base states are correct by definition. For each later state, the recurrence considers exactly the smaller cases that can precede a valid solution and combines them according to the problem contract.

For LCS, there are `mn` states, each filled in `O(1)`, so time is `O(mn)`.
Storing the whole table gives `O(mn)` space and supports reconstruction. If only
the length is needed, two rows give `O(min(m,n))` space because row `i` depends
only on row `i-1` and the current row's left neighbor.

### Failure Diagnostics

Greedy can fail where DP is needed: coins 1, 3, 4 for amount 6 makes
largest-first choose `4+1+1`, but optimum is `3+3`. A table without a state
meaning is not a DP solution. A recurrence that refers to a future state cannot
be tabulated in the proposed order. A value-only table cannot reconstruct the
chosen object unless choice pointers or equivalent evidence are stored.

### Worked Examples

#### Worked Example 1: Memoized Fibonacci states

**Problem.** How many memoized states are needed for `F(6)`?

**Solution.** Seven states, `F(0)` through `F(6)`, are computed once each. The
call tree still branches conceptually, but repeated calls return from the cache.

#### Worked Example 2: Reconstruction choice

**Problem.** In LCS, `X[i-1] != Y[j-1]` and `dp[i-1][j] > dp[i][j-1]`. What
parent pointer should be stored?

**Solution.** Store `"up"` and copy `dp[i-1][j]`. Reconstruction moves to the
state that preserved the optimal value.

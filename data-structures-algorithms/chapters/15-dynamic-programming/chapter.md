---
title: Dynamic Programming
status: tested
sources:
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

This remediated chapter teaches from the DSA source spine: [cite: open-guide-dsa-pdf], [cite: opendsa-everything-web].

Load-bearing ideas:

- state
- recurrence
- base case
- memoization
- tabulation
- reconstruction
- overlap

### Definitions And Contracts

> [!def] Dynamic Programming Core Idea {#def:data-structures-algorithms-dynamic-programming}
> Dynamic programming stores answers to overlapping subproblems whose optimal answers can be composed from smaller answers.

A DP solution names a state, gives base cases and a recurrence, chooses memoization or tabulation, and records choices if reconstruction is required. DP is not just recursion; repeated subproblems and sufficient state are essential.

### Pseudocode

```text
lcs(X, Y):
    let dp be (m+1) by (n+1) zeros
    for i = 1 to m:
        for j = 1 to n:
            if X[i-1] == Y[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    return dp[m][n]
```

### Worked Trace

For Fibonacci, memoization stores each `F(k)` once instead of recomputing. For LCS of `AB` and `ACB`, matching `A` gives length 1 in the first row/column, and matching `B` at the end gives `dp[2][3]=2`.

### Correctness And Cost

> [!thm] Dynamic Programming Use Test {#thm:data-structures-algorithms-dynamic-programming-test}
> A solution is complete only when it states the contract, traces the construction, gives a correctness reason, and derives the relevant cost.
> [!proof]
> The contract fixes the required output. The invariant, recurrence, exchange step, or representation rule explains why the construction returns that output. The cost follows from the operations actually performed.

For LCS, `dp[i][j]` means best length using prefixes of lengths `i` and `j`. If last characters match, extend `dp[i-1][j-1]`; otherwise exclude one last character. There are `mn` states, each `O(1)`, so time and table space are `O(mn)`.

### Failure Diagnostics

Greedy can fail where DP is needed: coins 1,3,4 for amount 6 gives greedy 4+1+1, but optimum is 3+3. A table without a clear state meaning is not a DP solution.

### Worked Examples

#### Worked Example 1: Fibonacci states

**Problem.** How many memoized states are needed for `F(6)`?

**Solution.** Seven states: `F(0)` through `F(6)`.

#### Worked Example 2: LCS transition

**Problem.** If `X[i-1] != Y[j-1]`, what is `dp[i][j]`?

**Solution.** `max(dp[i-1][j], dp[i][j-1])`.

---
title: Asymptotic Analysis
status: tested
sources:
  - data-structures-algorithms-repo-derived §2
  - open-guide-dsa-pdf ch.1
  - ods-python-pdf ch.1
  - opendsa-everything-web algorithm-analysis
  - knuth-taocp-vol1-fundamental-algorithms ch.1
kg_deps:
  def:data-structures-algorithms-asymptotic-analysis: []
  thm:data-structures-algorithms-asymptotic-analysis-test:
    - def:data-structures-algorithms-asymptotic-analysis
exports:
  - def:data-structures-algorithms-asymptotic-analysis
  - thm:data-structures-algorithms-asymptotic-analysis-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Asymptotic Analysis

### Teaching Target

This remediated chapter teaches from the DSA source spine rather than the former scaffold: [cite: open-guide-dsa-pdf], [cite: ods-python-pdf], [cite: opendsa-everything-web], [cite: knuth-taocp-vol1-fundamental-algorithms].

Load-bearing ideas:

- Big-O
- Big-Omega
- Big-Theta
- loop counting
- recurrences
- amortized cost

### Definitions And Contracts

> [!def] Asymptotic Analysis Core Idea {#def:data-structures-algorithms-asymptotic-analysis}
> For nonnegative functions, `f(n)=O(g(n))` means constants `c,n0` exist with `f(n) <= c g(n)` for all `n >= n0`; `Theta` means matching upper and lower bounds.

Asymptotic notation compares growth after constants and small inputs stop mattering. Worst case bounds every input of size `n`; average case needs a distribution; expected cost often uses randomness; amortized cost spreads bursty work over a sequence.

### Pseudocode

```text
count_pairs(A):
    count = 0
    for i = 0 to n-1:
        for j = i+1 to n-1:
            count = count + 1
    return count
```

### Worked Trace

For `n=5`, inner counts are 4,3,2,1,0. Total work is `10 = n(n-1)/2`, hence `Theta(n^2)`. Binary search on 16 items uses at most 5 probes, matching logarithmic growth.

### Correctness And Cost

> [!thm] Asymptotic Analysis Use Test {#thm:data-structures-algorithms-asymptotic-analysis-test}
> A solution is complete only when it states the contract, traces the construction, gives a correctness reason, and derives the relevant cost.
> [!proof]
> The contract fixes the required output. The invariant, recurrence, exchange step, or representation rule explains why the construction returns that output. The cost follows from the operations actually performed.

`3n^2+7n+2 <= 12n^2` for `n>=1`, so it is `O(n^2)`; it is also at least `3n^2`, so `Theta(n^2)`. The recurrence `T(n)=2T(n/2)+n` has cost `n` per level and `log n` levels, so `Theta(n log n)`.

### Failure Diagnostics

Do not use `O` when proving only a lower bound. Do not call one resize `O(1)` worst case; dynamic-array append is `O(1)` amortized over many appends.

### Worked Examples

#### Worked Example 1: Loop count

**Problem.** Count assignments where `j` runs from `0` to `i-1` for each `i`.

**Solution.** Total `0+1+...+(n-1)=n(n-1)/2`, so `Theta(n^2)`.

#### Worked Example 2: Recurrence

**Problem.** Solve `T(n)=T(n/2)+1`.

**Solution.** The input halves each level, giving `Theta(log n)` levels.

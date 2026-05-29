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

Question: when two correct programs solve the same problem, which cost claim is
strong enough to justify choosing one over the other?

This chapter treats asymptotic analysis as a design tool. The input-size
parameter must be named, the operation being counted must be fixed, and the
bound type must be stated. Worst-case cost bounds all inputs of size `n`.
Average-case cost requires an input distribution. Expected cost usually comes
from algorithmic randomness. Amortized cost spreads occasional expensive
operations across a sequence.

Load-bearing ideas: growth bounds, loop counts, recurrences, recursion trees,
lower-bound language, expected/average/amortized distinctions, and cost-based
data-structure choice.

### Definitions And Contracts

> [!def] Asymptotic Analysis Core Idea {#def:data-structures-algorithms-asymptotic-analysis}
> For nonnegative functions, `f(n)=O(g(n))` means constants `c,n0` exist with `f(n) <= c g(n)` for all `n >= n0`; `Theta` means matching upper and lower bounds.

> [!def] Cost Model {#def:02-cost-model}
> A cost model names the input-size parameter and the primitive operations being counted.

> [!def] Amortized Cost {#def:02-amortized-cost}
> An amortized bound controls the total cost of a sequence and then reports the average cost per operation in that sequence.

If `f(n)=Theta(g(n))`, then `f` is both `O(g)` and `Omega(g)`. If `f(n)=O(g(n))`
only, the statement is one-sided: a linear algorithm is also `O(n^2)`, but it
is not `Theta(n^2)`. Use the tightest honest bound when comparing algorithms.

### Growth And Bound Table

| expression | tight class | reason |
|---|---:|---|
| `9n+30` | `Theta(n)` | linear term dominates constants |
| `4n log n + 7n` | `Theta(n log n)` | `n log n` dominates `n` |
| `3n^2 + 20n log n` | `Theta(n^2)` | quadratic term dominates |
| `2^n + n^5` | `Theta(2^n)` | exponential dominates polynomial |
| `log(n^3)` | `Theta(log n)` | constant factors inside logarithms become multipliers |

Lower bounds are not just slow-algorithm reports. A comparison-sorting lower
bound says every algorithm in that model needs enough comparisons in some
case. An upper bound says a particular algorithm achieves a cost.

### Pseudocode

```text
count_pairs(A):
    count = 0
    for i = 0 to n-1:
        for j = i+1 to n-1:
            count = count + 1
    return count
```

### Worked Traces

For `n=5`, the inner-loop counts are `4,3,2,1,0`. Total work is
`10 = n(n-1)/2`, hence `Theta(n^2)`. The same program is `O(n^3)`, but that
bound hides the useful information.

Binary search on 16 items checks at most five positions: sizes
`16,8,4,2,1`. The recurrence is `T(n)=T(n/2)+1`, so the number of levels is
`floor(log2 n)+1`.

For dynamic-array append with doubling, appending eight items from capacity one
does writes for new items plus copies on resizes: new writes `8`, copies
`1+2+4=7`, total `15`. The total is below `2n`, so the amortized append cost is
`O(1)` even though one resize is `Theta(n)` worst case.

### Recurrence Walkthrough

For `T(n)=2T(n/2)+n`, level 0 costs `n`. Level 1 has two subproblems of size
`n/2`, total `n`. Level 2 has four subproblems of size `n/4`, total `n`.
There are `log2 n` split levels, so total combine cost is `Theta(n log n)`.
For `T(n)=T(n/2)+n`, the level costs are `n + n/2 + n/4 + ... < 2n`, so the
answer is `Theta(n)`.

### Correctness And Cost

> [!thm] Asymptotic Analysis Use Test {#thm:data-structures-algorithms-asymptotic-analysis-test}
> A cost claim is complete only when it identifies the input parameter, the operation being counted, the bound type, and the derivation path.
> [!proof]
> Without the input parameter, the variable has no meaning. Without the counted operation, two analyses may measure different work. Without the bound type, `O`, `Omega`, `Theta`, expected, average, and amortized claims can be confused. The derivation connects the claim to loops, levels, or sequence totals rather than to a guess.

> [!thm] Aggregate Resize Bound {#thm:02-amortized-resize-bound}
> Doubling an array when full gives `O(1)` amortized append.
> [!proof]
> Across `n` appends, each inserted item is copied only when it belongs to an old full capacity block. The copied counts form `1+2+4+... < 2n`. Adding the `n` direct writes gives `O(n)` total work, hence `O(1)` amortized work per append.

### Failure Diagnostics

- Saying "binary search is `O(1)` because it checks one middle item" ignores
  the number of halving rounds.
- Saying "hash lookup is `O(1)`" without expected-case or load-factor
  conditions hides worst-case collision chains.
- Using average-case language without a distribution is not analysis.
- Treating one resize as cheap confuses amortized and worst-case cost.

### Worked Examples

#### Worked Example 1: Expected probe count

**Problem.** A randomized algorithm tries a candidate and succeeds with
probability `1/4` independently each time. What is the expected number of
tries?

**Solution.** The expected count of geometric trials is `1/p`, so the answer is
`4`. This is not an average over input order; it is expectation over the
algorithm's random choices.

#### Worked Example 2: Method choice

**Problem.** A fixed list of `n` keys will receive `q` membership queries. Compare
linear scan, sorting plus binary search, and hashing.

**Solution.** Linear scan costs `Theta(nq)`. Sorting first costs
`Theta(n log n + q log n)`. Building a hash table costs expected `Theta(n+q)`
when hashing is good and load factor is bounded. If worst-case guarantees or
ordered queries matter, the hash answer needs qualification.

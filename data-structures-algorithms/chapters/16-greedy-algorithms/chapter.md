---
title: Greedy Algorithms
status: tested
sources:
  - data-structures-algorithms-repo-derived §16
  - open-guide-dsa-pdf ch.11
  - open-guide-dsa-pdf ch.12
  - opendsa-everything-web greedy-algorithms
kg_deps:
  def:data-structures-algorithms-greedy-algorithms: []
  thm:data-structures-algorithms-greedy-algorithms-test:
    - def:data-structures-algorithms-greedy-algorithms
exports:
  - def:data-structures-algorithms-greedy-algorithms
  - thm:data-structures-algorithms-greedy-algorithms-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Greedy Algorithms

### Teaching Target

This chapter corrects the old source-map drift: Open Guide chapter 10 is dynamic
programming, so greedy alignment now uses the Summa repo-derived spine, OpenDSA
greedy/module boundaries, and Open Guide graph/hard-problem chapters where
greedy or heuristic choices appear.

Load-bearing ideas:

- local choice
- exchange proof
- staying-ahead proof
- cut/property-style reasoning
- counterexample discipline
- interval scheduling
- Huffman-style merging
- greedy versus heuristic

### Definitions And Contracts

> [!def] Greedy Algorithms Core Idea {#def:data-structures-algorithms-greedy-algorithms}
> A greedy algorithm commits to a locally best-looking choice and never revises it; it is correct only when a proof shows that such choices can be part of an optimum.

Greedy design is proof-sensitive. The local rule must be paired with a global
argument. Common proof shapes are exchange arguments, staying-ahead arguments,
and cut/property arguments in graph algorithms. Without such a proof, a greedy
rule is only a heuristic, even if it performs well on many inputs.

### Pseudocode

```text
activity_selection(intervals):
    sort intervals by finish time
    chosen = []
    current_finish = -infinity
    for interval in intervals:
        if interval.start >= current_finish:
            chosen.append(interval)
            current_finish = interval.finish
    return chosen

huffman(weights):
    put all weights in a min-priority queue
    while more than one tree remains:
        a = extract_min(); b = extract_min()
        insert tree with weight a.weight + b.weight
    return remaining tree
```

### Worked Trace

Intervals `A(0,6)`, `B(1,2)`, `C(2,4)`, `D(4,7)`. Earliest finish picks `B`,
then `C`, then `D`, giving 3 compatible intervals. Earliest start picks `A` and
gets only 1, so "take the first starting job" is a bad greedy rule.

For Huffman-style merging with weights `2,3,7,8`, merge `2+3=5`, then
`5+7=12`, then `8+12=20`. The smallest weights get merged deepest because
placing cheaper items deeper minimizes weighted path length.

### Correctness And Cost

> [!thm] Greedy Algorithms Use Test {#thm:data-structures-algorithms-greedy-algorithms-test}
> A greedy solution is complete only when it states the local rule, proves the rule can be made part of an optimum, and gives a counterexample boundary for nearby false rules.
> [!proof]
> For interval scheduling, compare the greedy first interval `G` with the first interval `O` in an optimal schedule. Since `G` finishes no later than `O`, replacing `O` by `G` preserves compatibility with every later interval. Repeating this exchange turns an optimum into one that begins with the greedy choices.

Activity selection costs `O(n log n)` for sorting and `O(n)` for the scan.
Huffman merging costs `O(n log n)` with a heap because it performs `n-1`
extract/insert rounds. Greedy shortest-path behavior inside Dijkstra is valid
only under nonnegative edge weights; that precondition is part of the proof.

### Failure Diagnostics

A greedy algorithm without proof is a heuristic. Coin change shows the risk:
denominations 1, 3, 4 and amount 6 make largest-first choose `4+1+1`, while
optimum is `3+3`. The repair is not "never use greedy"; it is "prove this
greedy rule or switch to DP/search." A source map that cites DP material as the
primary greedy source is also a diagnostic failure; greedy and DP are adjacent
but distinct proof patterns.

### Worked Examples

#### Worked Example 1: Interval proof check

**Problem.** Choose from `(0,3),(1,2),(2,4),(3,5)` by earliest finish.

**Solution.** Pick `(1,2)`, then `(2,4)`. The first greedy interval finishes no
later than `(0,3)`, so it leaves at least as much room for later compatible
intervals.

#### Worked Example 2: Huffman merge queue

**Problem.** Run Huffman merging on weights `4,5,6,9`.

**Solution.** Merge `4+5=9`, then the queue has `6,9,9`; merge `6+9=15`; then
merge `9+15=24`. Each step uses the two smallest current weights.

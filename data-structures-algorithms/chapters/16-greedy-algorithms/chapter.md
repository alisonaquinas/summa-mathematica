---
title: Greedy Algorithms
status: tested
sources:
  - open-guide-dsa-pdf ch.10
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

This remediated chapter teaches from the DSA source spine: [cite: open-guide-dsa-pdf], [cite: opendsa-everything-web].

Load-bearing ideas:

- local choice
- exchange proof
- staying ahead
- counterexample
- interval scheduling
- Huffman-style merging

### Definitions And Contracts

> [!def] Greedy Algorithms Core Idea {#def:data-structures-algorithms-greedy-algorithms}
> A greedy algorithm commits to a locally best-looking choice and never revises it; it is correct only when a proof shows that such choices can be part of an optimum.

Greedy design is proof-sensitive. For interval scheduling, choose the compatible interval with earliest finish time. The proof exchanges the first interval of an optimum for the greedy one because it finishes no later and leaves later intervals feasible.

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
```

### Worked Trace

Intervals `A(0,6)`, `B(1,2)`, `C(2,4)`, `D(4,7)`. Earliest finish picks `B`, then `C`, then `D`, giving 3 intervals. Earliest start picks `A` and gets only 1.

### Correctness And Cost

> [!thm] Greedy Algorithms Use Test {#thm:data-structures-algorithms-greedy-algorithms-test}
> A solution is complete only when it states the contract, traces the construction, gives a correctness reason, and derives the relevant cost.
> [!proof]
> The contract fixes the required output. The invariant, recurrence, exchange step, or representation rule explains why the construction returns that output. The cost follows from the operations actually performed.

Exchange proof: compare greedy first interval `G` with the first interval `O` in an optimal schedule. Since `G` finishes no later than `O`, replacing `O` by `G` preserves all later compatibility. Repeat inductively.

### Failure Diagnostics

A greedy algorithm without proof is a heuristic. Coin change shows the risk: denominations 1,3,4 and amount 6 make largest-first choose 4+1+1, while optimum is 3+3.

### Worked Examples

#### Worked Example 1: Interval trace

**Problem.** Choose from `(0,3),(1,2),(2,4),(3,5)` by earliest finish.

**Solution.** Pick `(1,2)`, then `(2,4)`; skip intervals incompatible with current finish.

#### Worked Example 2: Coin counterexample

**Problem.** Use greedy coins 1,3,4 for amount 6.

**Solution.** Greedy gives 4+1+1; optimum is 3+3.

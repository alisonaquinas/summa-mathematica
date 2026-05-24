---
title: Algorithmic Thinking
status: tested
sources:
  - data-structures-algorithms-repo-derived scope
  - open-guide-dsa-pdf ch.1
  - ods-python-pdf ch.1
  - opendsa-everything-web algorithm-analysis
kg_deps:
  def:data-structures-algorithms-algorithmic-thinking: []
  thm:data-structures-algorithms-algorithmic-thinking-test:
    - def:data-structures-algorithms-algorithmic-thinking
exports:
  - def:data-structures-algorithms-algorithmic-thinking
  - thm:data-structures-algorithms-algorithmic-thinking-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Algorithmic Thinking

### Teaching Target

This remediated chapter teaches from the DSA source spine rather than the former scaffold: [cite: open-guide-dsa-pdf], [cite: ods-python-pdf], [cite: opendsa-everything-web].

Load-bearing ideas:

- algorithm contracts
- loop invariants
- pseudocode traces
- cost models
- edge-case tests

### Definitions And Contracts

> [!def] Algorithmic Thinking Core Idea {#def:data-structures-algorithms-algorithmic-thinking}
> An algorithm is a finite, unambiguous procedure that maps every input satisfying its precondition to an output satisfying its postcondition.

For `max_index(A)`, require `len(A) > 0`; return an index `best` whose value is at least every `A[j]`. Correctness is about this postcondition. Complexity is about the primitive operations used. Representation asks what operations the data layout makes cheap.

### Pseudocode

```text
max_index(A):
    require len(A) > 0
    best = 0
    for i = 1 to len(A)-1:
        if A[i] > A[best]:
            best = i
    return best
```

### Worked Trace

On `[4,9,2,9,7]`, start `best=0`. At index 1 update to 1. At index 2 keep 1. At index 3 the value ties, so strict comparison keeps the first maximum. At index 4 keep 1. Output index 1.

### Correctness And Cost

> [!thm] Algorithmic Thinking Use Test {#thm:data-structures-algorithms-algorithmic-thinking-test}
> A solution is complete only when it states the contract, traces the construction, gives a correctness reason, and derives the relevant cost.
> [!proof]
> The contract fixes the required output. The invariant, recurrence, exchange step, or representation rule explains why the construction returns that output. The cost follows from the operations actually performed.

Invariant: after scanning positions `0..i`, `best` indexes a maximum in that prefix. Initialization holds for the first item. Each comparison either installs a larger value or preserves the old maximum. The loop scans once, so time is `O(n)` and extra space is `O(1)`.

### Failure Diagnostics

Returning the maximum value instead of its index violates the contract. Ignoring empty input hides an invalid array access. Good tests include empty input, one item, duplicate maxima, negative values, and maximum at the end.

### Worked Examples

#### Worked Example 1: Invariant trace

**Problem.** Trace `max_index` on `[3,1,6,6,2]`.

**Solution.** The `best` values are 0,0,2,2,2; output is index 2.

#### Worked Example 2: Counterexample

**Problem.** Test the claim that `best` is always the final index scanned on `[8,5,4]`.

**Solution.** The final scanned index is 2, but the correct maximum index is 0, so the claim is false.

---
title: Stacks And Queues
status: tested
sources:
  - data-structures-algorithms-repo-derived §4
  - ods-python-pdf ch.1
  - ods-python-pdf ch.2
  - open-guide-dsa-pdf ch.6
  - opendsa-everything-web linear-structures
kg_deps:
  def:data-structures-algorithms-stacks-and-queues: []
  thm:data-structures-algorithms-stacks-and-queues-test:
    - def:data-structures-algorithms-stacks-and-queues
exports:
  - def:data-structures-algorithms-stacks-and-queues
  - thm:data-structures-algorithms-stacks-and-queues-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Stacks And Queues

### Teaching Target

This remediated chapter teaches from the DSA source spine: [cite: ods-python-pdf], [cite: ods-python-pdf], [cite: open-guide-dsa-pdf], [cite: opendsa-everything-web].

Load-bearing ideas:

- stack ADT
- queue ADT
- deque ADT
- underflow
- backing storage
- DFS and BFS support

### Definitions And Contracts

> [!def] Stacks And Queues Core Idea {#def:data-structures-algorithms-stacks-and-queues}
> A stack exposes last-in-first-out operations; a queue exposes first-in-first-out operations; a deque permits insertion and removal at both ends.

ADTs are contracts, not storage layouts. A stack needs `push`, `pop`, and `top`. A queue needs `enqueue`, `dequeue`, and `front`. A deque needs front and back insertion/removal. Empty removal is underflow unless the interface returns an option value.

### Pseudocode

```text
queue_enqueue(x):
    if n == capacity: resize(2*capacity)
    A[(head+n) mod capacity] = x
    n = n + 1

queue_dequeue():
    require n > 0
    x = A[head]
    head = (head + 1) mod capacity
    n = n - 1
    return x
```

### Worked Trace

For a stack, `push A`, `push B`, `pop`, `push C`, `pop` returns `B` then `C`. For a queue, `enqueue A`, `enqueue B`, `dequeue`, `enqueue C`, `dequeue` returns `A` then `B`.

### Correctness And Cost

> [!thm] Stacks And Queues Use Test {#thm:data-structures-algorithms-stacks-and-queues-test}
> A solution is complete only when it states the contract, traces the construction, gives a correctness reason, and derives the relevant cost.
> [!proof]
> The contract fixes the required output. The invariant, recurrence, exchange step, or representation rule explains why the construction returns that output. The cost follows from the operations actually performed.

Array-backed stacks give amortized `O(1)` push and `O(1)` pop at the end. Circular-array queues avoid shifting and give amortized `O(1)` enqueue/dequeue. Linked versions trade array resizing for pointer overhead.

### Failure Diagnostics

A stack is wrong for first-come-first-served fairness; a queue is wrong for undo. Index bugs appear when empty and full states are confused or front/back arithmetic omits modulo.

### Worked Examples

#### Worked Example 1: ADT trace

**Problem.** Trace stack and queue outputs for `add 1, add 2, remove, add 3, remove`.

**Solution.** Stack outputs 2 then 3. Queue outputs 1 then 2.

#### Worked Example 2: Application choice

**Problem.** Choose ADTs for browser back, printer jobs, and BFS frontier.

**Solution.** Browser back uses a stack. Printer jobs and BFS frontier use queues.

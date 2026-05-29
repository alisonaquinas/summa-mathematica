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

Question: which end of the sequence is allowed to move, and what storage keeps
that promise without accidental shifting?

Stacks, queues, and deques are ADTs. The interface specifies observable
behavior; the implementation chooses an array, circular array, linked nodes, or
two-array layout. Correctness means removals happen from the promised end and
underflow/full conditions are explicit.

### Definitions And Contracts

> [!def] Stacks And Queues Core Idea {#def:data-structures-algorithms-stacks-and-queues}
> A stack exposes last-in-first-out operations; a queue exposes first-in-first-out operations; a deque permits insertion and removal at both ends.

> [!def] Circular Array Queue {#def:04-circular-array-queue}
> A circular-array queue stores the logical front at `head` and the logical back at `(head+n) mod capacity`.

> [!def] Linked Backing Store {#def:04-linked-backing-store}
> A linked implementation stores nodes and references instead of contiguous array slots, trading resize copies for pointer overhead.

### Implementation Table

| ADT | main operations | array-backed issue | linked-backed issue | typical use |
|---|---|---|---|---|
| stack | `push`, `pop`, `top` | resize when full | one pointer update per push/pop | undo, DFS recursion simulation |
| queue | `enqueue`, `dequeue`, `front` | wraparound and full/empty distinction | maintain both head and tail | BFS, service order |
| deque | front/back add/remove | both ends wrap and resize | update previous/next links | sliding windows, schedulers |
| bounded buffer | enqueue/dequeue with capacity | must define full behavior | fixed node pool or blocking policy | producer-consumer queues |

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

Linked queue operations use two references:

```text
linked_enqueue(x):
    node = Node(x)
    if tail is null: head = tail = node
    else:
        tail.next = node
        tail = node

linked_dequeue():
    require head is not null
    x = head.value
    head = head.next
    if head is null: tail = null
    return x
```

### Worked Trace

Circular queue with capacity 5, `head=3`, `n=3`, contents at slots
`3:A,4:B,0:C`. Enqueue `D` writes slot `(3+3) mod 5 = 1`. Dequeue returns
`A`, then sets `head=4`, `n=3`. The logical order is now `B,C,D`, even though
the physical slots are `4,0,1`.

For a stack, `push A`, `push B`, `pop`, `push C`, `pop` returns `B` then `C`.
For a queue, `enqueue A`, `enqueue B`, `dequeue`, `enqueue C`, `dequeue`
returns `A` then `B`. The same operation words cannot be reused unless the ADT
contract is named.

### Correctness And Cost

> [!thm] Stacks And Queues Use Test {#thm:data-structures-algorithms-stacks-and-queues-test}
> A linear-structure implementation is correct only when each operation preserves the ADT order invariant and handles empty/full states explicitly.
> [!proof]
> A stack invariant says the next removal is the last unmatched insertion. A queue invariant says logical order starts at `head` and continues for `n` wrapped slots. A linked queue invariant says `head` reaches nodes in FIFO order and `tail` names the final node. Each operation changes only the required end, so the next visible removal matches the contract.

> [!thm] Queue Wraparound Bound {#thm:04-queue-wraparound-bound}
> A circular-array queue performs enqueue and dequeue in `O(1)` time apart from resizing.
> [!proof]
> The target index is computed by one modular arithmetic expression, and dequeue advances `head` once. No live item shifts during ordinary operations. If resizing doubles capacity, the same aggregate argument used for dynamic arrays gives amortized `O(1)` enqueue.

### Failure Diagnostics

- `head == tail` is ambiguous if the implementation does not also store size or
  reserve one unused slot.
- A linked queue that forgets to clear `tail` after removing the last node
  leaves a stale reference.
- A deque implemented by shifting all items on `add_front` has linear worst-case
  front insertion, not deque-quality performance.
- DFS needs stack-like frontier behavior; BFS needs queue-like layer behavior.

### Worked Examples

#### Worked Example 1: Bounded-buffer full policy

**Problem.** A queue of capacity 3 already holds `A,B,C`. A producer adds `D`.
What must the interface say?

**Solution.** It must choose a policy: reject with overflow, block until space
exists, or overwrite by design. Silent insertion loses FIFO meaning because four
logical items cannot fit in three slots.

#### Worked Example 2: Deque for sliding windows

**Problem.** Why does a monotone deque fit sliding-window maximum?

**Solution.** Expired indices leave at the front. New candidates enter at the
back after smaller candidates are removed. Both ends must be efficient; a stack
or one-ended queue cannot express both actions cleanly.

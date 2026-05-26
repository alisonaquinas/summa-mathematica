---
title: Hash Tables
status: tested
sources:
  - data-structures-algorithms-repo-derived §5
  - ods-python-pdf ch.5
  - open-guide-dsa-pdf ch.7
  - opendsa-everything-web hashing
  - knuth-taocp-vol3-sorting-and-searching ch.6
kg_deps:
  def:data-structures-algorithms-hash-tables: []
  thm:data-structures-algorithms-hash-tables-test:
    - def:data-structures-algorithms-hash-tables
exports:
  - def:data-structures-algorithms-hash-tables
  - thm:data-structures-algorithms-hash-tables-test
---

<!-- markdownlint-disable MD028 MD029 -->

## Hash Tables

### Teaching Target

This remediated chapter teaches from the DSA source spine: [cite: ods-python-pdf], [cite: open-guide-dsa-pdf], [cite: opendsa-everything-web], [cite: knuth-taocp-vol3-sorting-and-searching].

Load-bearing ideas:

- dictionary ADT
- hash function
- chaining
- open addressing
- load factor
- tombstones

### Definitions And Contracts

> [!def] Hash Tables Core Idea {#def:data-structures-algorithms-hash-tables}
> A hash table implements a dictionary by mapping each key through a hash function to one or more candidate table locations.

The dictionary contract is `put(k,v)`, `get(k)`, and `remove(k)`. A hash code is compressed to a bucket such as `h(k) mod m`. Collisions are inevitable, so the table must use chaining, probing, or another explicit collision policy.

### Pseudocode

```text
chained_put(k, v):
    b = h(k) mod m
    for pair in table[b]:
        if pair.key == k:
            pair.value = v; return
    table[b].append((k,v))
    n = n + 1
    if n/m > 0.75: resize()
```

### Worked Trace

With `m=5` and `h(k)=k`, keys 12,7,17 all map to bucket 2. Chaining stores a list in bucket 2. Linear probing stores 12 at slot 2, 7 at 3, and 17 at 4 after probing.

### Correctness And Cost

> [!thm] Hash Tables Use Test {#thm:data-structures-algorithms-hash-tables-test}
> A solution is complete only when it states the contract, traces the construction, gives a correctness reason, and derives the relevant cost.
> [!proof]
> The contract fixes the required output. The invariant, recurrence, exchange step, or representation rule explains why the construction returns that output. The cost follows from the operations actually performed.

With good hashing and bounded load factor, expected search/insert/delete are `O(1)`; worst case is `O(n)` under heavy collision. Open addressing deletion uses tombstones or cluster repair. Trees fit ordered and range queries better than hash tables.

### Failure Diagnostics

A hash function using only the first character clusters common prefixes. Never resizing makes probes long. Clearing a deleted probe slot can make later keys unreachable.

### Worked Examples

#### Worked Example 1: Chaining trace

**Problem.** Use `m=4`, `h(k)=k`; insert 5,9,2.

**Solution.** 5 and 9 map to bucket 1; 2 maps to bucket 2.

#### Worked Example 2: Probe trace

**Problem.** Linear-probe keys 6,10,14 into table size 4.

**Solution.** All hash to 2; they occupy 2,3,0 in wraparound order.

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

Question: when may a dictionary ignore order and still promise fast lookup?

Hash tables turn keys into candidate locations. The promise is conditional:
hash codes must spread the keys, collision handling must preserve search
routes, and resizing must keep load factor bounded.

### Definitions And Contracts

> [!def] Hash Tables Core Idea {#def:data-structures-algorithms-hash-tables}
> A hash table implements a dictionary by mapping each key through a hash function to one or more candidate table locations.

> [!def] Load Factor {#def:05-load-factor}
> Load factor is `n/m`, the number of live dictionary entries divided by the number of table slots or buckets.

> [!def] Tombstone {#def:05-tombstone}
> A tombstone marks a deleted open-addressing slot so search does not stop before later keys in the same probe chain.

### Hash-Code Construction

A hash table should hash the whole key, not one convenient fragment. For a pair
`(course, section)`, a simple clean-room polynomial combiner is:

```text
hash_pair(a, b):
    h = 1469598103934665603
    for byte in bytes(a): h = mix(h, byte)
    h = mix(h, separator)
    for byte in bytes(b): h = mix(h, byte)
    return h
```

The exact mixing function is implementation-specific, but the design rule is
stable: equal keys must produce equal hash codes, and nearby-looking keys should
not be forced into the same bucket by ignoring fields.

### Collision Table

| policy | insertion idea | deletion issue | good fit |
|---|---|---|---|
| chaining | store a small list per bucket | remove from the bucket list | many deletes, simple resizing |
| linear probing | scan consecutive slots | tombstones or cluster repair required | compact memory and cache locality |
| quadratic/double probing | use wider probe pattern | search must replay same probe rule | reducing primary clustering |

### Pseudocode

```text
linear_get(k):
    i = h(k) mod m
    while table[i] is not EMPTY:
        if table[i] is LIVE and table[i].key == k:
            return table[i].value
        i = (i + 1) mod m
    return missing
```

### Worked Traces

With `m=5` and `h(k)=k`, keys `12,7,17` all map to bucket 2. Chaining stores a
three-item bucket at index 2. Linear probing stores `12` at slot 2, `7` at 3,
and `17` at 4.

Deletion trace: table size 7 contains key `10` at slot 3 and key `17` at slot
4 because both hash to 3. Deleting `10` must leave a tombstone at slot 3. If
slot 3 becomes empty, search for `17` starts at 3, sees empty, and wrongly
reports missing.

Resize trace: if table size 4 holds keys `5,9,13`, load is `0.75`. Inserting
`17` would make load `1.0`. Grow to size 8 and reinsert live keys by their new
bucket numbers; do not copy old positions blindly, because `k mod 4` and
`k mod 8` differ.

### Correctness And Cost

> [!thm] Hash Tables Use Test {#thm:data-structures-algorithms-hash-tables-test}
> A hash-table claim is complete only when it states the dictionary contract, hash/compression rule, collision policy, deletion policy, resizing trigger, and expected/worst-case cost.
> [!proof]
> The dictionary contract fixes observable behavior. The hash and compression rules identify candidate locations. The collision and deletion policies preserve search reachability. The resizing trigger maintains bounded load. Expected `O(1)` cost follows only under good spread and bounded load; worst-case collision remains `O(n)`.

> [!thm] Tombstone Search Preservation {#thm:05-tombstone-search-preservation}
> In linear probing, replacing a deleted occupied slot by `EMPTY` can break future search.
> [!proof]
> Search stops at the first `EMPTY` slot because no later key in that probe sequence could have crossed it during insertion. If deletion creates a false empty slot inside an existing cluster, that stopping rule becomes false. A tombstone keeps the route open while still allowing the slot to be reused.

### Failure Diagnostics

- Hashing only the first character clusters names such as `smith`, `stone`, and
  `santos`.
- Clearing open-addressing deletions makes later keys unreachable.
- Ordered operations such as predecessor, successor, and range scan do not
  follow from dictionary hashing.
- Adversarial keys can force worst-case behavior unless the implementation uses
  a stronger hash policy or fallback structure.

### Worked Examples

#### Worked Example 1: Compound key

**Problem.** Why is `hash(last_name)` insufficient for student records keyed by
`(last_name, id)`?

**Solution.** It treats many distinct records as if only their last name
matters. The dictionary equality rule uses both fields, so the hash code should
mix both fields before compression.

#### Worked Example 2: Probe repair

**Problem.** Table size 5 has `10` at slot 0, `15` at slot 1, and `20` at slot
2. Delete `15`. What happens when searching for `20`?

**Solution.** If slot 1 is cleared, search for `20` stops early after slot 0
and slot 1. With a tombstone at slot 1, search continues to slot 2 and succeeds.

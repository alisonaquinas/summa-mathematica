---
title: Matching
status: tested
sources:
  - graph-theory-combinatorics-repo-derived §6
kg_deps:
  def:graph-theory-combinatorics-matching: []
  thm:graph-theory-combinatorics-matching-test:
    - def:graph-theory-combinatorics-matching
  thm:graph-theory-combinatorics-matching-method:
    - def:graph-theory-combinatorics-matching
exports:
  - def:graph-theory-combinatorics-matching
  - thm:graph-theory-combinatorics-matching-test
  - thm:graph-theory-combinatorics-matching-method
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

When can vertices be paired without conflict, and how do obstructions prove failure?

## Objections

1. A large matching can be mistaken for a maximum matching.
2. Hall's condition can be checked only on singleton neighborhoods.
3. Augmenting paths can look like an algorithmic detail rather than a proof certificate.

## On The Contrary

A reliable solution begins by naming the object, the hypotheses, and the certificate the final line must provide.

## Main Answer

> [!def] Matching Core Definition {#def:graph-theory-combinatorics-matching}
> A matching is a set of pairwise disjoint edges; in a bipartite graph with left side X, a matching saturates X if every vertex of X is incident to one matching edge.

> [!thm] Matching Main Theorem {#thm:graph-theory-combinatorics-matching-test}
> Hall's theorem: a bipartite graph has a matching saturating X if and only if `|N(S)|>=|S|` for every subset `S` of X.
> [!proof]
> If a matching saturates X, the matched neighbors of S are distinct members of `N(S)`, so Hall's inequalities are necessary. For sufficiency, start with a maximum matching. If some x in X is unmatched, follow alternating paths from x. If no augmenting path reaches an unmatched right vertex, the reached left vertices S have all their neighbors among fewer reached right vertices, contradicting Hall. Hence an augmenting path exists unless X is saturated.

> [!thm] Matching Method Check {#thm:graph-theory-combinatorics-matching-method}
> A method is valid only when its output certificate proves the requested direction.
> [!proof]
> The final certificate must imply the claim. A construction, obstruction, equality, upper bound, lower bound, or existence proof has a specific logical direction; using the wrong type leaves a gap.

Load-bearing ideas:

- Maximal means no edge can be added; maximum means largest possible.
- Alternating paths switch between nonmatching and matching edges.
- An augmenting path starts and ends unmatched and increases matching size by one.
- Hall obstructions are subset obstructions, not just local degree failures.
- Bipartite matching can be reduced to max flow.

Teaching development:

The core workflow is certificate-driven: either display a matching of target size, or display a subset S with too few neighbors. Both are short, checkable certificates.

In an alternating path, flipping edge status preserves the matching property because every internal vertex loses one matched edge and gains one matched edge. Endpoints gain matched edges.

Konig's theorem, stated at boundary level here, says maximum bipartite matching size equals minimum vertex-cover size. It explains the dual certificate behind many matching computations.

A structural picture for the workflow:

```mermaid
graph LR
  x1((x1)) --- y1((y1))
  x1 --- y2((y2))
  x2((x2)) --- y2
  x3((x3)) --- y2
  x3 --- y3((y3))
```

Worked examples:

> [!example] Does `x1:{y1,y2}`, `x2:{y2,y3}`, `x3:{y1,y3}` satisfy Hall? {#ex:06-matching-matching-hall-success}
> **Problem.** Does `x1:{y1,y2}`, `x2:{y2,y3}`, `x3:{y1,y3}` satisfy Hall?
>
> **Setup.** Check singletons, pairs, and all three left vertices.
>
> **Answer.** Yes; a saturating matching exists.
>
> **Check.** For example match `x1-y2`, `x2-y3`, `x3-y1`.

> [!example] If `x1,x2,x3` all have neighborhood `{y1,y2}`, can X be saturated? {#ex:06-matching-matching-hall-obstruction}
> **Problem.** If `x1,x2,x3` all have neighborhood `{y1,y2}`, can X be saturated?
>
> **Setup.** Take `S={x1,x2,x3}`.
>
> **Answer.** No, since `|N(S)|=2<3`.
>
> **Check.** This is a Hall obstruction certificate.

> [!example] In path `u1-v1-u2-v2-u3-v3`, with matching `u2v1,u3v2`, find an augmenting path. {#ex:06-matching-matching-augmenting}
> **Problem.** In path `u1-v1-u2-v2-u3-v3`, with matching `u2v1,u3v2`, find an augmenting path.
>
> **Setup.** The path `u1-v1-u2-v2-u3-v3` alternates unmatched, matched, unmatched, matched, unmatched.
>
> **Answer.** Flip along it to get three matched edges.
>
> **Check.** Matching size increases by one.

> [!example] Why is matching `{middle edge}` in `P_4` maximal but not maximum? {#ex:06-matching-matching-maximal}
> **Problem.** Why is matching `{middle edge}` in `P_4` maximal but not maximum?
>
> **Setup.** No disjoint edge can be added, but the two endpoint edges form a larger matching.
>
> **Answer.** Maximal need not be maximum.
>
> **Check.** This separates local blockage from optimality.

## Teaching Audit Deepening

The 2026-05-28 teaching audit asked this chapter to move beyond primer coverage. The examples below add one proof certificate and one procedural workflow with the checks a student must learn to perform.

> [!example] Hall obstruction {#ex:06-matching-audit-proof}
> **Problem.** Show that |N(S)|<|S| prevents a matching saturating S.
>
> **Setup.** A matching must send vertices of S to distinct neighbors.
>
> **Steps.**
> 1. Assume a saturating matching exists.
> 2. Restrict it to S.
> 3. Its distinct right endpoints lie in N(S), forcing |N(S)|>=|S|.
>
> **Answer.** The inequality contradiction proves impossibility.
> **Check.** This proves necessity, not sufficiency.

> [!example] Augmenting-path flip {#ex:06-matching-audit-procedure}
> **Problem.** Update matching {a1-b1,a2-b2} along path a3-b2-a2-b3.
>
> **Setup.** Flip matched and unmatched edges on the alternating path.
>
> **Steps.**
> 1. Remove the matched path edge a2-b2.
> 2. Add a3-b2 and a2-b3.
> 3. Keep edges off the path.
>
> **Answer.** The new matching has size 3.
> **Check.** No vertex is used twice.

## Working Method

1. Classify the object and the requested certificate.
1. State the hypotheses before using a theorem or formula.
1. Compute or construct with labels, order, and boundary cases visible.
1. Verify that the certificate proves the requested direction.
1. Test a small case or known obstruction.

## Common Failure Mode

The recurring failure is a type mismatch: a computation is correct, but it proves a different claim. Repair it by naming the certificate type before the final line.

## Replies

Formula lists are secondary to object models. Theorem names are useful only with hypotheses. Boundary cases are part of the proof, because they expose hidden assumptions.

---
title: Counting Principles
status: tested
sources:
  - graph-theory-combinatorics-repo-derived §1
kg_deps:
  def:graph-theory-combinatorics-counting-principles: []
  thm:graph-theory-combinatorics-counting-principles-test:
    - def:graph-theory-combinatorics-counting-principles
  thm:graph-theory-combinatorics-counting-principles-method:
    - def:graph-theory-combinatorics-counting-principles
exports:
  - def:graph-theory-combinatorics-counting-principles
  - thm:graph-theory-combinatorics-counting-principles-test
  - thm:graph-theory-combinatorics-counting-principles-method
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do we count finite objects without counting some twice or missing some?

## Objections

1. A formula list seems faster than modeling the object.
2. Order and repetition look like cosmetic wording.
3. Inclusion-exclusion feels optional when complements are available.

## On The Contrary

A reliable solution begins by naming the object, the hypotheses, and the certificate the final line must provide.

## Main Answer

> [!def] Counting Principles Core Definition {#def:graph-theory-combinatorics-counting-principles}
> A counting model specifies the objects, the choices that construct them, and the equivalence rule for when two constructions produce the same object.

> [!thm] Counting Principles Main Theorem {#thm:graph-theory-combinatorics-counting-principles-test}
> If a finite construction first chooses one of disjoint cases and then makes independent ordered choices inside each case, the total is the sum over cases of the products of available choices.
> [!proof]
> Send each finished object to its first case label. Disjointness makes the labels partition the object set. Inside a fixed case, the product rule counts tuples of choices because each partial choice has the stated number of continuations. Summing over cases counts every object exactly once.

> [!thm] Counting Principles Method Check {#thm:graph-theory-combinatorics-counting-principles-method}
> A method is valid only when its output certificate proves the requested direction.
> [!proof]
> The final certificate must imply the claim. A construction, obstruction, equality, upper bound, lower bound, or existence proof has a specific logical direction; using the wrong type leaves a gap.

Load-bearing ideas:

- Separate labelled sequences from unlabelled subsets before using a formula.
- Use a bijection when a direct count is awkward but a different set has known size.
- Use double counting when one set of incidences has two natural projections.
- Use inclusion-exclusion when forbidden properties overlap.
- Convert lower bounds in stars-and-bars before placing bars.

Teaching development:

The product rule counts histories, not outcomes. It applies directly to passwords, ordered samples, and stepwise constructions where two different histories cannot end at the same object unless the model deliberately identifies them.

The sum rule requires disjoint cases. If two cases overlap, first split them, count a complement, or use inclusion-exclusion. For two properties A and B, `|A union B|=|A|+|B|-|A intersect B|`; the subtraction repairs the double count.

Double counting changes the question from objects to incidences. To prove `k binomial(n,k)=n binomial(n-1,k-1)`, count pairs `(S,x)` with `|S|=k` and `x in S`: choose `S` then `x`, or choose `x` then the other `k-1` members.

Worked examples:

> [!example] Count length-4 strings on `{a,b,c,d,e}` with exactly three distinct symbols. {#ex:01-counting-principles-counting-principles-cases}
> **Problem.** Count length-4 strings on `{a,b,c,d,e}` with exactly three distinct symbols.
>
> **Setup.** Choose the repeated symbol, choose its two positions, then order the two singleton symbols.
>
> **Answer.** There are `5 * binomial(4,2) * 4 * 3 = 360` strings.
>
> **Check.** Each string has a unique repeated symbol, so no double count.

> [!example] How many positive triples solve `x+y+z=12`? {#ex:01-counting-principles-counting-principles-stars-bars}
> **Problem.** How many positive triples solve `x+y+z=12`?
>
> **Setup.** Write `x=x'+1`, `y=y'+1`, `z=z'+1`; then `x'+y'+z'=9`.
>
> **Answer.** The count is `binomial(11,2)=55`.
>
> **Check.** Positive variables were converted before stars-and-bars.

> [!example] Prove `sum_{i=0}^n binomial(n,i)=2^n`. {#ex:01-counting-principles-counting-principles-proof}
> **Problem.** Prove `sum_{i=0}^n binomial(n,i)=2^n`.
>
> **Setup.** Count subsets of an n-set by size, and also by choosing in/out for each element.
>
> **Answer.** Both counts enumerate the same power set.
>
> **Check.** This is a bijective/double-counting proof, not algebra alone.

> [!example] Count subsets of `{1,...,8}` containing 1 or 2 but not both 7 and 8. {#ex:01-counting-principles-counting-principles-sieve}
> **Problem.** Count subsets of `{1,...,8}` containing 1 or 2 but not both 7 and 8.
>
> **Setup.** Start with subsets containing 1 or 2, then subtract those also containing 7 and 8.
>
> **Answer.** `2^8-2^6 - (2^6-2^4)=144`.
>
> **Check.** The forbidden condition is handled by a second inclusion-exclusion step.

## Teaching Audit Deepening

The 2026-05-28 teaching audit asked this chapter to move beyond primer coverage. The examples below add one proof certificate and one procedural workflow with the checks a student must learn to perform.

> [!example] Three-set inclusion-exclusion {#ex:01-counting-principles-audit-proof}
> **Problem.** Prove the three-property sieve formula for finite sets A, B, and C.
>
> **Setup.** Classify one element by how many of A, B, C contain it.
>
> **Steps.**
> 1. Elements in no set contribute 0.
> 2. Elements in one, two, or three sets contribute 1 after the alternating corrections.
> 3. Summing element weights counts the union exactly once.
>
> **Answer.** The union size is singleton totals minus pair intersections plus the triple intersection.
> **Check.** The r=2 and r=3 cases are the boundary checks.

> [!example] Restricted hand count {#ex:01-counting-principles-audit-procedure}
> **Problem.** Count hands with at least one ace and at most one king from ranks A through 8.
>
> **Setup.** Split by exact ace count and exact king count.
>
> **Steps.**
> 1. Choose the ace count first.
> 2. For each ace count, choose zero or one king.
> 3. Fill the rest from non-ace, non-king cards.
>
> **Answer.** A valid expression is a double sum over exact ace and king counts.
> **Check.** Exact-count cases are disjoint, so there is no double count.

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

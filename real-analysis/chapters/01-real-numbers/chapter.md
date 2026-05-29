---
title: Real Numbers
status: tested
sources:
- real-analysis-repo-derived §1
kg_deps:
  def:real-analysis-real-numbers: []
  def:real-analysis-real-numbers-supremum-test: []
  def:real-analysis-real-numbers-infimum-test: []
  def:real-analysis-real-numbers-density: []
  thm:real-analysis-real-numbers-archimedean-density:
  - def:real-analysis-real-numbers
  - def:real-analysis-real-numbers-supremum-test
  thm:real-analysis-real-numbers-nested-intervals:
  - def:real-analysis-real-numbers
  - def:real-analysis-real-numbers-supremum-test
  thm:real-analysis-real-numbers-monotone-completeness:
  - def:real-analysis-real-numbers
  - def:real-analysis-real-numbers-supremum-test
  thm:real-analysis-real-numbers-q-boundary:
  - def:real-analysis-real-numbers
  - def:real-analysis-real-numbers-supremum-test
exports:
- def:real-analysis-real-numbers
- def:real-analysis-real-numbers-supremum-test
- def:real-analysis-real-numbers-infimum-test
- def:real-analysis-real-numbers-density
- thm:real-analysis-real-numbers-archimedean-density
- thm:real-analysis-real-numbers-nested-intervals
- thm:real-analysis-real-numbers-monotone-completeness
- thm:real-analysis-real-numbers-q-boundary
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do order, algebra, and completeness make R usable for proofs?

## Topic-Specific Objections

1. A decimal approximation proves an upper-bound claim.
2. Completeness means every bounded set has a maximum.
3. Density is a picture rather than a quantified theorem.

## On The Contrary

A replacement-quality chapter must show the proof route, the hypothesis ledger, the worked method, and the boundary failure. A theorem name alone is not instruction.

## Main Answer

> [!def] Complete ordered field {#def:real-analysis-real-numbers}
> R is an ordered field in which every nonempty subset bounded above has a least upper bound.

> [!def] Supremum test {#def:real-analysis-real-numbers-supremum-test}
> s = sup A iff s is an upper bound and every number below s fails to be an upper bound.

> [!def] Infimum test {#def:real-analysis-real-numbers-infimum-test}
> i = inf A iff i is a lower bound and every number above i fails to be a lower bound.

> [!def] Density target {#def:real-analysis-real-numbers-density}
> A density proof converts a strict gap a < b into a constructed rational or irrational point between them.

### Completeness Is A Proof Tool

Completeness is not a slogan about decimals. It is the permission to replace a bounded nonempty set by a least upper bound and then attack that bound with epsilon perturbations. In real-analysis proofs the set is often built from partial information: endpoints allowed by an inequality, indices satisfying an estimate, or left endpoints of nested intervals.

### Supremum And Infimum Method

Every supremum proof has two halves. First prove the candidate bounds the set. Second prove any smaller number fails to bound it. The second half is usually where density, algebra, or an epsilon construction enters. Infimum arguments reverse the inequalities but keep the same structure.

### Archimedean Estimates

The Archimedean property turns qualitative smallness into a chosen integer. When a proof says choose n large enough, it is usually invoking this theorem. Density then follows by scaling a gap until it contains an integer and scaling back.

### Boundary Case

The rational numbers show why order and algebra alone are not enough. Q has dense order, but a bounded set can have a real least upper bound missing from Q. Any proof that uses a supremum must name R, not just an ordered field.

### Proof Ladders

> [!thm] Archimedean and density package {#thm:real-analysis-real-numbers-archimedean-density}
> For x > 0 some n has 1/n < x, and for a < b some rational q satisfies a < q < b.
> [!proof]
> 1. Assume the Archimedean assertion fails and make the set of integers bounded.
> 2. Use completeness to get a supremum for that integer set.
> 3. Shift the supremum by 1 to contradict least-upper-bound behavior.
> 4. For density, choose n with n(b-a) > 1, then choose an integer m between na and nb.

> [!thm] Nested interval principle {#thm:real-analysis-real-numbers-nested-intervals}
> Nested closed bounded intervals with lengths tending to 0 have exactly one common point.
> [!proof]
> 1. Take the supremum of the left endpoints.
> 2. Show it lies in every interval by comparing left and right endpoints.
> 3. If two points survived, their distance would be bounded by every interval length.
> 4. Since lengths tend to 0, the two points coincide.

> [!thm] Monotone completeness {#thm:real-analysis-real-numbers-monotone-completeness}
> Every bounded monotone real sequence converges to its supremum or infimum.
> [!proof]
> 1. For increasing sequences, let L be the supremum of the range.
> 2. Use the supremum test to find a term within epsilon of L.
> 3. Monotonicity keeps all later terms in the same epsilon window.
> 4. The decreasing case is the same argument applied to lower bounds.

> [!thm] Rational incompleteness boundary {#thm:real-analysis-real-numbers-q-boundary}
> Q is ordered and dense but not complete.
> [!proof]
> 1. Consider A = {q in Q : q > 0 and q^2 < 2}.
> 2. Show A is nonempty and bounded in Q.
> 3. Any rational candidate has square either below or above 2, and can be perturbed.
> 4. Thus the real supremum is sqrt(2), not a rational member of Q.

## Worked Examples

> [!example] Find sup and inf of A = {x in R : x > 0 and x^2 < 2}. {#ex:01-real-numbers-1}
> **Problem.** Find sup and inf of A = {x in R : x > 0 and x^2 < 2}.
> **Setup.** Use completeness, then perturb a supposed supremum.
> **Steps.**
> 1. A is nonempty because 1 is in A and bounded above by 2.
> 2. Let s = sup A.
> 3. If s^2 < 2, a small increase keeps the square below 2, contradicting upper-bound status.
> 4. If s^2 > 2, a small decrease is still an upper bound, contradicting leastness.
> **Answer.** sup A = sqrt(2) and inf A = 0.
> **Check.** The proof uses the supremum property, not decimal approximation.

> [!example] Prove a rational lies between 1.41 and sqrt(2). {#ex:01-real-numbers-2}
> **Problem.** Prove a rational lies between 1.41 and sqrt(2).
> **Setup.** First prove the gap is strict, then apply density.
> **Steps.**
> 1. Compute 1.41^2 = 1.9881 < 2.
> 2. Thus 1.41 < sqrt(2).
> 3. Rational density gives q in Q with 1.41 < q < sqrt(2).
> **Answer.** Such q exists.
> **Check.** Density applies only after strict inequality is known.

> [!example] Use nested intervals I_n = [1, 1 + 1/n] to locate the intersection. {#ex:01-real-numbers-3}
> **Problem.** Use nested intervals I_n = [1, 1 + 1/n] to locate the intersection.
> **Setup.** Lengths tend to 0 and intervals are nested.
> **Steps.**
> 1. Each I_{n+1} sits inside I_n.
> 2. The length is 1/n, which tends to 0.
> 3. Every common point must be at least 1 and at most 1 + 1/n for every n.
> 4. The epsilon test forces the point to equal 1.
> **Answer.** The intersection is {1}.
> **Check.** Closedness matters; (1, 1 + 1/n) has empty intersection.

> [!example] Show a bounded increasing sequence can be trapped near its limit. {#ex:01-real-numbers-4}
> **Problem.** Show a bounded increasing sequence can be trapped near its limit.
> **Setup.** Let L be the supremum of the range.
> **Steps.**
> 1. Given epsilon > 0, L - epsilon is not an upper bound.
> 2. Choose N with a_N > L - epsilon.
> 3. For n >= N, monotonicity gives L - epsilon < a_N <= a_n <= L.
> 4. Hence |a_n - L| < epsilon.
> **Answer.** a_n converges to L.
> **Check.** Completeness supplies L; monotonicity supplies the tail estimate.

## Theorem Selection And Boundary Checks

Before applying a theorem, record the object, domain, convergence mode, size bound, and target conclusion. Then remove one hypothesis and name the standard failure mode. If the failure mode matches the problem, the theorem has not been earned.

## Exercise Set

1. **routine.** Prove sup(0,1)=1 and inf(0,1)=0.
   **Solution.** Use endpoint bounds, then choose points between any proposed stricter bound and the endpoint.
2. **routine.** Show x >= 0 and x < epsilon for every epsilon > 0 imply x = 0.
   **Solution.** If x > 0, choose epsilon = x/2 and get a contradiction.
3. **medium.** Prove rational density between a < b using the Archimedean property.
   **Solution.** Choose n with n(b-a)>1, then choose an integer m with na < m < nb.
4. **medium.** Prove (0,1) has no maximum.
   **Solution.** If m is in (0,1), then (m+1)/2 is larger and still in (0,1).
5. **medium.** Find the infimum of {1/n : n in N}.
   **Solution.** 0 is a lower bound, and for any epsilon > 0 choose n > 1/epsilon.
6. **challenge.** Explain why the sqrt(2) supremum construction fails inside Q.
   **Solution.** The real supremum is irrational, so Q does not contain the least upper bound.
7. **challenge.** Derive monotone convergence for decreasing bounded sequences.
   **Solution.** Apply the increasing result to -a_n or use infimum directly.
8. **challenge.** Give a nested-interval counterexample when closedness is removed.
   **Solution.** The intervals (0,1/n) are nested with lengths tending to 0 but have empty intersection.

## Replies

Reply to objection 1: A decimal approximation proves an upper-bound claim. The correction is to use the exact definition, verify the load-bearing hypotheses, and test the standard boundary counterexample before drawing the conclusion.

Reply to objection 2: Completeness means every bounded set has a maximum. The correction is to use the exact definition, verify the load-bearing hypotheses, and test the standard boundary counterexample before drawing the conclusion.

Reply to objection 3: Density is a picture rather than a quantified theorem. The correction is to use the exact definition, verify the load-bearing hypotheses, and test the standard boundary counterexample before drawing the conclusion.

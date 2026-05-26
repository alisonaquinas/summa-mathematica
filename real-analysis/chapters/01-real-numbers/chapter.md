---
title: Real Numbers
status: tested
sources:
- real-analysis-repo-derived §1
kg_deps:
  def:real-analysis-real-numbers: []
  def:real-analysis-real-numbers-supremum-test: []
  thm:real-analysis-real-numbers-archimedean-density:
  - def:real-analysis-real-numbers
  thm:real-analysis-real-numbers-nested-intervals:
  - def:real-analysis-real-numbers
exports:
- def:real-analysis-real-numbers
- def:real-analysis-real-numbers-supremum-test
- thm:real-analysis-real-numbers-archimedean-density
- thm:real-analysis-real-numbers-nested-intervals
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do completeness and order turn algebraic real numbers into analysis tools?

## Topic-Specific Objections

1. A decimal approximation proves an upper-bound claim.
2. Completeness says a bounded set has a maximum.
3. Density is an intuition rather than a quantified theorem.

## On The Contrary

Definitions, theorem hypotheses, examples, and boundary cases must be kept visible; otherwise the chapter becomes a theorem-name index rather than a teaching chapter.

## Main Answer

> [!def] Complete ordered field {#def:real-analysis-real-numbers}
> R is an ordered field in which every nonempty subset bounded above has a least upper bound.

> [!def] Supremum test {#def:real-analysis-real-numbers-supremum-test}
> s=sup A iff s is an upper bound and for every epsilon>0 some a in A has s-epsilon<a<=s.

### Ordered field rules

Algebra and order let inequalities be rearranged, but completeness supplies least upper bounds for bounded nonempty sets.

### Supremum tests

To prove s=sup A, prove s is an upper bound and every number below s fails to be an upper bound.

### Archimedean and density tools

The Archimedean property chooses integers that make 1/n small and proves rationals lie between any a<b.

### Completeness boundaries

Q has the same order algebra but lacks some suprema, so proofs must mark exactly where R is used.

> [!thm] Archimedean and density package {#thm:real-analysis-real-numbers-archimedean-density}
> For x>0 some n has 1/n<x, and for a<b some rational q has a<q<b.
> [!proof]
> Proof idea: unpack the definition, reduce the conclusion to the controlling estimate or closure property, then verify that every named hypothesis is used before the final step.

> [!thm] Nested interval principle {#thm:real-analysis-real-numbers-nested-intervals}
> Nested closed bounded intervals whose lengths tend to 0 have exactly one common point.
> [!proof]
> Proof idea: unpack the definition, reduce the conclusion to the controlling estimate or closure property, then verify that every named hypothesis is used before the final step.

## Worked Examples

> [!example] Find sup and inf of {x in R: x>0 and x^2<2}. {#ex:01-real-numbers-sqrt2}
> **Problem.** Find sup and inf of {x in R: x>0 and x^2<2}.
> **Setup.** Use completeness, then rule out s^2<2 and s^2>2.
> **Steps.**
> 1. The set is nonempty and bounded above.
> 2. Let s be its supremum.
> 3. Small perturbations rule out s^2<2 and s^2>2.
> **Answer.** sup is sqrt(2) and inf is 0.
> **Check.** This uses the supremum definition, not decimal evidence.

> [!example] Prove a rational lies between 1.41 and sqrt(2). {#ex:01-real-numbers-density}
> **Problem.** Prove a rational lies between 1.41 and sqrt(2).
> **Setup.** First prove strict inequality, then apply density.
> **Steps.**
> 1. 1.41^2<2, so 1.41<sqrt(2).
> 2. Density of Q gives q in Q with 1.41<q<sqrt(2).
> **Answer.** Such q exists.
> **Check.** Density is applied after the needed strict inequality.

## Review And Boundary Checks

Before solving, ask which hypothesis does the work: completeness, compactness, uniformity, measurability, domination, finite measure, or differentiability. After solving, remove one hypothesis and name the standard failure mode.

## Exercise Set

1. **routine.** Prove sup(0,1)=1 and inf(0,1)=0.
   **Solution.** Use the upper-bound/lower-bound tests and points between any proposed smaller bound and the endpoint.
2. **medium.** Use Archimedean property to prove x>=0 and x<epsilon for every epsilon>0 implies x=0.
   **Solution.** If x>0, epsilon=x/2 contradicts x<epsilon.
3. **medium.** Prove rational density between a<b.
   **Solution.** Choose n with n(b-a)>1 and an integer m with an<m<bn.
4. **challenge.** Show (0,1) has no maximum.
   **Solution.** For m in (0,1), (m+1)/2 is larger and still in (0,1).
5. **challenge.** Explain why the sqrt(2) supremum argument fails in Q.
   **Solution.** The least upper bound is irrational, so it is not available inside Q.

## Replies

Reply to objection 1: A decimal approximation proves an upper-bound claim. The repaired approach is to apply the chapter definition and theorem only after checking its hypotheses.

Reply to objection 2: Completeness says a bounded set has a maximum. The repaired approach is to apply the chapter definition and theorem only after checking its hypotheses.

Reply to objection 3: Density is an intuition rather than a quantified theorem. The repaired approach is to apply the chapter definition and theorem only after checking its hypotheses.

---
title: Metric Spaces
status: tested
sources:
- real-analysis-repo-derived §4
kg_deps:
  def:real-analysis-metric-spaces: []
  def:real-analysis-metric-spaces-topology: []
  thm:real-analysis-metric-spaces-compactness:
  - def:real-analysis-metric-spaces
  thm:real-analysis-metric-spaces-banach:
  - def:real-analysis-metric-spaces
exports:
- def:real-analysis-metric-spaces
- def:real-analysis-metric-spaces-topology
- thm:real-analysis-metric-spaces-compactness
- thm:real-analysis-metric-spaces-banach
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How does metric language generalize convergence, closure, completeness, and compactness?

## Topic-Specific Objections

1. Open and closed are everyday opposites.
2. Closed and bounded always means compact.
3. Any distance-shrinking map has a fixed point.

## On The Contrary

Definitions, theorem hypotheses, examples, and boundary cases must be kept visible; otherwise the chapter becomes a theorem-name index rather than a teaching chapter.

## Main Answer

> [!def] Metric space {#def:real-analysis-metric-spaces}
> A metric satisfies positivity, symmetry, identity of indiscernibles, and triangle inequality.

> [!def] Metric topology {#def:real-analysis-metric-spaces-topology}
> Balls define open sets, closed sets, convergence, and completeness.

### Balls and topology

Open sets contain balls around their points; closed sets contain sequential limits.

### Convergence

Distance to the candidate limit is the only convergence test.

### Completeness

Every Cauchy sequence must converge inside the space.

### Compactness

Metric compactness is captured by sequential compactness and by completeness plus total boundedness.

> [!thm] Metric compactness criteria {#thm:real-analysis-metric-spaces-compactness}
> Compact metric spaces are sequentially compact and totally bounded; complete totally bounded spaces are compact.
> [!proof]
> Proof idea: unpack the definition, reduce the conclusion to the controlling estimate or closure property, then verify that every named hypothesis is used before the final step.

> [!thm] Banach fixed point theorem {#thm:real-analysis-metric-spaces-banach}
> A contraction on a nonempty complete metric space has a unique fixed point.
> [!proof]
> Proof idea: unpack the definition, reduce the conclusion to the controlling estimate or closure property, then verify that every named hypothesis is used before the final step.

## Worked Examples

> [!example] Analyze convergence in the discrete metric. {#ex:04-metric-discrete}
> **Problem.** Analyze convergence in the discrete metric.
> **Setup.** Use epsilon=1/2.
> **Steps.**
> 1. If d(x_n,x)<1/2, then x_n=x.
> 2. Convergence means eventual equality.
> **Answer.** Sequences converge exactly when eventually constant.
> **Check.** Metric definitions can change intuition.

> [!example] Show (0,1) is not complete. {#ex:04-metric-incomplete}
> **Problem.** Show (0,1) is not complete.
> **Setup.** Use a Cauchy sequence leaving the space.
> **Steps.**
> 1. 1/n lies in (0,1) for n>=2.
> 2. It is Cauchy.
> 3. Its real limit 0 is not in the space.
> **Answer.** (0,1) is incomplete.
> **Check.** Completeness is internal.

## Review And Boundary Checks

Before solving, ask which hypothesis does the work: completeness, compactness, uniformity, measurability, domination, finite measure, or differentiability. After solving, remove one hypothesis and name the standard failure mode.

## Exercise Set

1. **routine.** Prove metric balls are open.
   **Solution.** Use triangle inequality with radius r-d(x,y).
2. **medium.** Prove uniqueness of metric limits.
   **Solution.** Bound d(a,b) by d(a,x_n)+d(x_n,b).
3. **medium.** Prove closed subsets of complete spaces are complete.
   **Solution.** Limits of Cauchy sequences stay in the closed subset.
4. **challenge.** Give closed bounded noncompact metric example.
   **Solution.** Infinite discrete metric space.
5. **challenge.** Why does Banach fail without completeness?
   **Solution.** The fixed point may lie in the completion but outside the space.

## Replies

Reply to objection 1: Open and closed are everyday opposites. The repaired approach is to apply the chapter definition and theorem only after checking its hypotheses.

Reply to objection 2: Closed and bounded always means compact. The repaired approach is to apply the chapter definition and theorem only after checking its hypotheses.

Reply to objection 3: Any distance-shrinking map has a fixed point. The repaired approach is to apply the chapter definition and theorem only after checking its hypotheses.

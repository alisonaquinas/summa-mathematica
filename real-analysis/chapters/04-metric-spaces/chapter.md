---
title: Metric Spaces
status: tested
sources:
- real-analysis-repo-derived §4
kg_deps:
  def:real-analysis-metric-spaces: []
  def:real-analysis-metric-spaces-open-closed: []
  def:real-analysis-metric-spaces-complete: []
  def:real-analysis-metric-spaces-total-bounded: []
  thm:real-analysis-metric-spaces-compactness:
  - def:real-analysis-metric-spaces
  - def:real-analysis-metric-spaces-open-closed
  thm:real-analysis-metric-spaces-banach:
  - def:real-analysis-metric-spaces
  - def:real-analysis-metric-spaces-open-closed
  thm:real-analysis-metric-spaces-closed-complete:
  - def:real-analysis-metric-spaces
  - def:real-analysis-metric-spaces-open-closed
  thm:real-analysis-metric-spaces-continuity:
  - def:real-analysis-metric-spaces
  - def:real-analysis-metric-spaces-open-closed
exports:
- def:real-analysis-metric-spaces
- def:real-analysis-metric-spaces-open-closed
- def:real-analysis-metric-spaces-complete
- def:real-analysis-metric-spaces-total-bounded
- thm:real-analysis-metric-spaces-compactness
- thm:real-analysis-metric-spaces-banach
- thm:real-analysis-metric-spaces-closed-complete
- thm:real-analysis-metric-spaces-continuity
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do open sets, completeness, compactness, and contractions work beyond R?

## Topic-Specific Objections

1. Metric-space convergence is just coordinatewise convergence.
2. Closed and bounded always implies compact.
3. A map that moves points closer sometimes must have a fixed point.

## On The Contrary

A replacement-quality chapter must show the proof route, the hypothesis ledger, the worked method, and the boundary failure. A theorem name alone is not instruction.

## Main Answer

> [!def] Metric space {#def:real-analysis-metric-spaces}
> A metric space is a set X with a distance d satisfying positivity, symmetry, and the triangle inequality.

> [!def] Open and closed sets {#def:real-analysis-metric-spaces-open-closed}
> A set is open if every point has a contained ball; it is closed if its complement is open, equivalently if it contains limits of convergent sequences.

> [!def] Completeness {#def:real-analysis-metric-spaces-complete}
> A metric space is complete when every Cauchy sequence converges to a point of the space.

> [!def] Total boundedness {#def:real-analysis-metric-spaces-total-bounded}
> A metric space is totally bounded when every epsilon > 0 admits a finite epsilon-net.

### Metric Vocabulary

Balls define neighborhoods, open sets, closed sets, convergence, and continuity. The same words can behave differently under different metrics, so proofs must name the metric.

### Completeness

Completeness is about limits staying inside the space. An interval like (0,1) with the usual metric is not complete because Cauchy sequences can converge to missing endpoints.

### Compactness

Metric compactness has several usable faces: open covers, sequences, completeness plus total boundedness. In R^n this collapses to closed and bounded, but that shortcut is not a general metric theorem.

### Contractions

The fixed-point theorem is a model proof: quantitative shrinking produces a Cauchy orbit, completeness gives a limit, and the contraction identity proves the limit is fixed.

### Proof Ladders

> [!thm] Compactness criteria {#thm:real-analysis-metric-spaces-compactness}
> In metric spaces, compactness is equivalent to sequential compactness, and compactness implies complete and totally bounded.
> [!proof]
> 1. Open-cover compactness gives finite subcovers of ball covers, hence total boundedness.
> 2. Cauchy sequences in compact spaces have convergent subsequences.
> 3. Cauchy plus a convergent subsequence forces the whole sequence to converge.
> 4. Total boundedness plus completeness builds a convergent subsequence from nested finite nets.

> [!thm] Banach fixed-point theorem {#thm:real-analysis-metric-spaces-banach}
> A contraction on a nonempty complete metric space has a unique fixed point.
> [!proof]
> 1. Iterate x_{n+1}=T x_n.
> 2. Contraction estimates make the orbit Cauchy by a geometric-series bound.
> 3. Completeness gives a limit x.
> 4. Continuity of T from the contraction inequality gives T x = x, and uniqueness follows by d(x,y) <= c d(x,y).

> [!thm] Closed subspace completeness {#thm:real-analysis-metric-spaces-closed-complete}
> A closed subset of a complete metric space is complete.
> [!proof]
> 1. Take a Cauchy sequence in the closed subset.
> 2. It converges in the ambient complete space.
> 3. Closedness keeps the limit inside the subset.
> 4. Thus the subspace is complete.

> [!thm] Metric continuity test {#thm:real-analysis-metric-spaces-continuity}
> f is continuous iff inverse images of open sets are open.
> [!proof]
> 1. Use epsilon-delta continuity to pull an output ball back to an input ball.
> 2. For the converse, take an open ball around f(x).
> 3. The inverse image is open and contains x.
> 4. That input ball gives the delta condition.

## Worked Examples

> [!example] Analyze the discrete metric d(x,y)=1 for x != y. {#ex:04-metric-spaces-1}
> **Problem.** Analyze the discrete metric d(x,y)=1 for x != y.
> **Setup.** Check balls by radius.
> **Steps.**
> 1. If r <= 1, B(x,r)={x}.
> 2. Every subset is open as a union of singleton balls.
> 3. Every subset is also closed.
> 4. A sequence converges iff it is eventually constant.
> **Answer.** The topology is discrete.
> **Check.** Metric choice changes convergence.

> [!example] Show (0,1) is not complete. {#ex:04-metric-spaces-2}
> **Problem.** Show (0,1) is not complete.
> **Setup.** Use a Cauchy sequence with a missing limit.
> **Steps.**
> 1. Let x_n = 1/n.
> 2. The sequence is Cauchy in the usual metric.
> 3. Its real limit is 0.
> 4. 0 is not in (0,1).
> **Answer.** (0,1) is incomplete.
> **Check.** The ambient limit must belong to the space.

> [!example] Prove T(x)=x/2 is a contraction on R. {#ex:04-metric-spaces-3}
> **Problem.** Prove T(x)=x/2 is a contraction on R.
> **Setup.** Use the usual metric.
> **Steps.**
> 1. |T(x)-T(y)| = |x-y|/2.
> 2. The contraction constant is c=1/2.
> 3. R is complete.
> 4. The unique fixed point solves x=x/2.
> **Answer.** The fixed point is 0.
> **Check.** Completeness and c<1 are both used.

> [!example] Show the unit ball in an infinite-dimensional normed space need not be compact. {#ex:04-metric-spaces-4}
> **Problem.** Show the unit ball in an infinite-dimensional normed space need not be compact.
> **Setup.** Use separated sequences.
> **Steps.**
> 1. In l^2, let e_n be standard basis vectors.
> 2. Each e_n has norm 1.
> 3. For m != n, ||e_m-e_n|| = sqrt(2).
> 4. No subsequence can be Cauchy.
> **Answer.** Closed and bounded is not enough in general metric spaces.
> **Check.** This marks the R^n boundary.

## Theorem Selection And Boundary Checks

Before applying a theorem, record the object, domain, convergence mode, size bound, and target conclusion. Then remove one hypothesis and name the standard failure mode. If the failure mode matches the problem, the theorem has not been earned.

## Exercise Set

1. **routine.** Prove every metric ball is open.
   **Solution.** Use the triangle inequality with leftover radius r-d(x,a).
2. **routine.** Show convergent sequences are Cauchy in any metric space.
   **Solution.** Use the triangle inequality through the limit.
3. **medium.** Prove closed sets contain limits of convergent sequences.
   **Solution.** If the limit were outside, an open complement ball would eventually contain the sequence.
4. **medium.** Show compact metric spaces are bounded.
   **Solution.** Cover by unit balls and take a finite subcover.
5. **medium.** Prove a contraction is continuous.
   **Solution.** d(Tx,Ty) <= c d(x,y) gives epsilon-delta with delta=epsilon/c when c>0.
6. **challenge.** Show total boundedness is stronger than boundedness.
   **Solution.** In an infinite discrete metric space, the space is bounded but not totally bounded for epsilon < 1.
7. **challenge.** Prove uniqueness in Banach fixed point theorem.
   **Solution.** If x,y fixed, d(x,y)=d(Tx,Ty)<=c d(x,y), so d(x,y)=0.
8. **challenge.** Give a complete but noncompact metric space.
   **Solution.** R with the usual metric is complete but not totally bounded, hence not compact.

## Replies

Reply to objection 1: Metric-space convergence is just coordinatewise convergence. The correction is to use the exact definition, verify the load-bearing hypotheses, and test the standard boundary counterexample before drawing the conclusion.

Reply to objection 2: Closed and bounded always implies compact. The correction is to use the exact definition, verify the load-bearing hypotheses, and test the standard boundary counterexample before drawing the conclusion.

Reply to objection 3: A map that moves points closer sometimes must have a fixed point. The correction is to use the exact definition, verify the load-bearing hypotheses, and test the standard boundary counterexample before drawing the conclusion.

---
title: Limits And Continuity
status: tested
sources:
- real-analysis-repo-derived §3
kg_deps:
  def:real-analysis-limits-and-continuity: []
  def:real-analysis-limits-and-continuity-point-limit: []
  def:real-analysis-limits-and-continuity-uniform: []
  def:real-analysis-limits-and-continuity-connected: []
  thm:real-analysis-limits-and-continuity-sequential:
  - def:real-analysis-limits-and-continuity
  - def:real-analysis-limits-and-continuity-point-limit
  thm:real-analysis-limits-and-continuity-heine-cantor:
  - def:real-analysis-limits-and-continuity
  - def:real-analysis-limits-and-continuity-point-limit
  thm:real-analysis-limits-and-continuity-evt:
  - def:real-analysis-limits-and-continuity
  - def:real-analysis-limits-and-continuity-point-limit
  thm:real-analysis-limits-and-continuity-ivt:
  - def:real-analysis-limits-and-continuity
  - def:real-analysis-limits-and-continuity-point-limit
exports:
- def:real-analysis-limits-and-continuity
- def:real-analysis-limits-and-continuity-point-limit
- def:real-analysis-limits-and-continuity-uniform
- def:real-analysis-limits-and-continuity-connected
- thm:real-analysis-limits-and-continuity-sequential
- thm:real-analysis-limits-and-continuity-heine-cantor
- thm:real-analysis-limits-and-continuity-evt
- thm:real-analysis-limits-and-continuity-ivt
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do point limits, continuity, compactness, and connectedness interact?

## Topic-Specific Objections

1. A graph with no visible break proves continuity.
2. Sequential continuity is weaker than epsilon-delta continuity on R.
3. Uniform continuity follows from ordinary continuity on any domain.

## On The Contrary

A replacement-quality chapter must show the proof route, the hypothesis ledger, the worked method, and the boundary failure. A theorem name alone is not instruction.

## Main Answer

> [!def] Continuity at a point {#def:real-analysis-limits-and-continuity}
> f is continuous at a when for every epsilon > 0 there is delta > 0 such that |x-a| < delta implies |f(x)-f(a)| < epsilon.

> [!def] Point limit {#def:real-analysis-limits-and-continuity-point-limit}
> lim_{x->a} f(x) = L means f(x) gets within every epsilon of L whenever x is close enough to a and x is in the domain.

> [!def] Uniform continuity {#def:real-analysis-limits-and-continuity-uniform}
> f is uniformly continuous on E when one delta works for all points of E for each epsilon.

> [!def] Connected interval test {#def:real-analysis-limits-and-continuity-connected}
> A connected subset of R cannot be split into two separated nonempty relatively open pieces.

### Pointwise Control

Point limits and continuity are local statements. Delta may depend on the point. Proofs usually start by estimating |f(x)-f(a)| in terms of |x-a| and then solving for delta.

### Sequential Tests

Sequences turn continuity failures into concrete witnesses. This is often cleaner than direct negation of epsilon-delta definitions, but the conclusion is the same in metric settings.

### Compactness Consequences

Compactness upgrades local continuity to global conclusions: bounded image, attained extrema, and uniform continuity. Each upgrade fails on noncompact domains, so domain hypotheses are not decoration.

### Connectedness Consequences

Intervals are connected, and continuous images of connected sets are connected. This is the structural reason the intermediate value theorem works.

### Proof Ladders

> [!thm] Sequential criterion {#thm:real-analysis-limits-and-continuity-sequential}
> For functions on metric domains, continuity at a is equivalent to f(x_n) -> f(a) whenever x_n -> a.
> [!proof]
> 1. Epsilon-delta continuity sends every convergent input sequence to the right output limit.
> 2. For the converse, assume epsilon-delta fails.
> 3. Choose x_n within 1/n of a but with output at least epsilon away.
> 4. This sequence converges to a while outputs fail to converge to f(a).

> [!thm] Heine-Cantor theorem {#thm:real-analysis-limits-and-continuity-heine-cantor}
> A continuous function on a compact metric space is uniformly continuous.
> [!proof]
> 1. Assume uniform continuity fails for some epsilon.
> 2. Choose pairs x_n,y_n with d(x_n,y_n)<1/n but output distance at least epsilon.
> 3. Compactness gives a convergent subsequence of x_n.
> 4. The paired y_n subsequence has the same limit, contradicting continuity.

> [!thm] Extreme value theorem {#thm:real-analysis-limits-and-continuity-evt}
> A continuous real-valued function on a compact set attains its maximum and minimum.
> [!proof]
> 1. Continuity maps compact sets to compact sets.
> 2. Compact subsets of R are closed and bounded.
> 3. Use completeness to get sup and inf of the image.
> 4. Closedness of the image puts those endpoints back in the image.

> [!thm] Intermediate value theorem {#thm:real-analysis-limits-and-continuity-ivt}
> A continuous function on an interval takes every value between two endpoint values.
> [!proof]
> 1. Build the set of points where f is below the target.
> 2. Use completeness to get its boundary point.
> 3. Continuity rules out being strictly below or strictly above at the boundary.
> 4. Connectedness gives the same conclusion as a structural theorem.

## Worked Examples

> [!example] Prove f(x)=x^2 is continuous at a. {#ex:03-limits-and-continuity-1}
> **Problem.** Prove f(x)=x^2 is continuous at a.
> **Setup.** Factor the difference.
> **Steps.**
> 1. |x^2-a^2| = |x-a||x+a|.
> 2. Restrict |x-a| < 1 so |x+a| <= 2|a|+1.
> 3. Choose delta = min(1, epsilon/(2|a|+1)).
> **Answer.** x^2 is continuous at every a.
> **Check.** The local bound on |x+a| is the key.

> [!example] Show x^2 is not uniformly continuous on R. {#ex:03-limits-and-continuity-2}
> **Problem.** Show x^2 is not uniformly continuous on R.
> **Setup.** Construct close inputs with far outputs.
> **Steps.**
> 1. Let x_n = n and y_n = n + 1/n.
> 2. Then |x_n-y_n| = 1/n -> 0.
> 3. |x_n^2-y_n^2| = 2 + 1/n^2, not tending to 0.
> **Answer.** No single delta works on all of R.
> **Check.** Continuity at each point does not imply uniform continuity on noncompact domains.

> [!example] Use EVT for f(x)=x(1-x) on [0,1]. {#ex:03-limits-and-continuity-3}
> **Problem.** Use EVT for f(x)=x(1-x) on [0,1].
> **Setup.** Continuity plus compactness guarantees attainment.
> **Steps.**
> 1. f is continuous as a polynomial.
> 2. [0,1] is compact.
> 3. Complete the square: f(x)=1/4-(x-1/2)^2.
> 4. The maximum is at x=1/2 and endpoint minima are 0.
> **Answer.** max = 1/4 and min = 0.
> **Check.** EVT guarantees existence; algebra locates the points.

> [!example] Prove a root exists for x^3-x-1 on [1,2]. {#ex:03-limits-and-continuity-4}
> **Problem.** Prove a root exists for x^3-x-1 on [1,2].
> **Setup.** Use IVT.
> **Steps.**
> 1. f(1) = -1.
> 2. f(2) = 5.
> 3. The polynomial is continuous.
> 4. 0 lies between f(1) and f(2).
> **Answer.** There is c in (1,2) with c^3-c-1=0.
> **Check.** Continuity on the whole interval is required.

## Theorem Selection And Boundary Checks

Before applying a theorem, record the object, domain, convergence mode, size bound, and target conclusion. Then remove one hypothesis and name the standard failure mode. If the failure mode matches the problem, the theorem has not been earned.

## Exercise Set

1. **routine.** Prove f(x)=3x-2 is uniformly continuous on R.
   **Solution.** Use |f(x)-f(y)| = 3|x-y| and choose delta = epsilon/3.
2. **routine.** State the negation of continuity at a point.
   **Solution.** There is epsilon > 0 such that every delta > 0 admits x within delta of a with output epsilon away.
3. **medium.** Use the sequential criterion to prove discontinuity of 1/x at 0 on R with f(0)=0.
   **Solution.** Take x_n=1/n; outputs n do not converge to 0.
4. **medium.** Show continuous images of compact sets are bounded.
   **Solution.** Compact image in R is bounded.
5. **medium.** Explain why 1/x is uniformly continuous on [1,2].
   **Solution.** It is continuous on a compact interval, so Heine-Cantor applies.
6. **challenge.** Prove IVT using the supremum construction.
   **Solution.** Let A={x:f(x)<y}; take c=sup A and use continuity to rule out f(c)<y and f(c)>y.
7. **challenge.** Give a continuous function on an open interval with no maximum.
   **Solution.** f(x)=x on (0,1) is continuous but has no maximum.
8. **challenge.** Show uniform continuity preserves Cauchy sequences.
   **Solution.** Given epsilon choose uniform delta; Cauchy inputs eventually delta-close, so outputs are epsilon-close.

## Replies

Reply to objection 1: A graph with no visible break proves continuity. The correction is to use the exact definition, verify the load-bearing hypotheses, and test the standard boundary counterexample before drawing the conclusion.

Reply to objection 2: Sequential continuity is weaker than epsilon-delta continuity on R. The correction is to use the exact definition, verify the load-bearing hypotheses, and test the standard boundary counterexample before drawing the conclusion.

Reply to objection 3: Uniform continuity follows from ordinary continuity on any domain. The correction is to use the exact definition, verify the load-bearing hypotheses, and test the standard boundary counterexample before drawing the conclusion.

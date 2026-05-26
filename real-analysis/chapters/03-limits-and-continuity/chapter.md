---
title: Limits And Continuity
status: tested
sources:
- real-analysis-repo-derived §3
kg_deps:
  def:real-analysis-limits-and-continuity: []
  def:real-analysis-limits-and-continuity-uniform: []
  thm:real-analysis-limits-and-continuity-sequential:
  - def:real-analysis-limits-and-continuity
  thm:real-analysis-limits-and-continuity-compact-connected:
  - def:real-analysis-limits-and-continuity
exports:
- def:real-analysis-limits-and-continuity
- def:real-analysis-limits-and-continuity-uniform
- thm:real-analysis-limits-and-continuity-sequential
- thm:real-analysis-limits-and-continuity-compact-connected
---

<!-- markdownlint-disable MD028 MD029 -->

## Question

How do epsilon-delta limits, sequential continuity, compactness, and connectedness fit together?

## Topic-Specific Objections

1. Graph intuition proves limits.
2. Continuity alone implies uniform continuity.
3. IVT only needs endpoint values.

## On The Contrary

Definitions, theorem hypotheses, examples, and boundary cases must be kept visible; otherwise the chapter becomes a theorem-name index rather than a teaching chapter.

## Main Answer

> [!def] Limit and continuity {#def:real-analysis-limits-and-continuity}
> lim_{x->c}f(x)=L is the epsilon-delta condition; continuity adds f(c)=L.

> [!def] Uniform continuity {#def:real-analysis-limits-and-continuity-uniform}
> One delta works for all pairs of points in the domain.

### Point limits

A limit controls nearby domain points and ignores the function value at the center.

### Continuity and sequences

In metric settings, continuity is equivalent to preserving limits of sequences.

### Compactness consequences

EVT and Heine-Cantor require compact domains.

### Connectedness consequences

IVT says continuous images of intervals are intervals.

> [!thm] Sequential criterion {#thm:real-analysis-limits-and-continuity-sequential}
> f is continuous at c iff x_n->c implies f(x_n)->f(c).
> [!proof]
> Proof idea: unpack the definition, reduce the conclusion to the controlling estimate or closure property, then verify that every named hypothesis is used before the final step.

> [!thm] EVT, Heine-Cantor, and IVT {#thm:real-analysis-limits-and-continuity-compact-connected}
> Continuity on compact sets gives extrema and uniform continuity; continuity on intervals gives intermediate values.
> [!proof]
> Proof idea: unpack the definition, reduce the conclusion to the controlling estimate or closure property, then verify that every named hypothesis is used before the final step.

## Worked Examples

> [!example] Prove x^2 is continuous at c. {#ex:03-continuity-square}
> **Problem.** Prove x^2 is continuous at c.
> **Setup.** Factor and bound x near c.
> **Steps.**
> 1. Assume |x-c|<1.
> 2. Then |x+c|<=2|c|+1.
> 3. Choose delta=min(1,epsilon/(2|c|+1)).
> **Answer.** Continuity follows.
> **Check.** Delta may depend on c.

> [!example] Show x^2 is not uniformly continuous on R. {#ex:03-continuity-uniform-fail}
> **Problem.** Show x^2 is not uniformly continuous on R.
> **Setup.** Use pairs with small input gap and large output gap.
> **Steps.**
> 1. Take x_n=n and y_n=n+1/n.
> 2. |x_n-y_n|->0.
> 3. |y_n^2-x_n^2|->2.
> **Answer.** Uniform continuity fails.
> **Check.** Global control is missing.

## Review And Boundary Checks

Before solving, ask which hypothesis does the work: completeness, compactness, uniformity, measurability, domination, finite measure, or differentiability. After solving, remove one hypothesis and name the standard failure mode.

## Exercise Set

1. **routine.** Prove lim_{x->2}(3x+1)=7.
   **Solution.** Use delta=epsilon/3.
2. **medium.** Use sequences to show 1/x is not continuous at 0.
   **Solution.** Take x_n=1/n.
3. **medium.** State exact EVT hypotheses.
   **Solution.** Compact domain and continuous function.
4. **challenge.** Explain why IVT fails for 1/x on [-1,1].
   **Solution.** The function is not continuous on the whole interval.
5. **challenge.** Prove continuous image of compact metric set is compact.
   **Solution.** Pull back sequences and use continuity on convergent subsequences.

## Replies

Reply to objection 1: Graph intuition proves limits. The repaired approach is to apply the chapter definition and theorem only after checking its hypotheses.

Reply to objection 2: Continuity alone implies uniform continuity. The repaired approach is to apply the chapter definition and theorem only after checking its hypotheses.

Reply to objection 3: IVT only needs endpoint values. The repaired approach is to apply the chapter definition and theorem only after checking its hypotheses.
